"""Post hoc readings of the frozen replicate aggregates (attack-me round 1, researcher's decision 2026-12-15).

Usage: python -I posthoc.py <results dir> <output .tex>
Reads only the replicate-level aggregates (results/p/replicates, results/r/replicates) and summary.json.
Writes two supplement tables and prints the numbers the main text uses:
  (1) share of panel writers for whom the prediction procedure chose tau = infinity (the shared model itself),
      mean over replicates, per base, level and k (main map and negative controls);
  (2) the prediction test read with the median condition only (median > U, U as preregistered), i.e. without
      the condition that at least 80% of writers favour the per-writer fit.
Neither reading changes the preregistered rules; both are labelled post hoc in the text.
"""
import collections
import glob
import json
import sys

RES, DST = sys.argv[1], sys.argv[2]
KS = [5, 15, 50, 110]
LV = [0.001, 0.003, 0.01, 0.03]
LNAME = {0.001: r"$10^{-3}$", 0.003: r"$3\times10^{-3}$", 0.01: r"$10^{-2}$", 0.03: r"$3\times10^{-2}$"}

reps = collections.defaultdict(list)  # (base, group, face, struct, shape, level) -> list of (seed, pred dict)
eyes = collections.defaultdict(list)  # same key -> list of (seed, identification dict per k)
ALPHA_STRICT = 0.005  # fixed in decision 9 (2026-12-15) before this reading was computed
for base, d in (("R", "r"), ("P", "p")):
    for f in glob.glob(f"{RES}/{d}/replicates/*.json"):
        j = json.load(open(f, encoding="utf-8"))
        r = j["rep"]
        reps[(base, r["group"], r["face"], r["struct"], r["shape"], r["level"])].append((r["seed"], j["pred"]))
        eyes[(base, r["group"], r["face"], r["struct"], r["shape"], r["level"])].append((r["seed"], j["eye"]))


def null_key(base, shape):
    return (base, "null" if shape == 0 else "robust_null", 0, 0, shape, 0.0)


def threshold(base, shape, k):
    """U as preregistered: largest negative-control median among the five highest-numbered control seeds."""
    rs = sorted(reps[null_key(base, shape)], key=lambda x: x[0])
    top = rs[-5:]
    return max(p[str(k)]["median"] for _, p in top), [s for s, _ in top]


def fa_seeds(base, shape):
    rs = sorted(reps[null_key(base, shape)], key=lambda x: x[0])
    return rs[:-5]


def med_only(base, key, k, shape=0):
    U, _ = threshold(base, shape, k)
    rs = reps[key]
    return sum(1 for _, p in rs if p[str(k)]["median"] > U), len(rs)


def tau_inf(key, k):
    rs = reps[key]
    return sum(p[str(k)]["chosen_tau_region"]["inf"] / p[str(k)]["n"] for _, p in rs) / len(rs)


out = []
w = out.append
# (1) tau = infinity shares
w(r"\begin{table}[p]\centering\small")
w(r"\caption{Post hoc: share of panel writers for whom the prediction procedure chose $\tau=\infty$ (the shared model itself, so that the writer's prediction quantity is zero by construction), mean over replicates. Negative controls: 25 replicates; map levels: 20.}")
w(r"\label{tab:s-tauinf}")
w(r"\setlength{\tabcolsep}{3pt}")
w(r"\begin{tabular}{@{}l l r r r r@{}}\toprule")
w(r"Base & $g^*$ & $k=5$ & $k=15$ & $k=50$ & $k=110$ \\ \midrule")
printed = {}
for base in ("R", "P"):
    rows = [("none (control)", null_key(base, 0))] + [(LNAME[lv], (base, "map", 4, 0, 0, lv)) for lv in LV]
    for nm, key in rows:
        vals = [tau_inf(key, k) for k in KS]
        printed[(base, nm)] = vals
        w(f"{base} & {nm} & " + " & ".join(f"{v:.2f}" for v in vals) + r" \\")
    w(r"\addlinespace")
w(r"\bottomrule\end{tabular}\end{table}")

# (2) median-only reading
s = json.load(open(f"{RES}/summary.json", encoding="utf-8"))
w(r"\begin{table}[p]\centering\small")
w(r"\caption{Post hoc: detections by the prediction test read with the median condition only (median over writers above $U$, without the share condition), next to the identification test (main reading), for the main map. FA: negative-control detections among replicates 0 to 19 under the median-only reading. $U$ was zero in every cell, so the median-only rule detects a replicate whose median prediction quantity is positive.}")
w(r"\label{tab:s-medonly}")
w(r"\setlength{\tabcolsep}{3pt}")
w(r"\begin{tabular}{@{}l r l l l l l@{}}\toprule")
w(r"Base & $k$ & $10^{-3}$ & $3\times10^{-3}$ & $10^{-2}$ & $3\times10^{-2}$ & FA (median only) \\ \midrule")
summ = {}
for base, b in (("R", 0), ("P", 1)):
    for k in KS:
        cells = []
        for lv in LV:
            n, m = med_only(base, (base, "map", 4, 0, 0, lv), k)
            idk = s["groups"][f"{b}_4_0_0_{k}"]["levels"][str(lv)]["eye"]["k"]
            prk = s["groups"][f"{b}_4_0_0_{k}"]["levels"][str(lv)]["pred"]["k"]
            summ[(base, k, lv)] = (idk, prk, n, m)
            cells.append(f"{idk} / {n}")
        fa = sum(1 for _, p in fa_seeds(base, 0) if p[str(k)]["median"] > threshold(base, 0, k)[0])
        nf = len(fa_seeds(base, 0))
        summ[(base, k, "fa")] = (fa, nf)
        w(f"{base} & {k} & " + " & ".join(cells) + f" & {fa}/{nf} \\\\")
    w(r"\addlinespace")
w(r"\bottomrule\end{tabular}\end{table}")
w(r"\noindent Entries: identification detections / prediction detections under the median-only reading, out of 20.")

# (3) identification at a stricter level (decision 9), next to the prediction test (main reading)
strict = {}
w(r"\begin{table}[p]\centering\small")
w(r"\caption{Post hoc: detections by the identification test read at $p \le .005$ instead of $.05$, next to the prediction test (main reading), for the main map. FA: identification negative-control detections at $p \le .005$ among replicates 0 to 19. The level was fixed before this reading was computed.}")
w(r"\label{tab:s-strict}")
w(r"\setlength{\tabcolsep}{3pt}")
w(r"\begin{tabular}{@{}l r l l l l l@{}}\toprule")
w(r"Base & $k$ & $10^{-3}$ & $3\times10^{-3}$ & $10^{-2}$ & $3\times10^{-2}$ & FA ($p \le .005$) \\ \midrule")
for base in ("R", "P"):
    for k in KS:
        cells = []
        for lv in LV:
            es = eyes[(base, "map", 4, 0, 0, lv)]
            n = sum(1 for _, e in es if e[str(k)]["p"] <= ALPHA_STRICT)
            prk = summ[(base, k, lv)][1]
            strict[(base, k, lv)] = (n, len(es), prk)
            cells.append(f"{n} / {prk}")
        ctrl = sorted(eyes[null_key(base, 0)], key=lambda x: x[0])[:-5]
        fa = sum(1 for _, e in ctrl if e[str(k)]["p"] <= ALPHA_STRICT)
        strict[(base, k, "fa")] = (fa, len(ctrl))
        w(f"{base} & {k} & " + " & ".join(cells) + f" & {fa}/{len(ctrl)} \\\\")
    w(r"\addlinespace")
w(r"\bottomrule\end{tabular}\end{table}")
w(r"\noindent Entries: identification detections at $p \le .005$ / prediction detections (main reading), out of 20.")

text = "\n".join(out).replace(r"\begin{tabular}", r"\begin{tabular}")
open(DST, "w", encoding="utf-8", newline="\n").write("% Generated by posthoc.py from the frozen replicate aggregates; do not edit by hand.\n" + text + "\n")

print("tau=inf shares:")
for k_, v in printed.items():
    print(" ", k_, " ".join(f"{x:.2f}" for x in v))
print("median-only (id main / pred main / pred median-only of m):")
for base in ("R", "P"):
    for k in KS:
        print(" ", base, k, [summ[(base, k, lv)] for lv in LV], "FA", summ[(base, k, "fa")])
print("identification at p <= .005 (ident strict / of m / pred main):")
for base in ("R", "P"):
    for k in KS:
        print(" ", base, k, [strict[(base, k, lv)] for lv in LV], "FA", strict[(base, k, "fa")])
# other groups under median-only, for the text
for key in sorted(k for k in reps if k[1] in ("face", "time", "volume", "robust")):
    base, g, face, st, shape, lv = key
    print(" ", key, [med_only(base, key, k, shape) for k in KS] if shape == 0 else [med_only(base, key, 50, shape)])
