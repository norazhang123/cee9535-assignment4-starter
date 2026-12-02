"""Daily maximum temperature comparison:
Daymet V4 R1 vs ECCC Sault Ste Marie A, 2015-2024.

Adapted from the CEE9535 Assignment 4 starter repository.
Runs offline using committed raw data.
"""

from pathlib import Path
import os
os.environ['MPLBACKEND'] = 'Agg'
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from a4_compare import (
    align,
    bias_table,
    eligible_years,
    bootstrap_bias_by_year
)

SEED = 9535

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
FIG = ROOT / "figures"
RES = ROOT / "results"


def main():

    FIG.mkdir(exist_ok=True)
    RES.mkdir(exist_ok=True)

    from verify_data import verify
    verify()

    # 1. Read raw data
    dm = pd.read_csv(
        RAW / "daymet_46.485_-84.510_2015_2024.csv"
    )

    obs = pd.read_csv(
        RAW / "eccc_daily_6057591_2015_2024.csv"
    )

    # 2. Prepare dates
    dm["date"] = (
        pd.to_datetime(dm["year"].astype(str), format="%Y")
        + pd.to_timedelta(dm["yday"] - 1, unit="D")
    )

    obs["date"] = pd.to_datetime(obs["LOCAL_DATE"])

    # Exclude missing observations
    # Retain estimated observations
    obs.loc[
        obs["MAX_TEMPERATURE_FLAG"] == "M",
        "MAX_TEMPERATURE"
    ] = np.nan

    # Additional check: no duplicate dates
    assert dm["date"].is_unique
    assert obs["date"].is_unique

    # 3. Align and check completeness
    matched = pd.concat({
        "obs": obs.set_index("date")["MAX_TEMPERATURE"],
        "grid": dm.set_index("date")["tmax"]
    }, axis=1).sort_index().reset_index()

    matched["year"] = matched["date"].dt.year

    matched['paired'] = matched['obs'].notna() & matched['grid'].notna()
    completeness = matched.groupby('year').agg(ECCC_valid=('obs', 'count'), Daymet_valid=('grid', 'count'), paired_days=('paired', 'sum'))
    completeness['expected_days'] = [pd.Timestamp(f'{y}-12-31').dayofyear for y in completeness.index]
    completeness['paired_pct'] = 100 * completeness['paired_days'] / completeness['expected_days']
    completeness['eligible'] = completeness['paired_pct'] >= 90
    completeness.to_csv(RES / 'annual_completeness.csv')
    years = eligible_years(matched)

    assert len(years) >= 5, "Fewer than five eligible years"

    valid = matched[
        matched["year"].isin(years)
    ]

    df = align(
        valid.set_index("date")["obs"],
        valid.set_index("date")["grid"]
    )

    # 4. Statistics
    bt = bias_table(df.a, df.b)

    boot_df = df.rename(
        columns={"a": "obs", "b": "grid"}
    ).copy()

    boot_df["year"] = boot_df.index.year

    ci = bootstrap_bias_by_year(
        boot_df,
        year_col="year",
        obs="obs",
        grid="grid",
        B=2000,
        level=0.95,
        seed=SEED
    )

    table = pd.DataFrame([{
        "Common years": df.index.year.nunique(),
        "Common daily records": bt["n"],
        "Mean ECCC Tmax (°C)": bt["mean_obs"],
        "Mean Daymet Tmax (°C)": bt["mean_grid"],
        "Bias (°C)": bt["bias"],
        "95% CI lower (°C)": ci[1],
        "95% CI upper (°C)": ci[2],
        "Pearson correlation": bt["pearson"],
        "Spearman correlation": bt["spearman"],
        "RMSE (°C)": bt["rmse"]
    }]).T

    table.columns = ["Value"]

    table.to_csv(RES / "compare_table.csv")

    # 5. Time series and scatter plot
    fig, ax = plt.subplots(1, 2, figsize=(14, 5))

    ax[0].plot(
        df.index, df.a,
        label="ECCC station",
        color="steelblue", linewidth=0.8
    )

    ax[0].plot(
        df.index, df.b,
        label="Daymet V4 R1",
        color="darkorange", linewidth=0.8,
        alpha=0.7
    )

    ax[0].set_xlabel("Date")
    ax[0].set_ylabel("Daily maximum temperature (°C)")
    ax[0].set_title("(a) Daily Tmax time series")
    ax[0].legend()
    ax[0].grid(alpha=0.2)

    ax[1].scatter(
        df.a, df.b,
        s=8, alpha=0.3, color="steelblue"
    )

    lo = min(df.a.min(), df.b.min()) - 2
    hi = max(df.a.max(), df.b.max()) + 2

    ax[1].plot(
        [lo, hi], [lo, hi],
        "--", color="black", label="1:1 line"
    )

    ax[1].set_xlim(lo, hi)
    ax[1].set_ylim(lo, hi)
    ax[1].set_aspect("equal", adjustable="box")

    ax[1].set_xlabel("ECCC observed Tmax (°C)")
    ax[1].set_ylabel("Daymet gridded Tmax (°C)")
    ax[1].set_title("(b) Daymet vs ECCC")
    ax[1].legend()
    ax[1].grid(alpha=0.2)

    fig.suptitle(
        "Daily Maximum Temperature Comparison\n"
        "Sault Ste Marie A, 2015–2024"
    )

    fig.tight_layout()

    fig.savefig(
        FIG / "compare.png",
        dpi=300, bbox_inches="tight"
    )

    plt.close(fig)

    # 6. Seasonal cycle
    seasonal = df.groupby(df.index.month).mean()

    seasonal.columns = ["ECCC Tmax", "Daymet Tmax"]
    seasonal.index.name = "Month"

    seasonal["Bias"] = (
        seasonal["Daymet Tmax"]
        - seasonal["ECCC Tmax"]
    )

    seasonal.to_csv(RES / "seasonal_cycle.csv")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.plot(
        seasonal.index, seasonal["ECCC Tmax"],
        "o-", color="steelblue",
        label="ECCC station"
    )

    ax.plot(
        seasonal.index, seasonal["Daymet Tmax"],
        "s--", color="darkorange",
        label="Daymet V4 R1"
    )

    ax.axhline(
        0, color="gray",
        linestyle=":", linewidth=1
    )

    ax.set_xticks(range(1, 13))

    ax.set_xticklabels([
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ])

    ax.set_xlabel("Month")
    ax.set_ylabel("Mean daily maximum temperature (°C)")

    ax.set_title(
        "Seasonal Cycle of Daily Maximum Temperature\n"
        "Sault Ste Marie A, 2015–2024"
    )

    ax.legend()
    ax.grid(alpha=0.2)

    fig.tight_layout()

    fig.savefig(
        FIG / "seasonal_cycle.png",
        dpi=300, bbox_inches="tight"
    )

    plt.close(fig)

    # 7. Reproducibility checks
    assert len(df) > 0, "No paired records"

    assert (FIG / "compare.png").exists()
    assert (FIG / "seasonal_cycle.png").exists()
    assert (RES / "compare_table.csv").exists()
    assert (RES / "seasonal_cycle.csv").exists()
    assert (RES / "annual_completeness.csv").exists()

    assert np.isfinite(
        table.to_numpy(dtype=float)
    ).all(), "Non-finite results"

    assert np.isfinite(
        seasonal.to_numpy(dtype=float)
    ).all()

    print(table.round(4))
    print("\nAll reproducibility checks passed.")
    print("Analysis completed successfully.")


if __name__ == "__main__":
    main()
