# Data Card: Gridded Product

## 1. Daymet V4 R1

| Field | Entry |
|---|---|
| Dataset name and version | Daymet Daily Surface Weather Data on a 1-km Grid for North America, Version 4 R1 |
| Provider | ORNL DAAC |
| Citation and DOI | Thornton et al. (2022). https://doi.org/10.3334/ORNLDAAC/2129 |
| Variable | Daily maximum air temperature (tmax) |
| Units | Degrees Celsius, confirmed from the original API header |
| Spatial coverage | North America |
| Spatial resolution | 1 km |
| Retrieved location | Latitude 46.485, longitude -84.50972222222222 |
| Grid elevation | 182 m |
| Daymet tile | 12288 |
| Temporal coverage | 1980 to the latest available complete year |
| Temporal resolution | Daily, 365-day calendar |
| Retrieved period | 2015-01-01 to 2024-12-31 |
| Access route | Daymet Single Pixel Extraction API |
| Client | Python 3.14.6, standard-library urllib.request |
| Output format | Text response converted to CSV |
| Exact query | `https://daymet.ornl.gov/single-pixel/api/data?lat=46.485&lon=-84.50972222222222&vars=tmax&start=2015-01-01&end=2024-12-31` |
| Access time (UTC) | 2026-12-01T22:15:56 |
| Licence | NASA EOSDIS open data use and citation guidance |
| Licence link | https://science.nasa.gov/earth-science/earth-science-data/data-information-policy ; https://daymet.ornl.gov/citations |
| Attribution and redistribution | Data may be shared and reused. The original dataset and DOI are acknowledged. |
| Known limitations | Station-based interpolation (the comparison station may contribute to the interpolation; its inclusion was not checked), 1 km spatial support and potential elevation-related differences. December 31 is omitted in leap years. |
| Conversions | No temperature unit conversion. Year and day-of-year are converted to calendar dates. |
| Expected records | 3650 |
| Actual records | 3650 |
| Missing values | 0 |
| Retrieval checks | All 3650 expected records were retrieved. The original header confirms degrees Celsius. The independently retrieved Tmax on 2015-01-01 was -4.93°C, matching the downloaded file. |

## 2. Observed Series: ECCC

| Field | Entry |
|---|---|
| Provider | Environment and Climate Change Canada (ECCC) |
| Dataset | MSC GeoMet Climate Daily Observations |
| Station name | SAULT STE MARIE A |
| Climate identifier | 6057591 |
| Station ID | 50092 |
| WMO identifier | 71260 |
| Latitude | 46.485 |
| Longitude | -84.50972222222222 |
| Station elevation | 192 m |
| Station time zone | EST |
| Variable | MAX_TEMPERATURE |
| Units | Degrees Celsius |
| Retrieved period | 2015-01-01 to 2024-12-31 |
| Temporal resolution | Daily |
| Access route | MSC GeoMet OGC API, climate-daily collection |
| Client | Python 3.14.6, standard-library urllib.request |
| Output format | JSON response converted to CSV |
| Exact query | `https://api.weather.gc.ca/collections/climate-daily/items?f=json&CLIMATE_IDENTIFIER=6057591&datetime=2015-01-01/2024-12-31&sortby=LOCAL_DATE&limit=10000&offset=0&properties=LOCAL_DATE,TOTAL_PRECIPITATION,TOTAL_PRECIPITATION_FLAG,MEAN_TEMPERATURE,MAX_TEMPERATURE,MAX_TEMPERATURE_FLAG,MIN_TEMPERATURE` |
| Access time (UTC) | 2026-12-01T22:17:33 |
| Licence | ECCC Data Server End-use Licence |
| Licence link | https://eccc-msc.github.io/open-data/licence/readme_en/ |
| Attribution and redistribution | Redistribution is permitted subject to the licence conditions and acknowledgement of ECCC. |
| Expected records | 3653 |
| Actual records | 3653 |
| Missing Tmax values | 47 |
| Valid Tmax values | 3606 |
| Completeness | 98.71% |
| Flag treatment | 47 missing (M) observations excluded; 8 estimated (E) observations retained and documented. |
| Retrieval checks | The Tmax value on 2015-01-01 was independently retrieved as -5.1 degrees Celsius, matching the downloaded CSV. |
| Known limitations | Missing and estimated observations; exact daily observation boundaries remain unverified. |

## 3. Spatial and Temporal Comparison

- Requested point-to-station distance: 0 m.
- Grid-centre-to-station distance: not independently verified.
- Daymet grid elevation: 182 m.
- ECCC station elevation: 192 m.
- Elevation difference (Daymet minus ECCC): -10 m.
- Eligible common years: 10.
- Paired daily observations: 3603.
- Paired completeness: 98.63%.
- Missing observations are not interpolated.
- Data are paired by calendar date.
- Differences in daily observation boundaries may affect the comparison.

## 4. File Checksums (SHA256)

| File | SHA256 |
|---|---|
| daymet_46.485_-84.510_2015_2024_source.txt | `67daea2f1fab004891f8a03c4efe85088f72a05c7f264673e6a8ed2115492c64` |
| daymet_46.485_-84.510_2015_2024.csv | `a04def99500e08309e6ecb6cab51962f0cebc2d49fb31121112c7c32a86faebf` |
| eccc_daily_6057591_2015_2024.csv | `f8b8ebea52bbed3f460880e13d875e9506983958d3fd506bf8c1944204693ee7` |

All three file checksums were verified against the original
retrieval records in data/raw/REQUESTS.jsonl.

The full ECCC query above was reconstructed from src/fetch_data.py
because the original request log omitted the offset and properties
parameters. The original retrieval log is retained unchanged. The retrieval script now records all full request URLs, including pagination, for future downloads.

The two CSV files were originally written on Windows with CRLF line endings. Git initially normalized them to LF; the original byte representation was restored and matched to the recorded SHA256 values. Git attributes now disable line-ending conversion for raw files. Verify in a checkout with `python src/verify_data.py`.

## 5. Data Redistribution

The Daymet response and both CSV input files are committed to
data/raw/ so that the analysis can be reproduced offline.

No confidential project data or API credentials are included.

Daymet attribution: Thornton et al. (2022),
https://doi.org/10.3334/ORNLDAAC/2129.

Contains information licenced under the Data Server End-use
Licence of Environment and Climate Change Canada.

Sources: [Daymet single-pixel tool](https://daac.ornl.gov/DAYMET/guides/Daymet_SPET.html), [Daymet citations](https://daymet.ornl.gov/citations), [ECCC climate observations](https://github.com/ECCC-MSC/open-data/blob/master/docs/msc-data/climate_obs/readme_climateobs_en.md). The ECCC product is a continuously updated archive rather than a numbered release; the UTC access date and hashes identify the snapshot.
