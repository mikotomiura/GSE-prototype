"""Write the supplement's cell tables from the frozen summary (no hand copying).

Usage: python -I make_tables.py <summary.json> <output .tex>
Reads only the aggregated summary of the stage-1 run (no per-writer values).
"""
import json
import sys

LEVELS = ["0.001", "0.003", "0.01", "0.03"]
LNAME = {"0.001": r"$10^{-3}$", "0.003": r"$3\times10^{-3}$", "0.01": r"$10^{-2}$", "0.03": r"$3\times10^{-2}$"}
BASE = {0: "R", 1: "P"}
KS = [5, 15, 50, 110]
KIND = {"eye_only": "I", "pred_only": "Pr", "both": "B", "neither": "N",
        "border_eye": "b(I)", "border_pred": "b(Pr)"}
FACE = {1: "Speed", 2: "Correction", 3: "Pause length"}
STRUCT = {1: "Few", 2: "Fluctuating", 3: r"Drift $\rho=0.5$", 4: r"Drift $\rho=0.9$"}


def ci(d):
    lo, hi = d["ci95"]
    return f"{d['k']}/{d['n']} [{lo:.2f}, {hi:.2f}]"


def kn(d):
    return f"{d['k']}/{d['n']}"


def sci(x):
    if x is None:
        return "--"
    if x == 0:
        return "0"
    m, e = f"{x:.1e}".split("e")
    return f"${m}\\times10^{{{int(e)}}}$"


def kind(d):
    k = KIND.get(d["kind"], d["kind"])
    if not d["counted"]:
        k += " x"
    if d.get("flags"):
        k += " *"
    return k


def main(src, dst):
    s = json.load(open(src, encoding="utf-8"))
    out = []
    w = out.append

    # S6.1 negative controls
    w(r"\begin{table}[p]\centering\small")
    w(r"\caption{Negative controls (no planted difference). FA: detections among replicates 0 to 19 with 95\% Clopper--Pearson intervals. $U$: prediction threshold (largest negative-control median among replicates 20 to 24). Secondary threshold: smallest identification $p$ among replicates 20 to 24.}")
    w(r"\label{tab:s-null}")
    w(r"\begin{tabular}{@{}l r l l l r r@{}}\toprule")
    w(r"Base & $k$ & FA identification & FA prediction & FA secondary & $U$ & Secondary threshold \\ \midrule")
    for b in (0, 1):
        for k in KS:
            n = s["null"][f"{b}_0_{k}"]
            w(f"{BASE[b]} & {k} & {ci(n['eye_FA'])} & {ci(n['pred_FA'])} & {ci(n['eye_m_FA'])} & {n['U']:.1f} & {n['Ue']:.4f} \\\\")
    w(r"\bottomrule\end{tabular}\end{table}")

    # S6.2 main map, full. Intervals depend only on the count, so they are listed once in the caption.
    cis = {}
    for b in (0, 1):
        for k in KS:
            for lv in LEVELS:
                c = s["groups"][f"{b}_4_0_0_{k}"]["levels"][lv]
                for t in ("eye", "pred", "eye_m"):
                    cis[c[t]["k"]] = tuple(c[t]["ci95"])
    cilist = "; ".join(f"{n}/20 [{lo:.2f}, {hi:.2f}]" for n, (lo, hi) in sorted(cis.items()))
    w(r"\begin{table}[p]\centering\scriptsize")
    w(r"\caption{Main map, all cells (mixed difference, stable; detections out of 20 replicates per cell). 95\% Clopper--Pearson intervals by count: " + cilist + r". Sec.: identification under the secondary (rank-rule) reading. Pred. median: range over replicates of the median prediction quantity (nats per symbol). Type (main / secondary): I identification only, B both, N neither at 0.8, b(.) borderline; x not counted (false-alarm rate of the detecting test above 0.1, for base P including the volume null); * flag on a ``both'' cell whose one side has a false-alarm rate above 0.1.}")
    w(r"\label{tab:s-map}")
    w(r"\begin{tabular}{@{}l r l l l l l l@{}}\toprule")
    w(r"Base & $k$ & $g^*$ & Identification & Prediction & Sec. & Pred. median & Type \\ \midrule")
    for b in (0, 1):
        for k in KS:
            key = f"{b}_4_0_0_{k}"
            g = s["groups"][key]
            d = s["divergence"][key]
            dm = s["divergence_matched"][key]
            for lv in LEVELS:
                c = g["levels"][lv]
                lo, hi = c["pred_median_range"]
                w(f"{BASE[b]} & {k} & {LNAME[lv]} & {c['eye']['k']} & {c['pred']['k']} & {c['eye_m']['k']} & {sci(lo)} to {sci(hi)} & {kind(d[lv])} / {kind(dm[lv])} \\\\")
            w(r"\addlinespace")
    w(r"\bottomrule\end{tabular}\end{table}")

    # S6.3 L80
    w(r"\begin{table}[p]\centering\small")
    w(r"\caption{$L_{80}$ by base and record length for the main map (main identification, prediction, secondary identification) and median training symbols per writer (one symbol per second).}")
    w(r"\label{tab:s-l80}")
    w(r"\begin{tabular}{@{}l r r l l l@{}}\toprule")
    w(r"Base & $k$ & Training symbols & Identification & Prediction & Secondary \\ \midrule")
    for b in (0, 1):
        for k in KS:
            g = s["groups"][f"{b}_4_0_0_{k}"]
            sy = g["levels"]["0.001"]["train_symbols_median_mean"]
            f = lambda x: LNAME[str(x)] if x is not None else "none"
            w(f"{BASE[b]} & {k} & {sy:,.0f} & {f(g['L80_eye'])} & {f(g['L80_pred'])} & {f(g['L80_eye_m'])} \\\\")
    w(r"\bottomrule\end{tabular}\end{table}")

    # S6.4 facets and temporal structures
    w(r"\begin{table}[p]\centering\scriptsize")
    w(r"\caption{Facet and temporal-structure groups on base R (6 replicates per cell): detections by the identification test / the prediction test / the secondary identification reading. The 95\% interval for 5/6 is [0.36, 1.00] and for 6/6 is [0.54, 1.00].}")
    w(r"\label{tab:s-facet}")
    w(r"\begin{tabular}{@{}l l l l l l@{}}\toprule")
    w(r"Difference & $g^*$ & $k=5$ & $k=15$ & $k=50$ & $k=110$ \\ \midrule")
    rows = [(f, 0) for f in (1, 2, 3)] + [(4, st) for st in (1, 2, 3, 4)]
    for face, st in rows:
        name = FACE[face] if st == 0 else STRUCT[st]
        lvs = None
        for k in KS:
            g = s["groups"].get(f"0_{face}_{st}_0_{k}")
            if g:
                lvs = list(g["levels"].keys())
                break
        for lv in lvs:
            cells = []
            for k in KS:
                c = s["groups"][f"0_{face}_{st}_0_{k}"]["levels"][lv]
                cells.append(f"{c['eye']['k']} / {c['pred']['k']} / {c['eye_m']['k']}")
            w(f"{name} & {LNAME[lv]} & " + " & ".join(cells) + r" \\")
            name = ""
        w(r"\addlinespace")
    w(r"\bottomrule\end{tabular}\end{table}")

    # S7 volume null
    w(r"\begin{table}[p]\centering\small")
    w(r"\caption{Volume null (no planted difference; per-writer length multipliers; 15 replicates). Detections with 95\% Clopper--Pearson intervals. For base P the identification and prediction rates enter the counting rule; for base R they are listed only.}")
    w(r"\label{tab:s-volume}")
    w(r"\begin{tabular}{@{}l r l l l@{}}\toprule")
    w(r"Base & $k$ & Identification & Prediction & Secondary \\ \midrule")
    for b in (1, 0):
        for k in KS:
            v = s["volume"][f"{b}_0_{k}"]
            w(f"{BASE[b]} & {k} & {ci(v['eye_FA_vol'])} & {ci(v['pred_FA_vol'])} & {ci(v['eye_m_FA_vol'])} \\\\")
    w(r"\bottomrule\end{tabular}\end{table}")

    # S8 robustness
    g1 = s["groups"]["1_4_0_1_50"]
    g0 = s["groups"]["1_4_0_0_50"]
    n1 = s["null"]["1_1_50"]
    n0 = s["null"]["1_0_50"]
    w(r"\begin{table}[p]\centering\small")
    w(r"\caption{Robustness shape (base P, $k=50$): shared-only writers with 115 sessions instead of 5. Detections (identification / prediction / secondary) and false alarms with 95\% Clopper--Pearson intervals.}")
    w(r"\label{tab:s-robust}")
    w(r"\begin{tabular}{@{}l l l l l@{}}\toprule")
    w(r"Shape & Test & $10^{-2}$ & $3\times10^{-2}$ & False alarms \\ \midrule")
    for nm, g, n in (("Main (26 $\\times$ 5)", g0, n0), ("Robustness (26 $\\times$ 115)", g1, n1)):
        a = g["levels"]["0.01"]
        c = g["levels"]["0.03"]
        for tn, tk, fk in (("Identification", "eye", "eye_FA"), ("Prediction", "pred", "pred_FA"), ("Secondary", "eye_m", "eye_m_FA")):
            w(f"{nm} & {tn} & {kn(a[tk])} & {kn(c[tk])} & {ci(n[fk])} \\\\")
            nm = ""
        w(r"\addlinespace")
    w(r"\bottomrule\end{tabular}\end{table}")

    text = "\n".join(out)
    # The class captures the tabular inside its table environment, so wide tables are narrowed by column spacing.
    text = text.replace(r"\begin{tabular}", "\\setlength{\\tabcolsep}{2.5pt}\n\\begin{tabular}")
    open(dst, "w", encoding="utf-8", newline="\n").write("% Generated by make_tables.py from the frozen summary; do not edit by hand.\n" + text + "\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
