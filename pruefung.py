"""Nachrechnung der veröffentlichten Kreuztabelle mit Python 3, ohne externe Pakete."""
import csv
from math import erfc, exp, pi, sqrt
from pathlib import Path

with Path(__file__).with_name("terminarten.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

counts = [(int(r["erschienen"]), int(r["nicht_erschienen"])) for r in rows]
n = sum(map(sum, counts))
totals = list(map(sum, zip(*counts)))
assert (n, totals) == (1209, [1080, 129])
chi2 = 0.0
for r, pair in zip(rows, counts):
    expected = [sum(pair) * total / n for total in totals]
    chi2 += sum((obs - ref)**2 / ref for obs, ref in zip(pair, expected))
    print(r["terminart"], f"{pair[1]/sum(pair):.2%}", "erwartete Ausfälle", round(expected[1], 2))

# Geschlossene Form der Überlebensfunktion für genau drei Freiheitsgrade.
assert len(rows) == 4 and len(totals) == 2
z = sqrt(chi2 / 2)
p = erfc(z) + 2*z*exp(-z*z)/sqrt(pi)
print(f"Chi²={chi2:.3f}  p={p:.6f}  Cramérs V={sqrt(chi2/n):.3f}")
