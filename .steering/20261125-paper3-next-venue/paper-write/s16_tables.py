"""補足 S16 の表を gain-source の summary.json（集計値だけ）から組む。手で写さない。
使い方: python3 -I s16_tables.py <summary.json> > s16_tables.tex"""
import json, sys

s = json.load(open(sys.argv[1], encoding="utf-8"))
F, S = s["F"], s["S"]
K = ["5", "15"]


def n(x, d=3):
    if x is None:
        return "--"
    if x != 0 and abs(x) < 10 ** -d:
        m, e = f"{x:.1e}".split("e")
        return f"${m}\\times10^{{{int(e)}}}$".replace("$-", "$-")
    v = f"{x:.{d}f}"
    return v.replace("-", "$-$") if v.startswith("-") else v


def r(x):
    return n(x, 2)


out = []
A = out.append
# F
A("\\begin{center}\\small")
A("\\begin{tabular}{lrrrrrrr}\n\\toprule")
A("$k$ & GF & G3 & $\\varphi$ & G3$-$GF & G3$>$GF & GF$>0$ & GF$\\ge$G3/2 \\\\\n\\midrule")
for k in K:
    f = F[k]
    A(f"{k} & {n(f['GF'])} & {n(f['G3'])} & {r(f['phi'])} & {n(f['D'])} & {f['n_pos']} of 17 & {r(f['GF_better_share'])} & {f['n_GF_ge_half_G3']} of 17 \\\\")
A("\\bottomrule\n\\end{tabular}\n\\end{center}")
A("% F の続き（四分位・区間・τ）")
for k in K:
    f = F[k]
    taus = ", ".join(f"{('$\\infty$' if t == 'inf' else ('$10^6$' if t == '1000000' else f'{int(t):,}'))}: {c}" for t, c in f["chosen_tau"].items())
    A(f"% k={k}: GF quartiles [{n(f['GF_q25'])}, {n(f['GF_q75'])}]; interval GF [{n(f['ci_GF'][0])}, {n(f['ci_GF'][1])}], phi [{r(f['ci_phi'][0])}, {r(f['ci_phi'][1])}]; chosen tau {taus}; GF at tau=0 {n(f['GF_tau0'])}; unsolved {f['unsolved']}; marginal diff {n(f['eval_marginal_diff'])}; order axis zero {n(f['order_axis']['zero_order'])} hmm3 {n(f['order_axis']['hmm3'])} remainder {n(f['order_axis']['remainder_ar3'])}")
# S: U
lab = {"W": "stable", "P": "persisting", "I": "non-persisting (control)", "N": "none"}
for k in K:
    U = S[k]["U"]
    A(f"% S U k={k}")
    A("\\begin{center}\\small")
    A("\\begin{tabular}{llrrrrrrl}\n\\toprule")
    A(f"\\multicolumn{{9}}{{l}}{{$k={k}$}} \\\\")
    A("$g^*$ & Differences & $U$ & mean & ar3 & per writer & $(M_c-M_I)/g^*$ & $A_c$ & Seeds in band \\\\\n\\midrule")
    for g in ["0.03", "0.01"]:
        for c in ["W", "P"]:
            u = U[f"{c}_{g}"]
            gs = "$3\\times10^{-2}$" if g == "0.03" else "$10^{-2}$"
            A(f"{gs} & {lab[c]} & {r(u['U'])} & {r(u['mean'])} & {n(u['U_ar3'])} & {r(u['per_writer_diff'])} & {r(u['medians_diff'])} & {r(u['A'])} & {u['same_band']} of {u['n_seeds']} \\\\")
    A("\\bottomrule\n\\end{tabular}\n\\end{center}")
    A(f"% control loss 3e-2 {n(U['control_loss_0.03'])} 1e-2 {n(U['control_loss_0.01'])}; P-W 3e-2 {r(U['P_minus_W_0.03'])} 1e-2 {r(U['P_minus_W_0.01'])}")
# S: cells
for k in K:
    C = S[k]["cells"]
    A(f"% S cells k={k}")
    A("\\begin{center}\\small")
    A("\\begin{tabular}{lrrrrrrrr}\n\\toprule")
    A(f"\\multicolumn{{9}}{{l}}{{$k={k}$}} \\\\")
    A("Cell & $M$ & range of $m_r$ & per-person & shared & $\\tau$: 0 / inner / $10^6$ / $\\infty$ & shared fraction & realized & $\\nu$ \\\\\n\\midrule")
    for key in ["N_0", "W_0.03", "P_0.03", "I_0.03", "W_0.01", "P_0.01", "I_0.01"]:
        c = C[key]
        t = c["chosen_tau"]
        sf = c["shared_fraction"]
        sfs = "--" if sf["expected"] is None else f"{r(sf['expected'])} / {r(sf['actual'])}"
        name = key.replace("_0.03", ", $3\\times10^{-2}$").replace("_0.01", ", $10^{-2}$").replace("N_0", "N")
        A(f"{name} & {n(c['M'])} & [{n(c['m_min'])}, {n(c['m_max'])}] & {n(c['self_median'])} & {n(c['pool_median'])} & {t['zero']} / {t['inside']} / {t['top_finite']} / {t['inf']} & {sfs} & {n(c['realized_median'])} & {n(c['nu'])} \\\\")
    A("\\bottomrule\n\\end{tabular}\n\\end{center}")
    A("% better share / hmm3-to-remainder / n_train: " + "; ".join(f"{key} {r(C[key]['better_share'])} / {r(C[key]['ratio_to_remainder'])} / {C[key]['n_train']:.0f}" for key in C))
ratio = {key: S["15"]["cells"][key]["M"] / S["5"]["cells"][key]["M"] for key in S["5"]["cells"]}
A("% M(k=15)/M(k=5): " + "; ".join(f"{k_} {r(v)}" for k_, v in ratio.items()))
print("\n".join(out))
