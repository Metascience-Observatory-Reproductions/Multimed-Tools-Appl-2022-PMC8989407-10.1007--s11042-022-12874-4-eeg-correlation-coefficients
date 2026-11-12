"""Consistency checks on the published tables of PMC8989407 that need no random-number generator.

Run:  python checks.py   (numpy only; reads table2.csv ... table6.csv, and sources/paper.pdf if present)
"""

import csv
import math
import shutil
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
METHODS = ["PSO-DCN [28]", "GWO-DCN [6]", "DPE-EWA-DCN [21]", "EFO-DCN [44]", "DS-EFO-DCN"]
LO = [0.78, 0.60, 0.92, 0.85, 0.96]
WIDTH = [0.06, 0.14, 0.038, 0.06, 0.029]
g5 = lambda v: float(f"{v:.5g}")   # the tables print 5 significant digits

t2 = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))
V = np.array([[float(r[m]) for m in METHODS] for r in t2])
key = [(int(r["Subject"]), int(r["Electrodes"])) for r in t2]

print("1. Table 2: range of each column over all 198 rows (9 subjects x 22 electrodes)")
for j, m in enumerate(METHODS):
    print(f"   {m:17s} min {V[:, j].min():.5f}  max {V[:, j].max():.5f}   "
          f"recipe range [{LO[j]}, {LO[j] + WIDTH[j]:.3f})")
order = np.argsort(-V, axis=1)
same_order = sum(tuple(o) == tuple(order[0]) for o in order)
print(f"   The column ranges do not overlap, so the ranking of the five methods is the same in "
      f"{same_order} of {len(V)} rows: " + " > ".join(METHODS[i] for i in order[0]))

print("\n2. Table 2: identical rows")
seen = {}
dups = []
for k, row in zip(key, map(tuple, V)):
    if row in seen:
        dups.append((seen[row], k))
    seen.setdefault(row, k)
for a, b in dups:
    print(f"   Subject {b[0]}, electrode {b[1]} is identical in all 5 columns to "
          f"Subject {a[0]}, electrode {a[1]}")
print(f"   {len(dups)} repeated rows among {len(V)}; {len(seen)} distinct rows")

print("\n3. Text, 'Performance analysis on the correlation coefficient': electrode 5 of subject 2")
r = V[key.index((2, 5))]
said = {"PSO-DCN [28]": 15.22, "GWO-DCN [6]": 44.92, "DPE-EWA-DCN [21]": 1.46, "EFO-DCN [44]": 12.29}
for j, m in enumerate(METHODS[:4]):
    pct = 100 * (r[4] - r[j]) / r[j]
    print(f"   DS-EFO-DCN {r[4]:.5f} vs {m:17s} {r[j]:.5f}: {pct:.4f}% better (text: {said[m]}%)")

print("\n4. Tables 3 and 4: each column against an integer confusion matrix with 76 positives and"
      " 573 negatives")


def measures(tp, tn, fp, fn):
    return {"Accuracy": (tp + tn) / (tp + tn + fp + fn), "Sensitivity": tp / (tp + fn),
            "Specificity": tn / (tn + fp), "Precision": tp / (tp + fp), "FPR": fp / (fp + tn),
            "FNR": fn / (fn + tp), "NPV (TN/(TN+FN))": tn / (tn + fn), "FDR": fp / (fp + tp),
            "F1-score": 2 * tp / (2 * tp + fp + fn),
            "MCC": (tp * tn - fp * fn) / math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))}


def read(name):
    rows = list(csv.reader(open(HERE / name, encoding="utf-8")))
    return rows[0][1:], {row[0].lower(): [float(x) for x in row[1:]] for row in rows[1:]}


npv_eq_spec = 0
n_cols = 0
for name in ("table3.csv", "table4.csv"):
    cols, T = read(name)
    for j, c in enumerate(cols):
        tp = round(T["sensitivity"][j] * 76)
        tn = round(T["specificity"][j] * 573)
        fp, fn = 573 - tn, 76 - tp
        M = measures(tp, tn, fp, fn)
        ok = [k for k in M if not k.startswith("NPV") and g5(M[k]) == T[k.lower()][j]]
        n_cols += 1
        npv_eq_spec += T["npv"][j] == T["specificity"][j]
        print(f"   {name[:6]} {c:22s} TP {tp:2d} TN {tn} FP {fp:2d} FN {fn}: {len(ok)} of 9 printed "
              f"measures reproduced; printed NPV {T['npv'][j]}, TN/(TN+FN) = {g5(M['NPV (TN/(TN+FN))'])}")
print(f"   Printed NPV equals printed Specificity in {npv_eq_spec} of {n_cols} columns.")
t6 = list(csv.DictReader(open(HERE / "table6.csv", encoding="utf-8")))[0]
print(f"   Table 6 confusion matrix for DS-EFO-DCN: TP {t6['True Positive']}, TN {t6['True Negative']}, "
      f"FP {t6['False Positive']}, FN {t6['False Negative']}")

print("\n5. Table 5: the three comparator columns against integer confusion matrices "
      "(1-400 positives, 1-3000 negatives)")
cols, T = read("table5.csv")
for j, c in enumerate(cols):
    fits = []
    for P in range(1, 401):
        tp = round(T["sensitivity"][j] * P)
        if g5(tp / P) != T["sensitivity"][j]:
            continue
        for N in range(1, 3001):
            tn = round(T["specificity"][j] * N)
            fp = N - tn
            if tp + fp == 0 or g5(tn / N) != T["specificity"][j]:
                continue
            if g5((tp + tn) / (P + N)) == T["accuracy"][j] and g5(tp / (tp + fp)) == T["precision"][j]:
                fits.append((P, N))
    print(f"   {c:14s} {len(fits)} (positives, negatives) pairs reproduce Accuracy, Sensitivity, "
          f"Specificity and Precision" + (f", e.g. {fits[0]}" if fits else ""))

print("\n6. Text, 'Overall performance analysis of detection': percentages")
_, T3 = read("table3.csv")
_, T4 = read("table4.csv")
for lab, pairs, said in (
        ("accuracy (Table 3)", zip(T3["accuracy"][:4], ["PSO-DCN", "GWO-DCN", "DPE-EWA-DCN", "EFO-DCN"]),
         [4.42, 0.82, 2.67, 3.02]),
        ("precision (Table 4)", zip(T4["precision"][:4], ["NN", "SVM", "EMCD+DPE-EWA-LWT", "DCN"]),
         [24.44, 5.97, 27, 15.35])):
    best = T3["accuracy"][4] if lab.startswith("acc") else T4["precision"][4]
    for (v, c), s in zip(pairs, said):
        print(f"   {lab}: DS-EFO-DCN vs {c:17s} {100 * (best - v) / v:.4f}% (text: {s}%)")

print("\n7. Table 2 in the publisher's PDF (sources/paper.pdf) against the XML transcription")
pdf = HERE / "sources" / "paper.pdf"
if pdf.exists() and shutil.which("pdftotext"):
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
    prow = []
    for line in txt.splitlines():
        f = line.split()
        if len(f) == 6 and f[0].isdigit() and 1 <= int(f[0]) <= 22 and all(x.startswith("0.") for x in f[1:]):
            prow.append([float(x) for x in f[1:]])
    P = np.array(prow)
    same = P.shape == V.shape and bool((P == V).all())
    print(f"   {len(prow)} rows of five values in the PDF; identical to table2.csv: {same}")
else:
    print("   skipped (sources/paper.pdf or pdftotext not available)")
