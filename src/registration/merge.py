from pathlib import Path
import pandas as pd

OUTDIR = Path(r"E:\Data\FirmEntry\output")
OUTFILE = OUTDIR / "city_year_NE_NX.csv"

NE_FILES = [OUTDIR / f"NE_file{i}.csv" for i in range(1, 10)]
NX_FILES = [OUTDIR / f"NX_file{i}.csv" for i in range(1, 10)]

def read_one(path: Path, value_col: str) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Missing: {path}")

    
    try:
        df = pd.read_csv(path, sep="\t", dtype=str)
        if df.shape[1] < 3:
            raise ValueError("tab parse failed")
    except Exception:
        df = pd.read_csv(path, sep=",", dtype=str)

    df.columns = [c.strip().lower() for c in df.columns]
    v = value_col.lower()

    
    if "city4" not in df.columns or "year" not in df.columns or v not in df.columns:
        raise ValueError(f"Bad columns in {path.name}: {df.columns}")

    df = df[["city4", "year", v]].copy()

    
    df["city4"] = (
        df["city4"].astype(str)
        .str.strip()
        .str.replace(r"\.0$", "", regex=True)
        .str.replace(r"[^0-9]", "", regex=True)   
    )
    df = df[df["city4"].str.len() > 0]
    df["city4"] = df["city4"].str.zfill(4)

    # year/value 转数值
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df[v] = pd.to_numeric(df[v], errors="coerce").fillna(0)

    df = df[df["year"].notna()].copy()
    df["year"] = df["year"].astype(int)
    df[v] = df[v].astype("int64")
    return df

def load_sum(files, value_col: str) -> pd.DataFrame:
    parts = [read_one(p, value_col) for p in files]
    all_df = pd.concat(parts, ignore_index=True)
    out = (
        all_df.groupby(["city4", "year"], as_index=False)[value_col.lower()]
        .sum()
    )
    return out


ne = load_sum(NE_FILES, "NE")
nx = load_sum(NX_FILES, "NX")


panel = ne.merge(nx, on=["city4", "year"], how="outer")


panel["ne"] = panel["ne"].fillna(0).astype("int64")
panel["nx"] = panel["nx"].fillna(0).astype("int64")
panel = panel.sort_values(["city4", "year"]).reset_index(drop=True)


panel.to_csv(OUTFILE, index=False, encoding="utf-8-sig")
print("Saved:", OUTFILE)
print(panel.head(20))
