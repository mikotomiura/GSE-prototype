"""2 つの物差しの薄い呼び出し口（conditions.md D5）。

- run_pred: sens の run_rep の中身（fit_full・fit_excl・writer_job）を同じ引数と同じ乱数で呼ぶ。単位の列を外から受け取る。
  真の g は呼ばず、書き手の g には 0.0 を入れる（analysis.cell の g・recovery の欄は読まない）。
- run_eye: 重みを見る目 v2 の eye.eval_cell の E1。
- pred_cell: sens の analysis.cell の主の量（2 段〔他人〕の本人 − 同じ構造の w を除く共有）。
変異: x6 w を除く共有で w を除かない。
"""
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinned7 as W  # noqa: E402

AN, DT, EY, H, ml = W.AN, W.DT, W.EY, W.H, W.ml
DS = "coauthor"
MUT = set()
_CTX = {}


def _init(writers, mut, own_mut):
    ml.set_mut(mut)
    MUT.clear()
    MUT.update(own_mut)
    ml._W[DS] = writers
    _CTX["writers"] = writers


def fit_full(job):
    """全員の共有（構造ごと・開始点 10）。乱数 [seed + 11, 複製の番号, 構造の番号]（sens の fit_full と同じ）。"""
    writers = _CTX["writers"]
    kind, K = ml.STRUCTS[job["si"]]
    seqs = ml.seqs_of(ml.pool_units(writers, job["H"]))
    rng = np.random.default_rng([job["seed"] + 11, job["no"], job["si"]])
    D = H.Batched(seqs, chunk=H.CHUNK)
    return H.fit(ml.pool_starts(kind, K, rng, seqs), D, H.base_prior(kind, K))


def fit_excl(job):
    if "x6" in MUT:
        job = dict(job, w=-1)
    return ml.fit_pool_excl(job)


def writer_job(job):
    t0 = time.time()
    units = _CTX["writers"][job["w"]]
    rng = np.random.default_rng([job["seed"] + 10, job["no"], job["w"]])
    em = ml.em_writer(units, job["H"], job["ks"], job["pools"], rng, structs=ml.STRUCTS, do_folds=False)
    out = dict(g=0.0, n_eval=em["n_eval"], pool={s: v[0] for s, v in em["pool"].items()}, k={})
    for k, rk in em["k"].items():
        out["k"][k] = dict(r1=rk["r1"][0], n_train=rk["n_train"],
                           self={s: {t: v[0] for t, v in d.items()} for s, d in rk["self"].items()})
    # 非収束の記述（D8・P-MATCH の照らしの外の欄）: k ごとに、構造と τ を通した書き手の当てはめの非収束の開始点の数
    out["nonconv"] = {str(k): int(sum(int(d.get("nonconv") or 0) for dd in rk.get("diag", {}).values() for d in dd.values()))
                      for k, rk in em["k"].items()}
    out["sec"] = time.time() - t0
    return out


def run_pred(writers, P, H_, ks, seed, no, jobs, mut=(), own_mut=None):
    """返り値: (パネルの書き手ごとの値, 全員の共有の診断, 時間)。sens の run_rep と同じ並べと乱数。"""
    if H_ != ml.DATASETS[DS]["H"]:
        raise ValueError("H が ml.DATASETS と違う（fit_pool_excl は ml.DATASETS の H を使う）")
    own_mut = sorted(MUT) if own_mut is None else sorted(own_mut)
    t0 = time.time()
    with ProcessPoolExecutor(jobs, initializer=_init, initargs=(writers, sorted(mut), own_mut)) as ex:
        full = list(ex.map(fit_full, [dict(si=si, seed=seed, no=no, H=H_) for si in range(len(ml.STRUCTS))]))
        pj = [dict(ds=DS, w=w, start=full[si][0]) for w in range(P) for si in range(len(ml.STRUCTS))]
        pres = list(ex.map(fit_excl, pj, chunksize=1))
        pools, it = {}, iter(pres)
        for w in range(P):
            pools[w] = {}
            for s in ml.STRUCTS:
                m, sb, _ = next(it)
                pools[w][ml.sname(s)] = (m, sb)
        t1 = time.time()
        wj = [dict(w=w, H=H_, ks=ks, pools=pools[w], seed=seed, no=no) for w in range(P)]
        res = list(ex.map(writer_job, wj, chunksize=1))
    diag = {ml.sname(s): dict(winner=d["winner"], nonconv=d["nonconv"]) for s, (_, d) in zip(ml.STRUCTS, full)}
    return res, diag, dict(pools=t1 - t0, writers=time.time() - t1, total=time.time() - t0)


def pred_cell(res, k, g_target, planted):
    """sens の analysis.cell の主の量。返り値: dict(median, share, n) と、少数の筋の分けた量。"""
    R = dict(rep=dict(g=g_target), writers=res, planted=planted)
    c = AN.cell(R, str(k))
    out = dict(median=c["main"]["median"], share=c["main"]["better_share"], n=c["main"]["n"],
               q25=c["main"]["q25"], q75=c["main"]["q75"], chosen_struct=c["chosen_struct"],
               chosen_tau_region=c["chosen_tau_region"], n_train_median=c["n_train"]["median"])
    if "planted" in c:
        out["planted"] = dict(median=c["planted"]["main"]["median"], n=c["planted"]["n"])
        out["unplanted"] = dict(median=c["unplanted"]["main"]["median"], n=c["unplanted"]["n"])
    return out, c["values"]["main"]


def eye_key(seed_base, row, k):
    """E1 の置換と揃えの鍵（D6）: [SEED (+ 93), 土台, 面, 構造, 形, k, 段の番号, 種]。"""
    li = [0.0, 1e-3, 3e-3, 1e-2, 3e-2].index(row["level"])
    return [seed_base, row["base"], row["face"], row["struct"], row["shape"], k, li, row["seed"]]


def run_eye(writers, P, H_, ks, row, seed):
    UC = EY.count_writers(writers, 26)
    out = {}
    for k in ks:
        perms = EY.draw_perms(np.random.default_rng(eye_key(seed, row, k)), P)
        key = eye_key(seed + 93, row, k)
        c = EY.eval_cell(UC, P, H_, k, 0, perms, key)
        out[str(k)] = dict(p=c["E1"]["p"], W=c["E1"]["W"], auc_mean=float(np.mean(c["E1"]["auc"])),
                           nA=c["nA"], nB=c["nB"])
    return out
