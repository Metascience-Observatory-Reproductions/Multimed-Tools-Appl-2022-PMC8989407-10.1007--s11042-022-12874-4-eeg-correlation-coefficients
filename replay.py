"""Regenerate Table 2 of PMC8989407 from MATLAB's default random stream.

Paper: Prasad D.S., Chanamallu S.R., Prasad K.S., "Optimized deformable convolution network for
detection and mitigation of ocular artifacts from EEG signal", Multimedia Tools and Applications
81, 30841-30879 (2022). https://doi.org/10.1007/s11042-022-12874-4

MATLAB's `rand` in a fresh session (or after `rng('default')`) is the Mersenne Twister seeded
with 5489, and each double is built exactly as NumPy's legacy `RandomState.random_sample` builds
it, so `np.random.RandomState(5489).random_sample()` gives MATLAB's `rand` doubles. MATLAB fills
a matrix column by column, so `rand(22, 5)` is 110 consecutive draws reshaped column-major.
`replay.m` is the MATLAB / GNU Octave version.

Run:  python replay.py   (needs only numpy; writes compare.csv; exits non-zero if any claimed
cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
METHODS = ["PSO-DCN [28]", "GWO-DCN [6]", "DPE-EWA-DCN [21]", "EFO-DCN [44]", "DS-EFO-DCN"]
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- the generating recipe ---------------------------------------------------------------
lo = np.array([0.78, 0.60, 0.92, 0.85, 0.96])        # lower bound per column
width = np.array([0.06, 0.14, 0.038, 0.06, 0.029])   # width per column

rs = np.random.RandomState(5489)                     # MATLAB: rng('default')
rs.random_sample(2395)                               # MATLAB: rand(2395,1) -- earlier draws
gen = {}
for subject in range(1, 10):                         # MATLAB: for s = 1:9
    R = rs.random_sample(110).reshape(5, 22).T       #   R = rand(22,5)   (column-major)
    gen[subject] = lo + R * width                    #   T = lo + R.*width
# every value is then printed with 5 significant digits (trailing zeros dropped)

# Cells that do not reproduce (see README, "Not explained"): Subject 6, electrodes 21-22.
NOT_CLAIMED = {(6, 21), (6, 22)}

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))
out, n_ok, n_claimed, n_unclaimed_ok = [], 0, 0, 0
for r in rows:
    s, e = int(r["Subject"]), int(r["Electrodes"])
    row = {"Subject": s, "Electrodes": e}
    for j, m in enumerate(METHODS):
        p = float(r[m])
        g = float(gen[s][e - 1, j])
        ok = float(f"{g:.5f}") == p
        if (s, e) in NOT_CLAIMED:
            n_unclaimed_ok += ok
        else:
            n_claimed += 1
            n_ok += ok
            if not ok:
                print(f"MISMATCH subject {s} electrode {e} {m}: published {r[m]}, generated {g!r}")
        row[f"{m}_published"] = r[m]
        row[f"{m}_generated"] = repr(g)
        row[f"{m}_diff"] = sci(p - g)
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("Table 2, correlation coefficients: 9 subjects x 22 electrodes x 5 methods = "
      f"{len(rows) * len(METHODS)} published cells")
for s in range(1, 10):
    cells = [(r, m) for r in out if r["Subject"] == s for m in METHODS]
    k = sum(float(f"{float(r[m + '_generated']):.5f}") == float(r[m + "_published"]) for r, m in cells)
    print(f"  Subject {s}: {k:3d} of {len(cells)} cells equal the generated value at 5 decimals "
          f"(stream positions {2395 + 110 * (s - 1)}-{2395 + 110 * s - 1})")
print(f"Subject 6, electrodes 21-22: {n_unclaimed_ok} of 10 reproduce (not claimed; they equal "
      "Subject 5, electrodes 21-22)")
print(f"\n{n_ok} of {n_claimed} claimed cells of Table 2 reproduced exactly at 5 decimals.")
sys.exit(0 if n_ok == n_claimed else 1)
