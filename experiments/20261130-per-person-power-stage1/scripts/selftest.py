"""門（conditions.md V1）。合成だけ（P-RBAG と P-RNULL は base_r.py と run_plan.py null-gate R が担う）。

使い方: python3 -I selftest.py <out.json> <jobs> [--quick] [--mut xN]
--quick は時間のかかる門（P-CENTER・P-CAL・P-POS）を外す（変異の回しに使う）。
変異: x1〜x12（conditions.md V1）。x8 は tau-extend の m6（評価の単位を学習に 1 つ混ぜる）。
"""
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_p as BP  # noqa: E402
import oracle as OR  # noqa: E402
import pinned7 as W  # noqa: E402
import rep as RP  # noqa: E402
import run_plan as RPL  # noqa: E402
import summarize as SM  # noqa: E402
import transform as TR  # noqa: E402
import writers as WR  # noqa: E402

SEED = WR.SEED
SMALL = 9  # 小さい形の番号（selftest の中だけで WR.SHAPES に足す）
DEL = TR.DEL


def set_mut(m):
    for mod in (TR, WR, OR, RP, SM):
        mod.MUT.clear()
    if m is None:
        return
    target = dict(x1=WR, x2=WR, x3=WR, x4=OR, x5=WR, x6=RP, x7=TR, x9=SM, x10=WR, x11=WR, x12=OR)
    if m == "x8":
        W.ml.set_mut({"m6"})
    else:
        target[m].MUT.add(m)


def p_sessions(n, seed):
    rng = np.random.default_rng([SEED, seed])
    return [BP.session(rng, BP.draw_L(rng)) for _ in range(n)]


HAND = [(100, "alphabetic"), (400, "alphabetic"), (2600, "backspace"), (2700, "backspace"), (2900, "alphabetic"),
        (6000, "space")]
HAND2 = [(0, "alphabetic"), (50, "navigation"), (3000, "delete"), (3100, "alphabetic")]
HAND3 = [(5000, "space")]
HAND4 = [(100, "alphabetic"), (300, "backspace"), (400, "backspace"), (3000, "alphabetic"), (3200, "space")]
HAND5 = [(100, "alphabetic"), (2500, "backspace"), (2600, "backspace"), (5000, "alphabetic"), (5200, "space")]


class FakeRng:
    """P-HAND の q = 1 の追加: random() は 0、geometric() は 1。"""

    def random(self):
        return 0.0

    def geometric(self, p):
        return 1


# ---------------------------------------------------------------- 門
def g_id(sess):
    ok = True
    for pr in sess + [HAND, HAND2, HAND3, HAND4, HAND5]:
        for face in (TR.SPEED, TR.CORR, TR.PAUSE, TR.MIX):
            out = TR.apply(pr, 0.0, np.array([1.0, -1.0, 0.5]), face, np.random.default_rng(1))
            ok = ok and out == list(pr)
    return dict(ok=ok)


def gaps(pr):
    out, prev = [], 0
    for t, _ in pr:
        out.append(t - prev)
        prev = t
    return out


def g_face(sess):
    ok_s = ok_p = ok_c = True
    up = down = before = 0
    for pr in sess:
        g0 = gaps(pr)
        gs = gaps(TR.check(TR.speed(pr, math.e)))
        ok_s = ok_s and len(gs) == len(g0) and all(b == a for a, b in zip(g0, gs) if a >= 2000)
        gp = gaps(TR.check(TR.pause(pr, 0.5)))
        ok_p = ok_p and len(gp) == len(g0) and all(b == a for a, b in zip(g0, gp) if a < 2000)
        nd = sum(1 for _, c in pr if c in DEL)
        before += nd
        cu = TR.check(TR.correct(pr, 1.0, np.random.default_rng(2)))
        up += sum(1 for _, c in cu if c in DEL)
        # 直しの追加は 2 秒以上の間隔の数を変えない（足す押下の間隔は 2 秒未満・R1-3）
        ok_c = ok_c and sum(1 for d in gaps(cu) if d >= 2000) == sum(1 for d in g0 if d >= 2000)
        down += sum(1 for _, c in TR.check(TR.correct(pr, -1.0, np.random.default_rng(3))) if c in DEL)
    return dict(ok=ok_s and ok_p and ok_c and up > before > down, speed=ok_s, pause=ok_p, corr_pauses=ok_c,
                dels=[down, before, up])


def g_hand():
    a = "alphabetic"
    want_speed = [(200, a), (800, a), (3000, "backspace"), (3200, "backspace"), (3600, a), (6700, "space")]
    want_pause = [(100, a), (400, a), (2400, "backspace"), (2500, "backspace"), (2700, a), (4700, "space")]
    want_drop = [(100, a), (400, a), (2600, a), (5700, "space")]
    # 連なりの後の間隔（2600）が前の間隔（200）より大きいので、つないだ間隔は 2600（休止を残す）
    want_drop2 = [(100, a), (2700, a), (2900, "space")]
    # 連なりの前後がどちらも休止（2400・2400）なら、つないだ間隔は 2400 で、休止は 2 つから 1 つに減る（D2 に書いた）
    want_drop3 = [(100, a), (2500, a), (2700, "space")]
    bs = "backspace"
    # 足す間隔は 2 秒未満の間隔（100・300・100・200）の中央値 150
    want_add = [(100, a), (250, bs), (400, a), (700, a), (850, bs), (1000, a), (3200, bs), (3300, bs), (3500, a),
                (3650, bs), (3800, a), (6900, "space")]
    got = dict(speed=TR.speed(HAND, 2.0), pause=TR.pause(HAND, 0.5), drop=TR.correct(HAND, -math.inf, np.random.default_rng(4)),
               drop2=TR.correct(HAND4, -math.inf, np.random.default_rng(4)),
               drop3=TR.correct(HAND5, -math.inf, np.random.default_rng(4)), add=TR.correct(HAND, 50.0, FakeRng()))
    want = dict(speed=want_speed, pause=want_pause, drop=want_drop, drop2=want_drop2, drop3=want_drop3, add=want_add)
    res = {k: got[k] == want[k] for k in want}
    return dict(ok=all(res.values()), parts=res)


def fake_bag(n=200):
    return p_sessions(n, 9100)


def g_nodup(bag):
    D = WR.base_draw(WR.B_R, 0, 9001, WR.SHAPES[0], bag=bag)
    ok = True
    P = WR.SHAPES[0]["P"]
    for i, ids in enumerate(D["idx"]):
        ok = ok and len(set(ids)) == len(ids)
        if i < P:
            n = len(ids)
            A = set(ids[j] for j in W.EY.a_idx(n, 110, WR.H_EVAL))
            B = set(ids[j] for j in W.EY.b_idx(n, WR.H_EVAL))
            ok = ok and not (A & B)
    return dict(ok=ok)


def g_bagsplit(bag):
    """R の評価の土台が、その複製のほかの単位にも、神託の誰の長い記録にも入らない（R1-2・x11・x12）。"""
    D = WR.base_draw(WR.B_R, 0, 9010, WR.SHAPES[0], bag=bag)
    P, n = WR.SHAPES[0]["P"], WR.SHAPES[0]["Pu"]
    ev = {(i, j) for i in range(P) for j in range(n - WR.H_EVAL, n)}
    ev_ids = [D["idx"][i][j] for i, j in ev]
    other = [x for i, ids in enumerate(D["idx"]) for j, x in enumerate(ids) if (i, j) not in ev]
    rep_ok = len(set(ev_ids)) == len(ev_ids) and not (set(ev_ids) & set(other))
    keep = (OR.N_CAL, OR.EVAL_ROWS, OR.LONG_ROWS, OR.N_EVPOOL)
    OR.N_CAL, OR.EVAL_ROWS, OR.LONG_ROWS, OR.N_EVPOOL = 6, 3000, 30000, 60
    try:
        rows = [len(WR.symbols_of(pr)) for pr in bag]
        recs = OR.cal_writers(WR.B_R, bag=bag, bag_rows=rows)
    finally:
        OR.N_CAL, OR.EVAL_ROWS, OR.LONG_ROWS, OR.N_EVPOOL = keep
    ev_all = {j for r in recs for j in r["ev_ids"]}
    long_all = {j for r in recs for j in r["long_ids"]}
    or_ok = not (ev_all & long_all)
    return dict(ok=rep_ok and or_ok, rep=rep_ok, oracle=or_ok)


def small_shape(P=4, Pu=11, O=3, Ou=5, ks=(5,)):
    WR.SHAPES[SMALL] = dict(P=P, Pu=Pu, O=O, Ou=Ou, ks=list(ks))
    return WR.SHAPES[SMALL]


def g_diff():
    D = WR.base_draw(WR.B_P, SMALL, 9002, small_shape())
    return dict(ok=not np.array_equal(D["delta"][0], D["delta"][1]))


def g_plant0(jobs):
    small_shape()
    row = dict(base=WR.B_P, face=WR.F_MIX, struct=WR.S_STABLE, shape=SMALL, level=0.0, seed=9003)
    writers, P, info, D = WR.build(row, 0.0, jobs=jobs)
    ok = all(np.array_equal(u["seqs"][0], WR.symbols_of(pr)) for ws, ss in zip(writers, D["sess"]) for u, pr in zip(ws, ss))
    return dict(ok=ok)


def g_crn(bag):
    sh = small_shape()
    a = WR.base_draw(WR.B_P, SMALL, 9004, sh, li=0)
    b = WR.base_draw(WR.B_P, SMALL, 9004, sh, li=3)
    c = WR.base_draw(WR.B_R, SMALL, 9004, sh, bag=bag, li=0)
    d = WR.base_draw(WR.B_R, SMALL, 9004, sh, bag=bag, li=3)
    ok = a["sess"] == b["sess"] and all(np.array_equal(x, y) for x, y in zip(a["delta"], b["delta"])) and c["idx"] == d["idx"]
    return dict(ok=ok)


def g_few():
    return dict(ok=all((WR.lam_of(WR.S_FEW, 1.0, i) > 0) == (i % 4 == 0) for i in range(43)))


def g_drift():
    out = {}
    ok = True
    for s, rho in ((WR.S_DRIFT05, 0.5), (WR.S_DRIFT09, 0.9), (WR.S_WOBBLE, 0.5)):
        X = []
        for w in range(1000):
            rng0 = np.random.default_rng([SEED, 9005, w])
            dirs = WR.directions(rng0.standard_normal(3), s, 115, np.random.default_rng([SEED, 9006, w]))
            X.append(np.array(dirs))
        X = np.array(X)  # 1000 × 115 × 3
        a = X[:, :-1, :].ravel()
        b = X[:, 1:, :].ravel()
        r = float(np.corrcoef(a, b)[0, 1])
        v = float(X.var())
        good = abs(r - rho) <= 0.02 and (s == WR.S_WOBBLE or abs(v - 1) <= 0.05)
        ok = ok and good
        out[str(s)] = dict(corr=r, var=v, ok=good)
    return dict(ok=ok, parts=out)


def g_vol(bag, jobs):
    sh = small_shape(P=17, Pu=6, O=3, Ou=5)
    ok = True
    parts = {}
    for b in (WR.B_P, WR.B_R):
        D = WR.base_draw(b, SMALL, 9007, sh, bag=bag if b == WR.B_R else None, volume=True)
        with ProcessPoolExecutor(jobs) as ex:
            tot = list(ex.map(_rows_total, [D["sess"][i] for i in range(sh["P"])]))
        ratio = max(tot) / min(tot)
        parts[str(b)] = ratio
        ok = ok and ratio >= 2.0
    return dict(ok=ok, ratio=parts)


def _rows_total(sess):
    return sum(len(WR.symbols_of(pr)) for pr in sess)


def g_oracle():
    L = [np.array([[5, 1, 0], [2, 3, 1], [0, 4, 2]]), np.array([[1, 1, 1], [0, 6, 2], [3, 0, 1]]),
         np.array([[2, 0, 3], [1, 1, 1], [4, 2, 0]])]
    E = [np.array([[1, 2, 0], [0, 1, 3], [2, 0, 1]]), np.array([[0, 1, 1], [2, 2, 0], [1, 1, 1]]),
         np.array([[3, 0, 0], [0, 0, 2], [1, 1, 0]])]
    got = OR.gains(L, E)
    want = []
    for w in range(3):
        oth = [L[v] for v in range(3) if v != w]
        num, den = 0.0, 0
        for j in range(3):
            own_row = [L[w][j][c] + 0.5 for c in range(3)]
            pool_row = [sum(o[j][c] for o in oth) + 0.5 for c in range(3)]
            for c in range(3):
                e = int(E[w][j][c])
                num += e * (math.log(own_row[c] / sum(own_row)) - math.log(pool_row[c] / sum(pool_row)))
                den += e
        want.append(num / den)
    return dict(ok=all(abs(a - b) <= 1e-12 for a, b in zip(got, want)), got=got, want=want)


def g_cal(jobs):
    keep = (OR.N_CAL, OR.EVAL_ROWS, OR.LONG_ROWS)
    OR.N_CAL, OR.EVAL_ROWS, OR.LONG_ROWS = 8, 7200, 36000
    try:
        recs = OR.cal_writers(WR.B_P)
        with ProcessPoolExecutor(jobs) as ex:
            c = OR.Calib(WR.B_P, recs, jobs, ex=ex).calibrate(1e-2, WR.F_MIX)
    finally:
        OR.N_CAL, OR.EVAL_ROWS, OR.LONG_ROWS = keep
    return dict(ok=bool(c["reach"] and c["ok"]), cal=c)


def g_match(jobs):
    """sens の run_rep と rep.run_pred に同じ単位を入れ、書き手ごとの値がビットで同じ。"""
    SY, RS = W.SY, W.RS
    keep = SY.SHAPES["coauthor"]
    SY.SHAPES["coauthor"] = dict(i=0, ds="coauthor", H=5, P=4, Pu=11, O=3, Ou=5, nseq=1, L=(150, 200), ks=[1, 5])
    try:
        seed = 2026111001
        m0s = {3: SY.make_m0(3, seed)}
        r = dict(strand="dose", shape="coauthor", K=3, g=0.0, seed=9008, no=0)
        A = RS.run_rep(r, {}, m0s, seed, jobs)
        writers, _, _, P = SY.build("coauthor", 3, 9008, SY.lam_rule("dose", 0.0), m0s[3], seed)
        B, _, _ = RP.run_pred(writers, P, 5, [1, 5], seed, 0, jobs, mut=sorted(W.ml.MUT))
    finally:
        SY.SHAPES["coauthor"] = keep
    strip = lambda x: {k: x[k] for k in ("pool", "n_eval", "k")}  # noqa: E731
    same = [strip(a) == strip(b) for a, b in zip(A["writers"], B)]
    return dict(ok=len(A["writers"]) == len(B) == 4 and all(same), same=same)


def g_split():
    n, H_ = WR.SHAPES[0]["Pu"], WR.H_EVAL
    ok = True
    test = list(range(n - H_, n))
    for k in WR.SHAPES[0]["ks"]:
        tr, te = W.DT.split(n, k, H_)
        ok = ok and te == test and not (set(tr) & set(te))
        A = W.EY.a_idx(n, k, H_)
        ok = ok and not (set(A) & set(test))
    units = [[dict(id=(w, j), seqs=[], pflag=[]) for j in range(n if w < 3 else 5)] for w in range(5)]
    for w in range(3):
        pu = W.ml.pool_units(units, H_, exclude=w)
        ids = {u["id"] for u in pu}
        ok = ok and not any(i[0] == w for i in ids)
        for v in range(3):
            ok = ok and not any((v, j) in ids for j in range(n - H_, n))
    return dict(ok=ok)


def g_rule():
    """手で作った複製の要約で U・DR・FA・FA_vol・L80・分かれる領域。境界を含む。"""
    reps = []

    def add(level, seed, p, med, share, struct=0, face=4, base=1, shape=0):
        reps.append(dict(base=base, face=face if level > 0 else 0, struct=struct, shape=shape, level=level, seed=seed,
                         eye={"50": dict(p=p)}, pred={"50": dict(median=med, share=share)}))
    # 陰性対照 15: U は番号の大きい 5 種（10〜14）の最大 = 0.010（FA の種 3 に 0.5 を置き、x9 で U が変わる）。FA は種 0〜9
    for s in range(15):
        med = {12: 0.010, 3: 0.5}.get(s, 0.001)
        p = 0.05 if s == 5 else 0.5           # 種 5 は p がちょうど 0.05（見分けは検出する）
        share = 0.9 if s in (5, 6) else 0.5  # 種 5・6 は予測の良い側 0.9 だが中央値 0.001 < U
        add(0.0, s, p, med, share)
    # 量の帰無 15: 見分け 1 種（p = 0.01）・予測 2 種（中央値 0.02 > U・良い側 0.8）
    for s in range(15):
        add(0.0, s, 0.01 if s == 0 else 0.6, 0.02 if s in (0, 1) else 0.0, 0.8, struct=5)
    # 段: 1e-3 は見分け 7/10・予測 0/10、3e-3 は見分け 8/10・予測 6/10（中央値ちょうど U の種 0 は検出しない・良い側ちょうど
    #     0.8 の種 1〜6 は検出する）、1e-2 は見分け 10/10・予測 5/10（ちょうど 0.5 は「≤ 0.5」）、3e-2 は両方 10/10
    for s in range(10):
        add(1e-3, s, 0.01 if s < 7 else 0.2, 0.02, 0.5)
        add(3e-3, s, 0.01 if s < 8 else 0.2, 0.010 if s == 0 else 0.02, 0.8 if s < 7 else 0.5)
        add(1e-2, s, 0.01, 0.02, 0.8 if s < 5 else 0.79)
        add(3e-2, s, 0.01, 0.03, 0.95)
    S = SM.summarize(reps)
    nl = S["null"]["1_0_50"]
    g = S["groups"]["1_4_0_0_50"]
    dv = S["divergence"]["1_4_0_0_50"]
    dm = S["divergence_matched"]["1_4_0_0_50"]
    vol = S["volume"]["1_0_50"]
    L = [repr(x) for x in SM.LEVELS]
    checks = dict(
        U=nl["U"] == 0.010 and nl["Ue"] == 0.5 and nl["U_seeds"] == [10, 11, 12, 13, 14],
        eye_FA=nl["eye_FA"]["k"] == 1 and nl["eye_FA"]["n"] == 10,
        pred_FA=nl["pred_FA"]["k"] == 0,
        eye_m_FA=nl["eye_m_FA"]["k"] == 1,
        vol=vol["eye_FA_vol"]["k"] == 1 and vol["pred_FA_vol"]["k"] == 2 and vol["pred_FA_vol"]["n"] == 15
        and vol["eye_m_FA_vol"]["k"] == 1,
        dr=[g["levels"][x]["eye"]["k"] for x in L] == [7, 8, 10, 10]
        and [g["levels"][x]["pred"]["k"] for x in L] == [0, 6, 5, 10]
        and [g["levels"][x]["eye_m"]["k"] for x in L] == [10, 10, 10, 10],
        L80=g["L80_eye"] == 3e-3 and g["L80_pred"] == 3e-2 and g["L80_eye_m"] == 1e-3,
        # 1e-2 は見分けだけ（予測ちょうど 0.5）。見分けの FA はちょうど 0.1（種 5 の p = 0.05）で数える。3e-3 は境い目
        div=[dv[x]["kind"] for x in L] == ["neither", "border_eye", "eye_only", "both"] and dv[L[2]]["counted"] is True,
        div_m=[dm[x]["kind"] for x in L] == ["eye_only", "border_eye", "eye_only", "both"] and dm[L[0]]["counted"] is True,
        mcse=abs(g["levels"][L[0]]["eye"]["mcse"] - math.sqrt(0.21 / 10)) < 1e-12
        and g["levels"][L[3]]["eye"]["mcse"] is None,
        # 予測の FA_vol は 2/15（0.1 を超える）ので、「両方」（3e-2）と「境い目」（3e-3）に予測の印が付く。見分けは付かない
        flags=list(dv[L[3]]["flags"]) == ["pred"] and list(dv[L[1]]["flags"]) == ["pred"] and dv[L[0]]["flags"] == {},
        cuts=_cuts_rule(),
        median=SM.median([3, 1, 10, 2]) == 2.5 and SM.median([5, 1, 3]) == 3,
        report_complete=_report_refuses_missing(),
    )
    lo, hi = SM.clopper_pearson(8, 10)
    checks["cp"] = abs(lo - 0.44390454) < 1e-6 and abs(hi - 0.97478927) < 1e-6
    return dict(ok=all(checks.values()), parts=checks)


def _cuts_rule():
    """D7: 削る順はまだ回していない複製だけに当てる（回した番号 1 は残る）。"""
    est = lambda ks: float(len(ks))  # noqa: E731
    k1, a1 = RPL.apply_cuts(set(range(10)), {0, 1}, [{8, 9}, {1, 7}], 0, 2.0, est, 8.0)
    k2, a2 = RPL.apply_cuts(set(range(10)), {0, 1}, [{8, 9}, {1, 7}], 0, 2.0, est, 6.0)
    return k1 == set(range(8)) and a1 == 1 and k2 == set(range(7)) and a2 == 2


def _report_refuses_missing():
    """kept の複製が欠けたら report が止まる（R3-3）。"""
    import tempfile
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "replicates"))
    with open(os.path.join(d, "plan.json"), "w", encoding="utf-8") as f:
        json.dump(dict(kept=[0], code_hash="x", base="P"), f)
    try:
        RPL.load_reps(d)
    except SystemExit:
        return RPL.load_reps(d, partial=True)[2] == [0]
    return False


def g_pos(jobs):
    sh = small_shape(P=8, Pu=60, O=6, Ou=5, ks=(50,))
    row = dict(base=WR.B_P, face=WR.F_MIX, struct=WR.S_STABLE, shape=SMALL, level=3e-2, seed=9009)
    with ProcessPoolExecutor(jobs) as ex:
        writers, P, info, _ = WR.build(row, 1.0, ex=ex)
    e = RP.run_eye(writers, P, WR.H_EVAL, sh["ks"], row, SEED)
    res, _, _ = RP.run_pred(writers, P, WR.H_EVAL, sh["ks"], SEED, 9009, jobs)
    pc, _ = RP.pred_cell(res, 50, 3e-2, [False] * P)
    return dict(ok=e["50"]["p"] <= 0.05 and pc["median"] > 0 and pc["share"] >= 0.8, eye_p=e["50"]["p"],
                pred_median=pc["median"], pred_share=pc["share"])


def g_center():
    st = BP.center_stats(np.random.default_rng([SEED + 30]), W, 200)
    ok = BP.center_ok(st, W.CONST["beta"])
    return dict(ok=ok["ok"], stats={k: v for k, v in st.items() if k != "share"}, detail=ok)


def main():
    a = sys.argv[1:]
    quick = "--quick" in a
    if quick:
        a.remove("--quick")
    mut = None
    if "--mut" in a:
        i = a.index("--mut")
        mut = a[i + 1]
        del a[i:i + 2]
    out, jobs = a[0], int(a[1])
    set_mut(mut)
    sess = p_sessions(20, 9000)
    bag = fake_bag()
    G = {}
    t0 = time.time()
    G["P-HASH"] = dict(ok=True, pinned=W.hashes())
    if not quick:
        G["P-CENTER"] = g_center()
    G["P-ID"] = g_id(sess)
    G["P-FACE"] = g_face(sess)
    G["P-HAND"] = g_hand()
    G["P-NODUP"] = g_nodup(bag)
    G["P-DIFF"] = g_diff()
    G["P-PLANT0"] = g_plant0(jobs)
    G["P-CRN"] = g_crn(bag)
    G["P-FEW"] = g_few()
    G["P-DRIFT"] = g_drift()
    G["P-VOL"] = g_vol(bag, jobs)
    G["P-ORACLE"] = g_oracle()
    if not quick:
        G["P-CAL"] = g_cal(jobs)
    G["P-MATCH"] = g_match(jobs)
    G["P-SPLIT"] = g_split()
    G["P-BAGSPLIT"] = g_bagsplit(bag)
    G["P-RULE"] = g_rule()
    if not quick:
        G["P-POS"] = g_pos(jobs)
    res = dict(mut=mut, quick=quick, seconds=time.time() - t0, code_hash=RPL.code_hash(),
               git_head=os.environ.get("GSE_GIT_HEAD"), git_dirty=os.environ.get("GSE_GIT_DIRTY"),
               gates=G, ok=all(g["ok"] for g in G.values()), red=sorted(k for k, g in G.items() if not g["ok"]))
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1, default=float)
    print("selftest: %s（赤: %s）%.0f 秒" % ("緑" if res["ok"] else "赤", res["red"], res["seconds"]), flush=True)
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
