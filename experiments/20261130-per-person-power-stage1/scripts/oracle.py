"""記号の単位の神託の得と λ の較正（conditions.md D3）。

- 較正の書き手 20 人: 評価の記録（変換の前の記号が 36,000 以上）と長い記録（360,000 以上）。
- g_w(λ) = w の評価の記録での「w の長い記録の 1 次連鎖 − w を除く 19 人の長い記録の連鎖」の 1 遷移あたりの対数尤度の差。
- g_w^net(λ) = g_w(λ) − g_w(0)。g_cal(λ) = 中央値（少数は λ を持つ書き手だけの中央値）。
変異: x4 連鎖を w を除かずに作る・x12 R の長い記録を評価の池と分けずに袋の全体から引く。
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anchor as AN  # noqa: E402
import base_p as BP  # noqa: E402
import transform as TR  # noqa: E402
import writers as WR  # noqa: E402

SEED = WR.SEED
MUT = set()
N_CAL = 20
EVAL_ROWS, LONG_ROWS = 36000, 360000
N_EVPOOL = 300  # R の評価の池のセッションの数（袋 875 件のうち）
N_BOOT = 1000
LAM_MAX, ITERS, TOL = 2.0, 20, 0.10
GRID = [0.25 * i for i in range(1, 9)]  # 二分法の前に測る格子（0.25 刻み・端点 2 を含む・D3）


# ---------------------------------------------------------------- 連鎖
def chain_counts(seqs, nsym=26):
    N = np.zeros(nsym * nsym, dtype=np.int64)
    for s in seqs:
        s = np.asarray(s, dtype=np.int64)
        if len(s) >= 2:
            N += np.bincount(s[:-1] * nsym + s[1:], minlength=nsym * nsym)
    return N.reshape(nsym, nsym)


def table(N):
    T = N + 0.5
    return T / T.sum(1, keepdims=True)


def gains(L, E):
    """L, E: 書き手ごとの長い記録と評価の記録の遷移の数。返り値: g_w のリスト。"""
    tot = sum(L)
    out = []
    for w in range(len(L)):
        own = table(L[w])
        pool = table(tot if "x4" in MUT else tot - L[w])
        e = E[w].astype(float)
        out.append(float((e * (np.log(own) - np.log(pool))).sum() / e.sum()))
    return out


# ---------------------------------------------------------------- 較正の書き手
def cal_writers(b, bag=None, bag_rows=None, n=N_CAL):
    """返り値: 書き手ごとの dict(ev=[押下の列], long=[押下の列], delta)。鍵 [SEED + 20, 土台]。"""
    rng = np.random.default_rng([SEED + 20, b])
    out = []
    split = None
    for _ in range(n):
        if b == WR.B_P:
            ev, long_, rows = [], [], 0
            while rows < EVAL_ROWS:
                pr = BP.session(rng, BP.draw_L(rng))
                ev.append(pr)
                rows += len(WR.W.SZ.symbolize(0, pr, WR.W.CONST))
            rows = 0
            while rows < LONG_ROWS:
                pr = BP.session(rng, BP.draw_L(rng))
                long_.append(pr)
                rows += len(WR.W.SZ.symbolize(0, pr, WR.W.CONST))
            out.append(dict(ev=ev, long=long_))
        else:
            if split is None:
                # 袋を一度だけ並べ、先頭 N_EVPOOL を評価の池、残りを長い記録の池に分ける（D3・R1-2）。
                # 誰の評価の記録も、誰の長い記録にも入らない。x12 は長い記録を袋の全体から引く。
                perm0 = rng.permutation(len(bag)).tolist()
                split = (perm0[:N_EVPOOL], list(range(len(bag))) if "x12" in MUT else perm0[N_EVPOOL:])
            ev_pool, long_pool = split
            perm = rng.permutation(len(ev_pool)).tolist()
            ev_ids, rows, k = [], 0, 0
            while rows < EVAL_ROWS:
                j = ev_pool[perm[k]]
                ev_ids.append(j)
                rows += bag_rows[j]
                k += 1
            long_ids, rows = [], 0
            while rows < LONG_ROWS:
                j = long_pool[int(rng.integers(len(long_pool)))]
                long_ids.append(j)
                rows += bag_rows[j]
            out.append(dict(ev=[bag[j] for j in ev_ids], long=[bag[j] for j in long_ids], ev_ids=ev_ids,
                            long_ids=long_ids))
    for w in out:
        w["delta"] = rng.standard_normal(3)
    return out


def _cal_job(a):
    """1 人の較正の書き手: 長い記録 → 評価の記録の順に向きを並べ、変換して数える。"""
    b, w, rec, lam, face, struct, muts = a
    TR.MUT.clear()
    TR.MUT.update(muts)
    sess = rec["long"] + rec["ev"]
    rng4 = np.random.default_rng([SEED + 22, b, w])
    dirs = WR.directions(rec["delta"], struct, len(sess), rng4)
    lw = WR.lam_of(struct, lam, w)
    seqs = []
    nl = len(rec["long"])
    # 直しの乱数のセッションの番号は、評価の記録 → 長い記録の順（D6 の表: [SEED + 21, 土台, 書き手, セッションの番号]）
    order_no = list(range(len(rec["ev"]), len(rec["ev"]) + nl)) + list(range(len(rec["ev"])))
    for j, (pr, d) in enumerate(zip(sess, dirs)):
        rng = np.random.default_rng([SEED + 21, b, w, order_no[j]])
        tp = TR.apply(pr, lw, d, face, rng)
        seqs.append(WR.symbols_of(tp))
    return chain_counts(seqs[:nl]), chain_counts(seqs[nl:])


def _stats_job(a):
    """1 人の較正の書き手: _cal_job と同じ向きと乱数で変換し、λ の目安と同じ 3 つの量と、変換の前の間隔のうち
    速さの上限（1999）と休止の下限（2000）に止められる割合を返す（並べる量・D3）。"""
    b, w, rec, lam, face, struct, muts = a
    TR.MUT.clear()
    TR.MUT.update(muts)
    sess = rec["long"] + rec["ev"]
    rng4 = np.random.default_rng([SEED + 22, b, w])
    dirs = WR.directions(rec["delta"], struct, len(sess), rng4)
    lw = WR.lam_of(struct, lam, w)
    nl = len(rec["long"])
    order_no = list(range(len(rec["ev"]), len(rec["ev"]) + nl)) + list(range(len(rec["ev"])))
    out, cap, n_s, flo, n_l = [], 0, 0, 0, 0
    for j, (pr, d) in enumerate(zip(sess, dirs)):
        rng = np.random.default_rng([SEED + 21, b, w, order_no[j]])
        out.append(TR.apply(pr, lw, d, face, rng))
        a_ = float(np.exp(lw * d[0])) if face in (WR.F_SPEED, WR.F_MIX) else 1.0
        b_ = float(np.exp(lw * d[2])) if face in (WR.F_PAUSE, WR.F_MIX) else 1.0
        for x in AN.gaps(pr):
            if x < TR.PAUSE_MS:
                n_s += 1
                cap += int(a_ != 1.0 and round(x * a_) >= TR.PAUSE_MS)
            else:
                n_l += 1
                flo += int(b_ != 1.0 and round(x * b_) < TR.PAUSE_MS)
    return AN.writer_stats(out), (cap / n_s if n_s else None), (flo / n_l if n_l else None)


class Calib:
    """1 つの土台の較正。g(0) を一度だけ数えて差を取る。"""

    def __init__(self, b, recs, jobs, ex=None):
        self.b, self.recs, self.jobs, self.ex = b, recs, jobs, ex
        self.cache = {}
        self.g0 = {}

    def _counts(self, lam, face, struct):
        key = (round(lam, 15), face, struct)
        if key not in self.cache:
            args = [(self.b, w, r, lam, face, struct, sorted(TR.MUT)) for w, r in enumerate(self.recs)]
            if self.ex is not None:
                res = list(self.ex.map(_cal_job, args, chunksize=1))
            else:
                with ProcessPoolExecutor(self.jobs) as e:
                    res = list(e.map(_cal_job, args, chunksize=1))
            self.cache[key] = gains([r[0] for r in res], [r[1] for r in res])
        return self.cache[key]

    def stats(self, lam, face, struct=WR.S_STABLE):
        args = [(self.b, w, r, lam, face, struct, sorted(TR.MUT)) for w, r in enumerate(self.recs)]
        if self.ex is not None:
            return list(self.ex.map(_stats_job, args, chunksize=1))
        with ProcessPoolExecutor(self.jobs) as e:
            return list(e.map(_stats_job, args, chunksize=1))

    def g_net(self, lam, face, struct=WR.S_STABLE):
        g = self._counts(lam, face, struct)
        g0 = self._counts(0.0, face, struct)
        net = [a - c for a, c in zip(g, g0)]
        if struct == WR.S_FEW:
            net = [x for w, x in enumerate(net) if w % 4 == 0]
        return float(np.median(net)), net

    def calibrate(self, target, face):
        """D3 の二分法。返り値: dict(lam, g, ok, reach, g_hi, target)。"""
        grid = {lam: self.g_net(lam, face)[0] for lam in GRID}
        g_hi = grid[LAM_MAX]
        over = [lam for lam in GRID if grid[lam] >= target]
        if not over:
            best = max(GRID, key=lambda x: grid[x])
            if grid[best] < (1 - TOL) * target:  # 事前に決めた探索（格子と端点）で未到達
                return dict(lam=None, g=None, ok=True, reach=False, g_hi=g_hi, grid=grid, target=target)
            return dict(lam=best, g=grid[best], ok=True, reach=True, g_hi=g_hi, grid=grid, target=target,
                        **self.describe(best, face, target))
        hi = over[0]  # g* 以上になる最初の格子点と、その 1 つ前（無ければ 0）の間で二分法
        lo = GRID[GRID.index(hi) - 1] if GRID.index(hi) > 0 else 0.0
        for _ in range(ITERS):
            mid = 0.5 * (lo + hi)
            if self.g_net(mid, face)[0] < target:
                lo = mid
            else:
                hi = mid
        lam = 0.5 * (lo + hi)
        g, _ = self.g_net(lam, face)
        return dict(lam=lam, g=g, ok=bool(abs(g / target - 1) <= TOL), reach=True, g_hi=g_hi, grid=grid,
                    target=target, **self.describe(lam, face, target))

    def describe(self, lam, face, target):
        """並べる量（判定に使わない）: 較正の書き手のブートストラップの g_cal の 95% 区間（[SEED + 23, 土台, 面, 段の番号]）と、
        面の成分（混ぜは速さ）の δ の符号ごとの g_net の中央値（R1-5・R3-9）。"""
        _, net = self.g_net(lam, face)
        net = np.array(net)
        rng = np.random.default_rng([SEED + 23, self.b, face, WR.level_no(target)])
        boot = np.median(net[rng.integers(0, len(net), size=(N_BOOT, len(net)))], axis=1)
        c = {WR.F_SPEED: 0, WR.F_CORR: 1, WR.F_PAUSE: 2}.get(face, 0)
        sg = np.array([r["delta"][c] for r in self.recs])
        pos, neg = net[sg > 0], net[sg <= 0]
        st, st0 = self.stats(lam, face), self.stats(0.0, face)
        eff = []
        for i in range(3):
            xs = [s[0][i] for s in st if s[0][i] is not None]
            x0 = [s[0][i] for s in st0 if s[0][i] is not None]
            sd = float(np.std(xs, ddof=1)) if len(xs) >= 2 else None
            sd0 = float(np.std(x0, ddof=1)) if len(x0) >= 2 else None
            ef = float(np.sqrt(max(sd * sd - sd0 * sd0, 0.0))) if sd is not None and sd0 is not None else None
            eff.append(dict(sd=sd, sd0=sd0, eff=ef))
        caps = [s[1] for s in st if s[1] is not None]
        flos = [s[2] for s in st if s[2] is not None]
        return dict(g_boot_ci95=[float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))],
                    sign_component=c, g_pos_median=float(np.median(pos)) if len(pos) else None, n_pos=int(len(pos)),
                    g_neg_median=float(np.median(neg)) if len(neg) else None, n_neg=int(len(neg)),
                    realized=dict(speed=eff[0], corr=eff[1], pause=eff[2]),
                    cap_share_mean=float(np.mean(caps)) if caps else None,
                    floor_share_mean=float(np.mean(flos)) if flos else None)


def plan_cal():
    """較正する組（D3）: (土台, 面, 段)。"""
    rows = [(WR.B_P, WR.F_MIX, g) for g in WR.LEVELS[1:]]
    rows += [(WR.B_R, WR.F_MIX, g) for g in WR.LEVELS[1:]]
    for f in (WR.F_SPEED, WR.F_CORR, WR.F_PAUSE):
        rows += [(WR.B_R, f, g) for g in (3e-3, 1e-2, 3e-2)]
    return rows


def run_cal(b, out_path, jobs, bag=None, bag_rows=None, code_hash=None):
    """土台 b の較正をすべて回し、JSON に書く（再開: 既にある結果の code_hash を照らす）。"""
    if os.path.exists(out_path):
        d = json.load(open(out_path, encoding="utf-8"))
        if d.get("code_hash") != code_hash or d.get("seed") != SEED:
            sys.exit("較正の code_hash か seed が今回と違う（消してからやり直す）: %s" % out_path)
        return d
    recs = cal_writers(b, bag=bag, bag_rows=bag_rows)
    res = dict(seed=SEED, base=b, code_hash=code_hash, n_writers=len(recs),
               n_sessions=dict(ev=[len(r["ev"]) for r in recs], long=[len(r["long"]) for r in recs]), cal={}, struct={})
    with ProcessPoolExecutor(jobs) as ex:
        C = Calib(b, recs, jobs, ex=ex)
        for bb, f, g in plan_cal():
            if bb != b:
                continue
            res["cal"]["%d_%r" % (f, g)] = C.calibrate(g, f)
        if b == WR.B_R:
            for g in (1e-2, 3e-2):
                c = res["cal"]["%d_%r" % (WR.F_MIX, g)]
                if c["lam"] is None:
                    continue
                for s in (WR.S_FEW, WR.S_WOBBLE, WR.S_DRIFT05, WR.S_DRIFT09):
                    res["struct"]["%d_%r" % (s, g)] = dict(lam=c["lam"], g=C.g_net(c["lam"], WR.F_MIX, s)[0])
    tmp = out_path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1)
    os.replace(tmp, out_path)
    return res


def lam_for(cal, face, g):
    """複製の λ: 段 0 は 0。届かない段は None。少数・揺れ・漂いは混ぜの λ（D2）。"""
    if g == 0:
        return 0.0
    c = cal["cal"].get("%d_%r" % (face, g))
    if c is None:
        raise KeyError("較正が無い: 面 %d 段 %r" % (face, g))
    if not c["ok"]:
        sys.exit("較正が目標の ±10% に入らない（止めて逸脱として書く）: 面 %d 段 %r" % (face, g))
    return c["lam"]
