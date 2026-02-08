import duckdb
from pathlib import Path

OUTDIR = Path(r"E:\Data\FirmEntry\output")
OUTDIR.mkdir(parents=True, exist_ok=True)

con = duckdb.connect()


for file_num in range(1, 10):  
    INFILE = Path(rf"E:\Data\FirmEntry\{file_num}(1).csv")
    
    print(f"Processing file {file_num}: {INFILE}")
    

    base = f"""
    WITH base AS (
        SELECT
            companyid,
            substr(CAST(domdistrict AS VARCHAR), 1, 4) AS city4,
            try_strptime(CAST(esdate   AS VARCHAR), '%d/%m/%Y') AS es_dt,
            try_strptime(CAST(candate AS VARCHAR), '%d/%m/%Y') AS can_dt,
            try_strptime(CAST(revdate AS VARCHAR), '%d/%m/%Y') AS rev_dt
        FROM read_csv_auto('{INFILE.as_posix()}', header=True, types={{'DOMDISTRICT': 'VARCHAR', 'ESDATE': 'VARCHAR', 'CANDATE': 'VARCHAR', 'REVDATE': 'VARCHAR'}})
    ),
    events AS (
        SELECT
            companyid,
            city4,
            year(es_dt) AS est_year,
            CASE
                WHEN can_dt IS NULL THEN rev_dt
                WHEN rev_dt IS NULL THEN can_dt
                ELSE least(can_dt, rev_dt)
            END AS exit_dt
        FROM base
        WHERE city4 IS NOT NULL AND length(city4)=4
    )
    """

    
    ne_sql = base + """
    SELECT city4, est_year AS year, count(DISTINCT companyid) AS NE
    FROM events
    WHERE est_year IS NOT NULL
    GROUP BY city4, est_year
    ORDER BY city4, year
    """

   
    nx_sql = base + """
    SELECT city4, year(exit_dt) AS year, count(DISTINCT companyid) AS NX
    FROM events
    WHERE exit_dt IS NOT NULL
    GROUP BY city4, year(exit_dt)
    ORDER BY city4, year
    """

    ne_path = OUTDIR / f"NE_file{file_num}.csv"
    nx_path = OUTDIR / f"NX_file{file_num}.csv"

    con.execute(f"COPY ({ne_sql}) TO '{ne_path.as_posix()}' (HEADER, DELIMITER ',');")
    con.execute(f"COPY ({nx_sql}) TO '{nx_path.as_posix()}' (HEADER, DELIMITER ',');")

    print(f"Saved: {ne_path}, {nx_path}")

print("All files processed successfully!")
