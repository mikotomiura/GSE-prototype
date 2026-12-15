"""Classify the main-map cells by the reading rule fixed in plan.md section 6 and write the supplement table.

Usage: python -I classify.py <summary.json> <out .tex> out_P.json [out_R.json]
Prints, per base, the cells the prediction test did not detect, split into "power shortfall" (attainable gain
present) and "little attainable gain", and the detected cells with their rule value.
"""
import json
import sys

SUM, DST = sys.argv[1], sys.argv[2]
OUTS = sys.argv[3:]
KS = [5, 15, 50, 110]
LV = [0.001, 0.003, 0.01, 0.03]
LNAME = {0.0: "none", 0.001: r"$10^{-3}$", 0.003: r"$3\times10^{-3}$", 0.01: r"$10^{-2}$", 0.03: r"$3\times10^{-2}$"}
BNO = {"R": "0", "P": "1"}

s = json.load(open(SUM, encoding="utf-8"))
res = {}
for p in OUTS:
    o = json.load(open(p, encoding="utf-8"))
    res[o["base"]] = o

lines = []
w = lines.append
w(r"\begin{table}[p]\centering\small")
w(r"\caption{Post hoc: gain attainable at $k$ training sessions on the calibration writers (first-order chain shrunk toward the pool, pseudo-count chosen by the median over the other 19 writers). Entries: median gain ($10^{-3}$ nats per transition) / share of writers with a positive gain; a dagger marks cells meeting the reading rule (median $>0$ and share $>0.5$), which is weaker than the share condition of the prediction test (at least 0.8). Prediction detections out of 20 (main map) in brackets.}")
w(r"\label{tab:s-attain}")
w(r"\setlength{\tabcolsep}{3pt}")
w(r"\begin{tabular}{@{}l l l l l l@{}}\toprule")
w(r"Base & $g^*$ & $k=5$ & $k=15$ & $k=50$ & $k=110$ \\ \midrule")
summary = {}
for base in ("R", "P"):
    if base not in res:
        continue
    o = res[base]
    short, little, det = [], [], []
    for lv in [0.0] + LV:
        cells = []
        for k in KS:
            c = o["cells"]["%r_%d" % (lv, k)]
            m = round(c["i"]["median"] * 1e3, 2)
            txt = ("$-$%.2f" % -m if m < 0 else "%.2f" % abs(m)) + " / %.2f" % c["i"]["share_pos"]
            if c["attainable"]:
                txt += r"$^\dagger$"
            if lv > 0:
                key = "%s_4_0_0_%d" % (BNO[base], k)
                kind = s["divergence"][key][repr(lv)]["kind"]
                pk = s["groups"][key]["levels"][repr(lv)]["pred"]["k"]
                txt += " [%d]" % pk
                tag = (lv, k)
                if kind in ("both", "pred_only"):
                    det.append((tag, c["attainable"]))
                elif c["attainable"]:
                    short.append(tag)
                else:
                    little.append(tag)
            cells.append(txt)
        w("%s & %s & %s \\\\" % (base, LNAME[lv], " & ".join(cells)))
    w(r"\addlinespace")
    summary[base] = dict(power_shortfall=short, little_gain=little, detected=det,
                         level0_attainable=any(o["cells"]["0.0_%d" % k]["attainable"] for k in KS))
w(r"\bottomrule\end{tabular}\end{table}")
open(DST, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
for base, d in summary.items():
    print(base, "not detected:", len(d["power_shortfall"]) + len(d["little_gain"]),
          "| power shortfall", len(d["power_shortfall"]), d["power_shortfall"],
          "| little gain", len(d["little_gain"]), d["little_gain"],
          "| detected (rule)", d["detected"], "| level 0 attainable", d["level0_attainable"])
