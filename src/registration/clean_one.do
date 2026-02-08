local OUTDIR "E:\Data\FirmEntry\clean"

capture confirm string variable domdistrict
if _rc {
    tostring domdistrict, replace format(%06.0f)
}  // make sure the string type and the correct form

gen str4 city4 = substr(domdistrict, 1, 4)
drop if missing(city4) | strlen(city4) < 4


foreach v in esdate candate revdate {
    capture confirm string variable `v'
    if _rc tostring `v', replace
    replace `v' = trim(`v')
}  // make sure the string type and the correct form

gen double es_d = daily(esdate, "DMY")
replace es_d = daily(esdate, "YMD") if missing(es_d) & !missing(esdate) & esdate != ""
replace es_d = daily(esdate, "MDY") if missing(es_d) & !missing(esdate) & esdate != ""
format es_d %td
gen int est_year = year(es_d)

gen double can_d = daily(candate, "DMY")
replace can_d = daily(candate, "YMD") if missing(can_d) & candate != ""
replace can_d = daily(candate, "MDY") if missing(can_d) & candate != ""

gen double rev_d = daily(revdate, "DMY")
replace rev_d = daily(revdate, "YMD") if missing(rev_d) & revdate != ""
replace rev_d = daily(revdate, "MDY") if missing(rev_d) & revdate != ""

gen double exit_d = .
replace exit_d = can_d if !missing(can_d) & (missing(rev_d) | can_d <= rev_d)
replace exit_d = rev_d if !missing(rev_d) & (missing(can_d) | rev_d <  can_d)
format exit_d %td
gen int exit_year = year(exit_d)

duplicates drop companyid, force

preserve
    keep if !missing(est_year)
    keep city4 est_year companyid
	
    bysort city4 est_year companyid: keep if _n==1

    gen byte one = 1
    collapse (sum) NE=one, by(city4 est_year)
    drop one

    rename est_year year
    compress
    save "`OUTDIR'\NE_file1.dta", replace
restore

preserve
    keep if !missing(exit_year)
    keep city4 exit_year companyid
    collapse (count) NX=companyid, by(city4 exit_year)
    rename exit_year year
    compress
    save "`OUTDIR'\NX_file1.dta", replace
restore

