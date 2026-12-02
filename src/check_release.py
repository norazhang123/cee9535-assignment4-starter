"""Run in a fresh checkout with the target Python 3.12 environment.
Compare regenerated tables with the committed reference and print exact package versions.
"""
from pathlib import Path
import os
os.environ["MPLBACKEND"] = "Agg"
import sys, subprocess, time, json
from importlib.metadata import version
import numpy as np
import pandas as pd
from verify_data import verify

ROOT = Path(__file__).resolve().parents[1]
assert sys.version_info[:2] == (3, 12), "Use Python 3.12 for the release test"
verify()
files = ["compare_table.csv", "seasonal_cycle.csv"]
reference = {f: pd.read_csv(ROOT / "results" / f, index_col=0) for f in files}
# Remove generated outputs only, so existing files cannot mask a failed regeneration.
for f in ["figures/compare.png", "figures/seasonal_cycle.png", "results/compare_table.csv", "results/seasonal_cycle.csv", "results/annual_completeness.csv"]:
    (ROOT / f).unlink(missing_ok=True)
start = time.perf_counter()
subprocess.run([sys.executable, str(ROOT / "src" / "analysis.py")], cwd=ROOT, check=True)
elapsed = time.perf_counter() - start
for f in files:
    actual = pd.read_csv(ROOT / "results" / f, index_col=0)
    assert actual.index.equals(reference[f].index), f"Index differs: {f}"
    assert actual.columns.equals(reference[f].columns), f"Columns differ: {f}"
    assert np.allclose(actual.to_numpy(), reference[f].to_numpy(), rtol=1e-5, atol=1e-7), f"Numbers differ: {f}"
assert (ROOT / "figures" / "compare.png").stat().st_size > 0
assert (ROOT / "figures" / "seasonal_cycle.png").stat().st_size > 0
print(pd.read_csv(ROOT / "results" / "annual_completeness.csv").to_string(index=False))
print("Python:", sys.version.split()[0])
print("PACKAGE_VERSIONS:", json.dumps({p: version(p) for p in ["numpy", "pandas", "scipy", "matplotlib", "requests"]}))
print(f"Clean-checkout analysis runtime: {elapsed:.2f} seconds")
print("PASS: input hashes, regenerated figures and numerical tables.")
