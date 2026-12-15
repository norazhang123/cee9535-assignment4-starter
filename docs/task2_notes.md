# Task 2 — Reproducibility notes for the report

## Task 2(c): Five risks and remedies

| Risk | Implemented remedy / status |
|---|---|
| Machine-specific file paths | The analysis resolves the repository root from the script file; no personal absolute paths are required. |
| Notebook cells run out of order or manual preprocessing | The standalone analysis script reads the original snapshot, pairs dates, checks completeness, calculates statistics and writes all results automatically. |
| Package versions differ across computers | A dedicated Python 3.12 environment was created; Python 3.12.16 and the installed direct package versions are pinned in environment.yml and requirements.txt; a clean-checkout run using those installed versions passed. |
| Input files changed or line endings normalized during Git checkout | Original request logs and SHA256 values are retained; the two Windows CSV byte representations were restored, raw files have Git line-ending conversion disabled, and the analysis checks all input hashes. |
| Randomness and external services produce different results | The year-block bootstrap uses seed 9535 and 2,000 resamples. Committed inputs support offline analysis; live retrieval is a separate optional command. |

## Task 2(d): Redistribution and verification

Daymet data are shared with the original citation under NASA EOSDIS open-data policy. ECCC observations are shared under the ECCC Data Server End-use Licence with attribution. Exact requests, original access times and SHA256 checksums are in DATA_CARD.md. The three files required to verify the snapshot are committed. There is no checksum-only restricted input or confidential project data, and no account credentials are needed. Verify from the repository root using:

```sh
python src/verify_data.py
```

## Tools and sources (report disclosure draft)

The instructor's CEE 9535 starter repository and notebook provided the retrieval and comparison methods. ChatGPT was used for step-by-step coding support, troubleshooting, drafting documentation and revising repository files. The retained code, data downloads, checksums and statistical results are in the repository; the student should review and accurately describe this assistance in the submitted report. Python, NumPy, pandas, SciPy and Matplotlib were used for analysis; the installed direct versions are recorded in environment.yml and requirements.txt.

## Clean-clone evidence (Task 2a)

- Tested commit: `2b8e4942c6facbfcdba619af1b725f030a7f3573`.
- Date: December 1, 2026 (Eastern time), Windows laptop; new folder cloned using GitHub Desktop.
- Python 3.12.16; NumPy 2.5.5; pandas 3.1.2; SciPy 1.18.1; Matplotlib 3.11.2; requests 2.34.2.
- Command: `python src/check_release.py` in the dedicated Conda environment.
- Analysis runtime: 8.12 seconds. Return code: 0.
- Output: `PASS: input hashes, regenerated figures and numerical tables.`
- Non-fatal pandas deprecation warning for `Timestamp.dayofyear`; no numerical failure. The environment was independently created and its installed versions pinned, but was not recreated again from the final YAML. The test was run on the preceding commit; the subsequent changes are documentation only.

## Task 4 feedback and v1.1 changes (15 December 2026)

The peer reviewer recommended making reference statistics easier to find in the README and including Spearman correlation in the summary. The student accepted both suggestions. The README now lists the complete committed reference statistics, points readers to the monthly comparison table, and states the numerical comparison tolerances. The interpretation also clarifies the scope and limitations of an additive mean-bias correction.

The peer reviewer used a separate R implementation and reported statistics that differed from the original Python workflow. The original data, analysis code, environment configuration, seed, figures and results have therefore been retained without numerical changes. The documented clean-checkout timing still refers to the earlier tested analysis snapshot. No new clean environment test is claimed for this documentation-only update. The Task 4 report is submitted separately.
