"""Attainable gain at k sessions (post hoc, outside the preregistration). Plan: plan.md in this directory.

For each calibration writer w (oracle.cal_writers), the first k sessions of w's long record give a first-order
transition count N_k. The per-writer table is shrunk toward the pool (the other 19 writers' long records, the same
pool as the oracle) with pseudo-count a, in the form of the ar1 structure of the prediction procedure:
row r  ~  N_k[r] + 0.5 + a * Sbar[r],  Sbar = N_pool / sum(N_pool).  a = inf is the pool table itself.
Gain = per-transition log-likelihood of the shrunk table minus the pool table on w's evaluation record.

Usage:
  python -I attain.py selftest                       hand example (base-free)
  python -I attain.py run <P|R> <out.json> [--jobs N] [--bag bag.pkl] [--writers-out path]
The frozen experiment code is imported, never modified.
"""
import hashlib
import json
import math
import os
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.realpath(os.path.join(HERE, "..", "..", ".."))
EXP = os.path.join(REPO, "experiments", "20261130-per-person-power-stage1")
sys.path.insert(0, os.path.join(EXP, "scripts"))
import oracle as OR  # noqa: E402
import transform as TR  # noqa: E402
import writers as WR  # noqa: E402

SEED = WR.SEED
KS = [5, 15, 50, 110]
INF = math.inf
AGRID = [0, 100, 1000, 10000, 30000, 100000, 300000, 1000000, INF]  # = tau grid of the prediction procedure
LEVELS = WR.LEVELS  # [0, 1e-3, 3e-3, 1e-2, 3e-2]
NSYM = 26


# ---------------------------------------------------------------- tables and gains
def shrunk(Nk, sbar, a):
    T = Nk + 0.5 + a * sbar
    return T / T.sum(1, keepdims=True)


def gain(e, own, pool):
    e = e.astype(float)
    return float((e * (np.log(own) - np.log(pool))).sum() / e.sum())


def gain_a(Nk, sbar, pool_tab, e, a):
    if a == INF:
        return 0.0
    return gain(e, shrunk(Nk, sbar, a), pool_tab)


def pick(vals):
    """Index of the largest value; ties go to the larger a (later in AGRID)."""
    best = max(vals)
    return max(i for i, v in enumerate(vals) if v == best)


# ---------------------------------------------------------------- per-writer transform (same as oracle._cal_job)
def _job(arg):
    b, w, rec, lam = arg
    TR.MUT.clear()
    sess = rec["long"] + rec["ev"]
    rng4 = np.random.default_rng([SEED + 22, b, w])
    dirs = WR.directions(rec["delta"], WR.S_STABLE, len(sess), rng4)
    lw = WR.lam_of(WR.S_STABLE, lam, w)
    nl = len(rec["long"])
    order_no = list(range(len(rec["ev"]), len(rec["ev"]) + nl)) + list(range(len(rec["ev"])))
    acc = np.zeros((NSYM, NSYM), dtype=np.int64)
    ev = np.zeros((NSYM, NSYM), dtype=np.int64)
    cum = {}
    for j, (pr, d) in enumerate(zip(sess, dirs)):
        rng = np.random.default_rng([SEED + 21, b, w, order_no[j]])
        tp = TR.apply(pr, lw, d, WR.F_MIX, rng)
        c = OR.chain_counts([WR.symbols_of(tp)])
        if j < nl:
            acc += c
            if j + 1 in KS:
                cum[j + 1] = acc.copy()
        else:
            ev += c
    return cum, acc, ev


# ---------------------------------------------------------------- one level
def level_gains(res):
    """res: list over writers of (cum, long, ev). Returns g[w][k][ai] and the full-record oracle gains."""
    L = [r[1] for r in res]
    tot = sum(L)
    g, full = [], []
    for w, (cum, long_, ev) in enumerate(res):
        Np = tot - long_
        pool_tab = OR.table(Np)
        sbar = Np / Np.sum()
        g.append({k: [gain_a(cum[k], sbar, pool_tab, ev, a) for a in AGRID] for k in KS})
        full.append(gain(ev, OR.table(long_), pool_tab))
    return g, full


def select(g):
    """(i) other-19 median, (ii) own best. Returns per-writer (gain, a index) for each k and rule."""
    n = len(g)
    out = {}
    for k in KS:
        sel_i, sel_ii = [], []
        for w in range(n):
            med = [float(np.median([g[v][k][ai] for v in range(n) if v != w])) for ai in range(len(AGRID))]
            ai = pick(med)
            sel_i.append((g[w][k][ai], ai))
            aj = pick(g[w][k])
            sel_ii.append((g[w][k][aj], aj))
        out[k] = dict(i=sel_i, ii=sel_ii)
    return out


def describe(vals):
    v = np.array(vals, dtype=float)
    return dict(median=float(np.median(v)), q25=float(np.quantile(v, 0.25)), q75=float(np.quantile(v, 0.75)),
                share_pos=float(np.mean(v > 0)), n=int(len(v)))


def a_label(ai):
    return "inf" if AGRID[ai] == INF else str(AGRID[ai])


# ---------------------------------------------------------------- self tests
def selftest_hand():
    """2-symbol example computed by hand (rows of N_k + 0.5 + a * Sbar)."""
    Nk = np.array([[3, 1], [0, 2]])
    Np = np.array([[6, 2], [2, 6]])
    e = np.array([[2, 1], [1, 1]])
    sbar = Np / 16.0
    # a = 8: row 0 = (3.5 + 3, 1.5 + 1) = (6.5, 2.5) / 9 ; row 1 = (0.5 + 1, 2.5 + 3) = (1.5, 5.5) / 7
    own = np.array([[6.5 / 9, 2.5 / 9], [1.5 / 7, 5.5 / 7]])
    assert np.allclose(shrunk(Nk, sbar, 8), own, rtol=0, atol=1e-15)
    pool = np.array([[6.5 / 9, 2.5 / 9], [2.5 / 9, 6.5 / 9]])  # table(Np) = (N + 0.5) row-normalized
    assert np.allclose(OR.table(Np), pool, rtol=0, atol=1e-15)
    hand = (2 * 0 + 1 * 0 + 1 * math.log((1.5 / 7) / (2.5 / 9)) + 1 * math.log((5.5 / 7) / (6.5 / 9))) / 5
    got = gain_a(Nk, sbar, OR.table(Np), e, 8)
    assert abs(got - hand) < 1e-14, (got, hand)
    assert gain_a(Nk, sbar, OR.table(Np), e, INF) == 0.0
    assert pick([0.0, 1.0, 1.0, 0.5]) == 2
    return dict(hand_gain=hand, ok=True)


def main():
    if sys.argv[1] == "selftest":
        print(json.dumps(selftest_hand()))
        return
    _, _, base, out_path = sys.argv[:4]
    opts = sys.argv[4:]

    def opt(name, default=None):
        return opts[opts.index(name) + 1] if name in opts else default

    jobs = int(opt("--jobs", "16"))
    b = WR.B_P if base == "P" else WR.B_R
    cal = json.load(open(os.path.join(EXP, "results", base.lower(), "calibration.json"), encoding="utf-8"))
    bag = bag_rows = bag_sha = None
    if b == WR.B_R:
        with open(opt("--bag"), "rb") as f:
            d = pickle.load(f)
        bag, bag_rows, bag_sha = d["presses"], d["rows"], d["sha256"]
    t0 = time.time()
    recs = OR.cal_writers(b, bag=bag, bag_rows=bag_rows)
    n_long = [len(r["long"]) for r in recs]
    if min(n_long) < max(KS):
        sys.exit("a long record has fewer sessions than the largest k: %r" % n_long)
    lams = {lv: (0.0 if lv == 0 else cal["cal"]["%d_%r" % (WR.F_MIX, lv)]["lam"]) for lv in LEVELS}
    G, FULL = {}, {}
    with ProcessPoolExecutor(jobs) as ex:
        for lv in LEVELS:
            res = list(ex.map(_job, [(b, w, r, lams[lv]) for w, r in enumerate(recs)], chunksize=1))
            G[lv], FULL[lv] = level_gains(res)
            print("level %r done (%.0f s)" % (lv, time.time() - t0), flush=True)
    # self test 1: a = inf gives exactly 0
    assert all(G[lv][w][k][-1] == 0.0 for lv in LEVELS for w in range(len(recs)) for k in KS)
    # self test 2: oracle reproduction (full record, a = 0): median of g(lam) - g(0) equals calibration g
    repro = {}
    for lv in LEVELS[1:]:
        net = [a - c for a, c in zip(FULL[lv], FULL[0.0])]
        m = float(np.median(net))
        ref = cal["cal"]["%d_%r" % (WR.F_MIX, lv)]["g"]
        repro[repr(lv)] = dict(ours=m, calibration=ref, rel=abs(m / ref - 1))
        assert abs(m / ref - 1) <= 1e-9, repro
    S = {lv: select(G[lv]) for lv in LEVELS}
    cells, writers_out = {}, {}
    for lv in LEVELS:
        for k in KS:
            ci, cii = S[lv][k]["i"], S[lv][k]["ii"]
            c0i, c0ii = S[0.0][k]["i"], S[0.0][k]["ii"]
            gi, gii = [x[0] for x in ci], [x[0] for x in cii]
            a_i = [a_label(x[1]) for x in ci]
            cells["%r_%d" % (lv, k)] = dict(
                level=lv, k=k, i=describe(gi), ii=describe(gii),
                net_i_median=float(np.median([x[0] - y[0] for x, y in zip(ci, c0i)])),
                net_ii_median=float(np.median([x[0] - y[0] for x, y in zip(cii, c0ii)])),
                a_i_counts={lab: a_i.count(lab) for lab in sorted(set(a_i), key=lambda s: float(s))},
                a_ii_counts={lab: [a_label(x[1]) for x in cii].count(lab)
                             for lab in sorted(set(a_label(x[1]) for x in cii), key=lambda s: float(s))},
                attainable=bool(np.median(gi) > 0 and np.mean(np.array(gi) > 0) > 0.5))
            writers_out["%r_%d" % (lv, k)] = dict(i=gi, ii=gii, a_i=a_i,
                                                   grid={str(w): G[lv][w][k] for w in range(len(recs))})
    # direction check (reported, not a gate): (ii) median non-decreasing in k for levels >= 1e-2
    direction = {repr(lv): [cells["%r_%d" % (lv, k)]["ii"]["median"] for k in KS] for lv in LEVELS}
    full_desc = {repr(lv): describe(FULL[lv]) for lv in LEVELS}
    code = {os.path.basename(p): hashlib.sha256(open(p, "rb").read()).hexdigest()
            for p in (os.path.abspath(__file__), OR.__file__, WR.__file__, TR.__file__)}
    out = dict(base=base, seed=SEED, ks=KS, agrid=[a_label(i) for i in range(len(AGRID))], lams={repr(k): v for k, v in lams.items()},
               n_writers=len(recs), n_long_sessions=n_long, n_eval_sessions=[len(r["ev"]) for r in recs],
               bag_sha256=bag_sha, code_sha256=code, calibration_code_hash=cal.get("code_hash"),
               selftest=dict(hand=selftest_hand(), inf_zero=True, oracle_repro=repro), direction_ii_median=direction,
               full_record_a0=full_desc, cells=cells, seconds=time.time() - t0)
    wpath = opt("--writers-out")
    if b == WR.B_P and wpath is None:
        out["writers"] = writers_out
    elif wpath is not None:
        with open(wpath, "w", encoding="utf-8", newline="\n") as f:
            json.dump(writers_out, f)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
    print("wrote", out_path)


if __name__ == "__main__":
    main()
