# Task 2 — Reproducibility notes for the report

## Task 2(c): Five risks and remedies

| Risk | Implemented remedy / status |
|---|---|
| Machine-specific file paths | The analysis resolves the repository root from the script file; no personal absolute paths are required. |
| Notebook cells run out of order or manual preprocessing | The standalone analysis script reads the original snapshot, pairs dates, checks completeness, calculates statistics and writes all results automatically. |
| Package versions differ across computers | A dedicated Python 3.12 environment was created; Python 3.12.16 and the installed direct package versions are pinned in environment.yml and requirements.txt; the clean-checkout run remains to be verified. |
| Input files changed or line endings normalized during Git checkout | Original request logs and SHA256 values are retained; the two Windows CSV byte representations were restored, raw files have Git line-ending conversion disabled, and the analysis checks all input hashes. |
| Randomness and external services produce different results | The year-block bootstrap uses seed 9535 and 2,000 resamples. Committed inputs support offline analysis; live retrieval is a separate optional command. |

## Task 2(d): Redistribution and verification

Daymet data are shared with the original citation under NASA EOSDIS open-data policy. ECCC observations are shared under the ECCC Data Server End-use Licence with attribution. Exact requests, original access times and SHA256 checksums are in DATA_CARD.md. The three files required to verify the snapshot are committed. There is no checksum-only restricted input or confidential project data, and no account credentials are needed. Verify from the repository root using:

```sh
python src/verify_data.py
```

## Tools and sources (report disclosure draft)

The instructor's CEE 9535 starter repository and notebook provided the retrieval and comparison methods. ChatGPT was used for step-by-step coding support, troubleshooting, drafting documentation and revising repository files. The retained code, data downloads, checksums and statistical results are in the repository; the student should review and accurately describe this assistance in the submitted report. Python, NumPy, pandas, SciPy and Matplotlib were used for analysis; the installed direct versions are recorded in environment.yml and requirements.txt.

## Items not yet completed

The final clean-clone run must be documented before tagging. Task 4 and the final Task 5 reflection require the actual partner reproduction and feedback; they cannot be reported as completed in advance.
