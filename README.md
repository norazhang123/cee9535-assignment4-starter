# CEE 9535 Assignment 4 — Daily maximum temperature comparison

Qing Zhang | Daymet V4 R1 vs ECCC Sault Ste Marie A | 2015–2024

This repository adapts the [instructor's starter repository](https://github.com/Western-HydroClimEX/cee9535-assignment4-starter) to evaluate temperature conditions relevant to the Goulais River snowmelt project. It compares daily Tmax at station 6057591 with the Daymet 1 km grid at the same requested coordinates.

## 1. Install (once)

Use Python 3.12.16. The direct package versions are pinned to those installed in the student's dedicated Python 3.12 environment (NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, Matplotlib 3.11.2 and requests 2.34.2). From the repository root, create the Conda environment and activate it:

```sh
conda env create -f environment.yml
conda activate a4
```

Alternatively, in a Python 3.12 virtual environment, run `python -m pip install -r requirements.txt`. Jupyter is optional and not required for the scripted workflow.

## 2. Run

```sh
python src/analysis.py
```

On Windows, `run.bat` is an alternative; on macOS/Linux use `bash run.sh`. The command verifies the committed input hashes and regenerates the Task 3 results without a network connection, API credentials, or manual spreadsheet steps. Bootstrap resamples whole years 2,000 times, seed 9535.

## 3. Outputs and runtime

- `figures/compare.png`: paired daily time series and scatter with 1:1 line.
- `figures/seasonal_cycle.png`: monthly mean daily Tmax climatology.
- `results/compare_table.csv`: sample size, means, additive bias, confidence interval, correlations and RMSE.
- `results/seasonal_cycle.csv`: monthly means and biases.
- `results/annual_completeness.csv`: year-by-year eligibility and coverage.

The initial standalone run on the student's laptop took 5.25 seconds (Python 3.14.6); a clean-checkout run on Windows with Python 3.12.16 took 8.12 seconds and returned exit code 0. 

### Reference statistics (2015–2024)

Compare your generated `results/compare_table.csv` against the following values. Temperature statistics are in °C; correlations are dimensionless.

| Statistic | Reference value |
|---|---:|
| Common years | 10 |
| Common daily records | 3603 |
| Mean ECCC Tmax (°C) | 10.765945 |
| Mean Daymet Tmax (°C) | 10.977186 |
| Bias (°C) | +0.211241 |
| 95% CI lower (°C) | 0.139575 |
| 95% CI upper (°C) | 0.292908 |
| Pearson correlation | 0.997143 |
| Spearman correlation | 0.997060 |
| RMSE (°C) | 0.906704 |

The daily comparison and all twelve monthly means and biases are available in the committed [comparison table](results/compare_table.csv) and [seasonal cycle table](results/seasonal_cycle.csv). The March, April and May biases are +0.495475, +0.328390 and +0.415663 °C, respectively. The optional trend and return-level analyses are not used for this ten-year record. For the reproduction check, deterministic statistics should agree to three significant figures and bootstrap limits within 2%, as specified in the assignment. Minor floating-point rounding and rendering differences may occur across platforms.

## 4. Data and optional retrieval

All input files are in `data/raw/`; see [DATA_CARD.md](DATA_CARD.md) for exact queries, timestamps, checksums, citation and data terms. Existing inputs are not overwritten during analysis. The two instructor example CSVs remain for provenance but are not read by this workflow.

To verify the current snapshot independently:

```sh
python src/verify_data.py
```

To retrieve data separately (network access required), run `python src/fetch_data.py` in a separate working copy without the downloaded inputs. Existing files are skipped. Live provider data can be revised; a new download is not guaranteed to be byte-identical.

## 5. Clean-checkout test

In a newly cloned directory and activated Python 3.12 environment, use `python src/check_release.py`. This removes only generated outputs, reruns the analysis, compares the numerical tables against the committed reference and prints package versions and elapsed time. This is a test command, not required for normal reproduction. The clean checkout of commit `2b8e4942c6facbfcdba619af1b725f030a7f3573` passed on December 1, 2026 (Eastern time). All input hashes, regenerated figures and numerical tables passed the release checks. The test used the separately created Conda environment with the pinned direct package versions; it was not recreated a second time from the YAML file. The run emitted a non-fatal pandas deprecation warning for `Timestamp.dayofyear`. Only documentation has been changed since the tested analysis snapshot, including the feedback-driven v1.1 preparation. No new environment installation or timed run is claimed.

## 6. Data licence and citation

The code retains the instructor's MIT licence. Daymet V4 R1 data: Thornton et al. (2022), https://doi.org/10.3334/ORNLDAAC/2129, [Daymet citation guidance](https://daymet.ornl.gov/citations). ECCC data: [MSC GeoMet](https://api.weather.gc.ca/), [ECCC Data Server End-use Licence](https://eccc-msc.github.io/open-data/licence/readme_en/). No credentials or confidential project data are required. See [CITATION.cff](CITATION.cff) and [Task 2 notes](docs/task2_notes.md).

## 7. Interpretation

Daymet reproduces the seasonal cycle and daily Tmax closely at this site, with a small systematic warm bias. The spring monthly bias ranges from +0.328 to +0.495°C. The requested coordinates coincide, but the grid elevation is 10 m lower than the station and grid-versus-point support and day boundaries may differ. This is a single-station comparison; the station may contribute to the Daymet interpolation and its independence is not established. The comparison does not directly validate snowmelt rates or whole-watershed temperature fields. For a comparable site and period, subtracting the estimated mean bias of 0.211°C from Daymet Tmax is a candidate additive correction for mean-temperature applications; it has not been validated on independent data and should not be assumed to correct extremes, threshold timing, snowmelt rates or streamflow. Tmax is not a substitute for daily mean temperature in a degree-day model.
