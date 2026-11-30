"""1 複製の合成の書き手を作る（conditions.md D1・D2・D4・D6）。

返り値の単位は ml の形 `dict(seqs=[記号の列], pflag=[すべて True])`。書き手はパネル 0..P−1 → 共有だけの書き手の順。

変異: x1 R の袋を書き手の中で復元抽出・x2 δ_w を全員で 1 つ・x3 漂いの ρ を 0・x5 量の帰無の m_w を 1・x10 土台を段の番号で引き直す・
x11 R の評価の単位を、ほかの単位を引く池から外さない。
"""
import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_p as BP  # noqa: E402
import pinned7 as W  # noqa: E402
import transform as TR  # noqa: E402

SEED = int(open(os.path.join(W.EXP, "SEED")).read().strip())
MUT = set()
NSYM = 26
B_R, B_P = 0, 1
F_NONE, F_SPEED, F_CORR, F_PAUSE, F_MIX = 0, 1, 2, 3, 4
S_STABLE, S_FEW, S_WOBBLE, S_DRIFT05, S_DRIFT09, S_VOLUME = 0, 1, 2, 3, 4, 5
RHO = {S_DRIFT05: 0.5, S_DRIFT09: 0.9}
LEVELS = [0.0, 1e-3, 3e-3, 1e-2, 3e-2]
SHAPES = {0: dict(P=17, Pu=115, O=26, Ou=5, ks=[5, 15, 50, 110]),
          1: dict(P=17, Pu=115, O=26, Ou=115, ks=[50])}
H_EVAL = 5


def level_no(g):
    return LEVELS.index(g)


def n_units(shape):
    return [shape["Pu"]] * shape["P"] + [shape["Ou"]] * shape["O"]


# ---------------------------------------------------------------- 土台のセッションと向き
def base_draw(b, h, seed, shape, bag=None, volume=False, li=0):
    """土台のセッションの列（書き手 × 単位）・δ_w・（R）袋の番号・量の帰無の m_w。
    鍵: 土台 [SEED + 1, 土台, 形, 種]（量の帰無は種 + 100）・m_w [SEED + 5, 土台, 形, 種]。x10 は段の番号を鍵に足す。"""
    s_key = seed + 100 if volume else seed
    key = [SEED + 1, b, h, s_key] + ([li] if "x10" in MUT else [])
    rng = np.random.default_rng(key)
    nu = n_units(shape)
    N = len(nu)
    mw = None
    if volume:
        r5 = np.random.default_rng([SEED + 5, b, h, seed])
        mw = [1.0 if "x5" in MUT else float(math.exp(r5.uniform(math.log(0.5), math.log(2.0)))) for _ in range(N)]
    sess, idx = [], []
    if b == B_R:
        # 評価の単位（パネルの書き手の後ろの H）は袋から重複なしで先に引き、その複製のほかのどの単位にも使わない（D1）。
        # x11 は評価の単位を池から外さない（評価の土台が他人の単位に入りうる）。
        P_ = shape["P"]
        ev_all = rng.choice(len(bag), P_ * H_EVAL, replace=False).tolist()
        ev_set = set(ev_all)
        rest = list(range(len(bag))) if "x11" in MUT else [j for j in range(len(bag)) if j not in ev_set]
    for i in range(N):
        if b == B_P:
            units = []
            for _ in range(nu[i]):
                L = BP.draw_L(rng)
                if volume:
                    L = int(round(L * mw[i]))
                units.append(BP.session(rng, L))
            sess.append(units)
            idx.append(None)
        else:
            n_tr = nu[i] - H_EVAL if i < P_ else nu[i]
            ids = [rest[j] for j in rng.choice(len(rest), n_tr, replace=("x1" in MUT)).tolist()]
            if i < P_:
                ids += ev_all[i * H_EVAL:(i + 1) * H_EVAL]
            units = []
            for j in ids:
                pr = bag[j]
                if volume:
                    cut = (mw[i] / 2.0) * (pr[-1][0] if pr else 0)
                    pr = [p for p in pr if p[0] <= cut]
                units.append(pr)
            sess.append(units)
            idx.append(ids)
    deltas = [rng.standard_normal(3) for _ in range(N)]
    if "x2" in MUT:
        deltas = [deltas[0].copy() for _ in range(N)]
    return dict(sess=sess, delta=deltas, idx=idx, mw=mw)


def directions(delta, struct, n, rng4):
    """書き手 1 人のセッションごとの向き（D2 の時間の構造）。少数は呼ぶ側が λ_w で扱う。"""
    if struct in (S_STABLE, S_FEW, S_VOLUME):
        return [delta] * n
    if struct == S_WOBBLE:
        return [math.sqrt(0.5) * delta + math.sqrt(0.5) * rng4.standard_normal(3) for _ in range(n)]
    rho = 0.0 if "x3" in MUT else RHO[struct]
    out = [delta]
    for _ in range(1, n):
        out.append(rho * out[-1] + math.sqrt(1.0 - rho * rho) * rng4.standard_normal(3))
    return out


def lam_of(struct, lam, i):
    if struct == S_FEW:
        return lam if i % 4 == 0 else 0.0
    return lam


# ---------------------------------------------------------------- 変換と記号化（ワーカー）
def symbols_of(pr):
    rows = W.SZ.symbolize(0, pr, W.CONST)
    return np.array([r[3] for r in rows], dtype=np.int64)


def _writer_job(a):
    """1 人の書き手: 変換 → 記号化。a = (土台, 形, 種, 書き手, セッションの列, 向きの列, λ_w, 面, MUT)。"""
    b, h, seed, i, sess, dirs, lam, face, muts = a
    TR.MUT.clear()
    TR.MUT.update(muts)
    units = []
    for j, (pr, d) in enumerate(zip(sess, dirs)):
        rng3 = np.random.default_rng([SEED + 3, b, h, seed, i, j])
        tp = TR.apply(pr, lam, d, face, rng3) if face != F_NONE else list(pr)
        s = symbols_of(tp)
        units.append(dict(seqs=[s], pflag=[np.ones(len(s), dtype=bool)]))
    return units


def build(row, lam, bag=None, jobs=1, ex=None):
    """row: dict(base, face, struct, shape, level, seed)。返り値: writers・P・書き手ごとの λ_w・記述。"""
    b, f, s, h, seed = row["base"], row["face"], row["struct"], row["shape"], row["seed"]
    shape = SHAPES[h]
    D = base_draw(b, h, seed, shape, bag=bag, volume=(s == S_VOLUME), li=level_no(row["level"]))
    N = len(D["sess"])
    lams, jobs_ = [], []
    for i in range(N):
        rng4 = np.random.default_rng([SEED + 4, b, h, seed, i])
        dirs = directions(D["delta"][i], s, len(D["sess"][i]), rng4)
        lw = lam_of(s, lam, i)
        lams.append(lw)
        jobs_.append((b, h, seed, i, D["sess"][i], dirs, lw, f, sorted(TR.MUT)))
    if ex is not None:
        writers = list(ex.map(_writer_job, jobs_, chunksize=1))
    elif jobs > 1:
        with ProcessPoolExecutor(jobs) as e:
            writers = list(e.map(_writer_job, jobs_, chunksize=1))
    else:
        writers = [_writer_job(a) for a in jobs_]
    info = dict(lams=lams, mw=D["mw"], overlap=overlap(D["idx"], shape) if b == B_R else None,
                delta=[d.tolist() for d in D["delta"]])
    return writers, shape["P"], info, D


def len_delta_corr(writers, deltas):
    """記述: 書き手ごとの記号の総数と δ_w の各成分（速さ・直し・休止）の相関（R1-7・並べるだけ）。"""
    tot = np.array([sum(len(u["seqs"][0]) for u in ws) for ws in writers], dtype=float)
    D = np.array(deltas, dtype=float)
    out = []
    for c in range(3):
        x = D[:, c]
        out.append(None if tot.std() == 0 or x.std() == 0 else float(np.corrcoef(tot, x)[0, 1]))
    return out


def overlap(idx, shape):
    """R の重なりの記述: 同じ袋のセッションを使った書き手の組の割合と、1 つのセッションの使われた回数の最大。"""
    sets = [set(x) for x in idx]
    N = len(sets)
    pairs = sum(1 for a in range(N) for c in range(a + 1, N) if sets[a] & sets[c])
    cnt = {}
    for x in idx:
        for j in x:
            cnt[j] = cnt.get(j, 0) + 1
    return dict(pair_share=pairs / (N * (N - 1) / 2), max_uses=max(cnt.values()) if cnt else 0,
                distinct_sessions=len(cnt))
