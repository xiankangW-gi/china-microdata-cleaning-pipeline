# china-microdata-cleaning-pipeline


Reproducible ETL and data-cleaning pipelines for Chinese firm-level microdata used in empirical research.

This repository contains code to clean, standardize, and merge multiple Chinese firm-related datasets, including:
- Industrial & Commercial Registration data (business registration / enterprise registry)
- Chinese Tax Survey data
- Listed firms’ cross-region (out-of-place) investment records

> Note: This repo focuses on **code and reproducibility**. Raw data are not included and may be subject to confidentiality agreements.

---

## Key Features
- **Standardization / Harmonization**
  - Unified firm identifiers (where possible), names normalization, region codes, industry codes
- **Quality Checks**
  - Duplicate detection, missingness reports, outlier checks, consistency validations
- **Reproducible Pipelines**
  - Config-driven ETL steps, deterministic outputs, logs, and versioned intermediate artifacts
- **Research-Oriented Outputs**
  - Clean panel-ready tables and documented variable construction

---

## Repository Structure
```text
.
├── data/                      # (ignored) local data directory, not tracked
├── configs/                   # yaml/json configs for paths, years, codebooks
├── codebooks/                 # region/industry code mappings and metadata
├── src/
│   ├── registration/          #工商注册数据清洗
│   ├── tax_survey/            #税收调查数据清洗
│   ├── listed_investment/     #上市公司异地投资数据清洗
│   ├── common/                #shared utilities: io, logging, validation, text normalize
│   └── merge/                 #cross-dataset linking/merging logic
├── scripts/                   # CLI entry scripts
├── tests/                     # unit tests for key transforms
├── outputs/                   # (ignored) generated clean datasets, reports
├── docs/                      # documentation and methodology notes
├── .gitignore
├── pyproject.toml / requirements.txt
└── README.md
