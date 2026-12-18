"""被覆が名目を下回る原因の確かめ（作業記録 判断 6・7）。条件 v1 の決め方（M7）には使わない。

  python3 -I cover_probe.py POOL_JSON NDAY_JSON OUT_JSON

効果を全機会で一定にした場面（問い: (a) の止まり ＝ (c) ＋ D、誘い: (b) のしおり ＝ (c) ＋ θ）と、
v1 の効果の揺れる場面を、記録の 56 日・K 2000・R 1000 で回し、反転の区間の被覆を 2 通りに数える。
  strict: 下端 ≤ 真の差 ≤ 上端（v1 の M4 と同じ）
  widened: 下端 − 刻み ≤ 真の差 ≤ 上端 ＋ 刻み（棄却された隣の格子点まで広げる・judge_k の「内側」と同じ広げ方）
真の差が格子点に乗る場面（D 20 000・θ 0.10）と、格子点の間に落ちる場面（D 20 500・θ 0.105）を並べ、
格子の刻みの影響と効果の揺れの影響を分ける。出すのは集計だけ。
誘いの一定の効果の場面は (b) のしおりに θ を足すので 0/1 でなくなる（被覆の確かめのためで、しおりの場面ではない）。
"""

from __future__ import annotations

import json
import multiprocessing as mp
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import power_sim as P  # noqa: E402

PROBE_VERSION = "s1-cover-probe-1"
K = 2000
REPS = 1000
DAYS = 56

SCENARIOS = [
    {"name": "ask:const20000", "cmp": "ask", "const": 20000.0},
    {"name": "ask:const20500", "cmp": "ask", "const": 20500.0},
    {"name": "ask:tau20", "cmp": "ask", "tau_ms": 20000},
    {"name": "ask:tau0", "cmp": "ask", "tau_ms": 0},
    {"name": "invite:p00.05:const0.10", "cmp": "invite", "const": 0.10, "p0": 0.05},
    {"name": "invite:p00.05:const0.105", "cmp": "invite", "const": 0.105, "p0": 0.05},
    {"name": "invite:p00.05:theta0.1", "cmp": "invite", "theta": 0.10, "p0": 0.05},
    {"name": "invite:p00.02:theta0.1", "cmp": "invite", "theta": 0.10, "p0": 0.02},
]


def make_person(pool: dict, sc: dict, rng: random.Random, cfg: dict, nday: list[int]) -> dict:
    """v1 の person を呼び、一定の効果の場面では効果の無い結果に D・θ を足す（乱数の引き方は v1 と同じ）。"""
    scn = {"tau_ms": sc.get("tau_ms", 0), "p0": sc.get("p0", 0.05), "theta": sc.get("theta", 0.0),
           "nday": P.nday_sampler(nday)}
    const = sc.get("const")
    if const is not None:
        if sc["cmp"] == "ask":
            scn["sharp_null_ask"] = True
        else:
            scn["theta"] = 0.0
    pp = P.person(pool, scn, rng, cfg, DAYS)
    if const is not None:
        if sc["cmp"] == "ask":
            pp["y"] = pp["y"] + const * (pp["arm"] == 0)
            pp["dy"] = np.full_like(pp["dy"], const)
        else:
            pp["bm"] = pp["bm"] + const * (pp["arm"] == 1)
            pp["db"] = np.full_like(pp["db"], const)
    return pp


def one(pool: dict, cfg: dict, sc: dict, rep: int, seed: int, nday: list[int]) -> dict:
    rng = random.Random(f"{seed}:probe:{sc['name']}:{rep}")
    pp = make_person(pool, sc, rng, cfg, nday)
    code = 0 if sc["cmp"] == "ask" else 1
    o = "stall_ms" if code == 0 else "bookmark"
    truth = P.true_delta(pp, code, pp["dy"] if code == 0 else pp["db"])
    nrng = np.random.default_rng(rng.getrandbits(63))
    red = nrng.integers(0, 3, size=(K, len(pp["arm"])))
    e = P.compare_np(pp, red, code, o, cfg)
    iv = e.get("interval") or {}
    if truth is None or iv.get("lo") is None:
        return {"strict": False, "widened": False, "has_iv": False, "truth": truth,
                "edge": False}
    step = iv["grid"][2]
    return {"strict": bool(iv["lo"] <= truth <= iv["hi"]),
            "widened": bool(iv["lo"] - step <= truth <= iv["hi"] + step),
            "has_iv": True, "truth": truth,
            "edge": bool(iv["at_grid_edge"] or iv["noncontiguous"]),
            "below": bool(truth < iv["lo"]), "above": bool(truth > iv["hi"])}


_W: dict = {}


def _init(pool_path: str, cfg: dict, seed: int, nday: list[int]) -> None:
    _W.update(pool=json.loads(Path(pool_path).read_text(encoding="utf-8")), cfg=cfg, seed=seed,
              nday=nday)


def _work(args) -> dict:
    sc, rep = args
    return one(_W["pool"], _W["cfg"], sc, rep, _W["seed"], _W["nday"])


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    pool_path, nday_path, out_path = argv
    cfg = P.load_cfg()
    nday = json.loads(Path(nday_path).read_text(encoding="utf-8"))
    seed = int((P.EXP / "SEED").read_text().strip())
    out = {"probe_version": PROBE_VERSION, "sim_version": P.SIM_VERSION, "k": K, "reps": REPS,
           "days": DAYS, "scenarios": {}}
    with mp.Pool(initializer=_init, initargs=(pool_path, cfg, seed, nday)) as mpool:
        for sc in SCENARIOS:
            runs = mpool.map(_work, [(sc, r) for r in range(REPS)])
            n = len(runs)
            out["scenarios"][sc["name"]] = {
                "cover_strict": sum(r["strict"] for r in runs) / n,
                "cover_widened": sum(r["widened"] for r in runs) / n,
                "no_interval": sum(not r["has_iv"] for r in runs) / n,
                "edge_or_noncontiguous": sum(r["edge"] for r in runs) / n,
                "miss_below": sum(r.get("below", False) for r in runs) / n,
                "miss_above": sum(r.get("above", False) for r in runs) / n,
                "truth_n": len(tr := [r["truth"] for r in runs if r["truth"] is not None]),
                "truth_mean": float(np.mean(tr)) if tr else None,
            }
            print(sc["name"], json.dumps(out["scenarios"][sc["name"]]), file=sys.stderr)
    Path(out_path).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
