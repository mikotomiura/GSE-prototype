"""Post hoc boundary marks for the main map (attack-me round 1, item 9; researcher's decision 2026-12-15).

Usage: python -I boundary.py
A cell is marked as near a classification boundary if, for either test, the 95% Clopper-Pearson interval of its
detection count out of 20 contains 0.8 or 0.5. Counts are copied from Table 2 of the manuscript (main reading),
which make_tables.py generated from summary.json. Prints the marked cells and the type counts without them.
Descriptive only; the preregistered classification uses the point thresholds.
"""
from scipy.stats import beta

N = 20
# (base, k): [(ident, pred) at 1e-3, 3e-3, 1e-2, 3e-2], type string as in Table 2
MAP = {
    ("R", 5): ([(7, 0), (13, 0), (20, 0), (20, 0)], "NNII"),
    ("R", 15): ([(14, 0), (17, 0), (20, 0), (20, 7)], "NIII"),
    ("R", 50): ([(15, 0), (20, 0), (20, 9), (20, 20)], "NIIB"),
    ("R", 110): ([(17, 0), (20, 6), (20, 7), (20, 20)], "xxxB"),
    ("P", 5): ([(15, 0), (20, 0), (20, 0), (20, 0)], "Nxxx"),
    ("P", 15): ([(15, 0), (20, 0), (20, 0), (20, 10)], "NIII"),
    ("P", 50): ([(18, 0), (20, 0), (20, 16), (20, 19)], "IIBB"),
    ("P", 110): ([(19, 0), (20, 3), (20, 5), (20, 20)], "IIIB"),
}
LV = ["1e-3", "3e-3", "1e-2", "3e-2"]


def cp(x, n=N):
    lo = 0.0 if x == 0 else beta.ppf(0.025, x, n - x + 1)
    hi = 1.0 if x == n else beta.ppf(0.975, x + 1, n - x)
    return lo, hi


def crosses(x):
    lo, hi = cp(x)
    return [t for t in (0.5, 0.8) if lo <= t <= hi]


counts, counts_clear, marked = {}, {}, []
for (b, k), (cells, types) in MAP.items():
    for (i, p), t, lv in zip(cells, types, LV):
        ci, cpred = crosses(i), crosses(p)
        near = bool(ci or cpred)
        counts[t] = counts.get(t, 0) + 1
        if near:
            marked.append((b, k, lv, t, i, p, ci, cpred))
        else:
            counts_clear[t] = counts_clear.get(t, 0) + 1

print("all cells:", dict(sorted(counts.items())))
print("cells not near a boundary:", dict(sorted(counts_clear.items())))
print("marked cells (base, k, level, type, ident, pred, ident crosses, pred crosses):")
for m in marked:
    print("  ", m)

# Smallest identification-minus-prediction difference per type among marked cells (round 2 correction:
# the manuscript had generalised the identification-only minimum to all marked cells).
by_type = {}
for b, k, lv, t, i, p, ci, cpred in marked:
    by_type.setdefault(t, []).append(i - p)
print("difference among marked cells by type (min, max):", {t: (min(v), max(v)) for t, v in sorted(by_type.items())})
