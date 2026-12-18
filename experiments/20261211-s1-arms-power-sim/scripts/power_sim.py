"""段 1 の節 K の見込みの模擬（事前登録 §3 の 10・conditions.md の M1〜M7）。

  python3 -I power_sim.py --selftest
  python3 -I power_sim.py --extract RECORDS_DIR POOL_JSON        （M1・窓の元を ~/.cache に作る）
  python3 -I power_sim.py --run POOL_JSON NDAY_JSON OUT_JSON   （M2〜M6・conditions.md の固定の後だけ）
  python3 -I power_sim.py --time                                 （合成の窓の元で 1 回の解析の秒数だけを測る）

解析の script（experiments/20261204-stage1-arms-analysis/scripts/analysis.py・s1-kr-2）の読み込み・欠けの
区間・介入の区間・τ の格子・判定（judge_k）をそのまま呼ぶ。引き直しの内側（Δ・p・反転）だけを numpy で
書き直し、自己検査で analysis.py の weighted_delta・p_two_sided・invert と一致することを縛る。

記録から外へ出すのは集計だけ（本ごと・日ごとの値・時刻・ファイル名を出さない・conditions.md M1）。
"""

from __future__ import annotations

import bisect
import json
import math
import multiprocessing as mp
import os
import random
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
ANALYSIS_DIR = EXP.parent / "20261204-stage1-arms-analysis" / "scripts"
sys.path.insert(0, str(ANALYSIS_DIR))
import analysis as A  # noqa: E402

SIM_VERSION = "s1-power-2"
COND_MARK = "<!-- conditions: fixed v2 -->"
CONFIG = EXP.parent / "20261204-stage1-arms-analysis" / "config.s1-20261211.json"

# M1
MIN_SESSION_START = 1790812800000  # 2026-10-01T00:00:00Z
PAST_MIN = (0, 1, 40)
PAST_MAX = (0, 1, 49)
WARMUP_MS = 31000
AWAY_IDLE_MS = 180000
GRID_MS = 60000
# M2
DAYS_PLAN = 56
PRE_DAYS = 28
SPACING_MS = 360000
CAP_SPAN_MS = 1200000
CAP_N = 2
POISSON_MEANS = (4.0, 6.3, 8.0)
# M5
TAUS_S = (0, 5, 10, 15, 20, 30)
ASK_CONST_S = (20,)  # v2: (iii) の問いの場面（止まりに一定の量を足す・δ_K1 を確かに超える）
P0S = (0.02, 0.05, 0.10)
THETAS = (0.0, 0.05, 0.10, 0.15)
PERIODS = (14, 28, 42, 56)
REPS = 1000
KS = (500, 1000, 2000, 5000)  # v2: 5000 を足す
K_REF = 10000  # v2: 5000 → 10000
# M7
NK_CANDIDATES = (20, 30, 40, 50, 60, 80, 100)
NULL_FALSE_MAX = 0.06
COVER_MIN = 0.93
SMALL_FALSE_MAX = 0.05
K_AGREE_MIN = 0.99

ARMS = ("ask", "invite", "none")
KIND_IDX = {"pre": 0, "on": 1, "off": 2}


def load_cfg() -> dict:
    """解析の設定を読む（redraws は模擬が自分で決めるので、analysis.load_config の空欄の検査を通さない）。"""
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def vtuple(v: str) -> tuple:
    try:
        return tuple(int(x) for x in str(v).split(".")[:3])
    except ValueError:
        return ()


# ---------------------------------------------------------------------------
# 結果の量（S1-K4 の式・analysis.Outcomes.of と同じ）
# ---------------------------------------------------------------------------

def stall(offs: list[int], L: int, g: int) -> int:
    pts = [0, *offs, L]
    return sum(b - a for a, b in zip(pts, pts[1:]) if b - a >= g)


def ask_offsets(offs: list[int], card_ms: int, margin_after: int, tau_ms: int, L: int) -> list[int]:
    """(a) の窓（判断 2）: [0, c + 余白) の押下を消し、その後を τ 遅らせ、L 以後を落とす。"""
    cut = card_ms + margin_after
    return [o + tau_ms for o in offs if o >= cut and o + tau_ms < L]


# ---------------------------------------------------------------------------
# M1 窓の元
# ---------------------------------------------------------------------------

def past_files(records_dir: str) -> list[Path]:
    out = []
    for p in sorted(Path(records_dir).glob("gse_o1_*.ndjson")):
        with open(p, encoding="utf-8") as fh:
            first = fh.readline()
        try:
            m = json.loads(first)
        except json.JSONDecodeError:
            continue
        if m.get("type") != "meta":
            continue
        v = vtuple(m.get("app_version", ""))
        ss = m.get("session_start")
        if v and PAST_MIN <= v <= PAST_MAX and isinstance(ss, int) and ss >= MIN_SESSION_START:
            out.append(p)
    return out


def card_lengths(paths: list[Path]) -> list[int]:
    """過去の問いのカードの開いていた長さ（gap_dist の §2 と同じ取り方: 出した時刻＝分析窓の終わり＋1 秒）。"""
    pat = re.compile(r'"type":"realtime_label"')
    out = []
    for p in paths:
        with open(p, encoding="utf-8") as fh:
            for line in fh:
                if not pat.search(line):
                    continue
                v = json.loads(line)
                a = v.get("analysis_window_end_ms")
                t = v.get("ts")
                if isinstance(a, int) and isinstance(t, int) and t >= a + 1000:
                    out.append(t - (a + 1000))
    return sorted(out)


def in_half_open(t: int, spans: list[tuple[int, int]], starts: list[int]) -> bool:
    k = bisect.bisect_right(starts, t) - 1
    return k >= 0 and spans[k][0] <= t < spans[k][1]


def shiori_spans(rec) -> list[tuple[int, int]]:
    """しおりの間をファイルごとに作る（閉じていない on はそのファイルの終わりで閉じる・gap_dist と同じ）。"""
    out = []
    for f_start, f_end in rec.file_bounds:
        ev = [(t, on) for t, on in rec.shiori if f_start <= t <= f_end]
        out.extend(A.on_off_spans(ev, f_end))
    return A.merge_half_open(out)


def extract(records_dir: str, cfg: dict) -> dict:
    paths = past_files(records_dir)
    if not paths:
        raise SystemExit("過去の版の記録が無い")
    rec = A.read_records(paths)
    L = cfg["window_ms"]
    miss = A.missing_intervals(rec, cfg["incomplete_window"]["feat_hole_ms"])
    allmiss = A.merge_half_open([s for v in miss.values() for s in v])
    ms_starts = [a for a, _ in allmiss]
    spans = A.intervention_spans(rec, cfg["intervention_margin_ms"], L)
    sp_starts = [a for a, _ in spans]
    shi = shiori_spans(rec)
    shi_starts = [a for a, _ in shi]
    press_ts = [t for t, _ in rec.presses]
    cats = cfg["work_key_categories"]
    work = [t for t, c in rec.presses if (cats == "all" or c in set(cats))
            and not A.in_spans(t, spans, sp_starts)]
    days: dict = {}
    for f_start, f_end in rec.file_bounds:
        T = f_start + WARMUP_MS
        while T <= f_end:
            k = bisect.bisect_right(press_ts, T)
            ok = k > 0 and press_ts[k - 1] > T - AWAY_IDLE_MS
            ok = ok and not in_half_open(T, shi, shi_starts)
            ok = ok and not A.in_spans(T, spans, sp_starts)
            ok = ok and not in_half_open(T, allmiss, ms_starts)
            if ok:
                lo = bisect.bisect_left(work, T)
                hi = bisect.bisect_left(work, T + L)
                missing = A.overlaps_any(T, T + L, allmiss, ms_starts)
                days.setdefault(A.local_day(T, cfg["utc_offset_secs"]), []).append(
                    [T, [w - T for w in work[lo:hi]], missing])
            T += GRID_MS
    cards = card_lengths(paths)
    pool_days = [sorted(v) for _, v in sorted(days.items())]
    return {"sim_version": SIM_VERSION, "analysis_version": A.ANALYSIS_VERSION,
            "days": pool_days, "card_ms": cards,
            "summary": {"files": len(paths), "days": len(pool_days),
                        "windows": sum(len(d) for d in pool_days),
                        "windows_missing": sum(1 for d in pool_days for w in d if w[2]),
                        "cards": len(cards),
                        "cards_over_spacing": sum(1 for c in cards if c > SPACING_MS)}}


# ---------------------------------------------------------------------------
# M2・M3 1 人の段 1
# ---------------------------------------------------------------------------

def day_kinds(n_days: int) -> list[str]:
    plan = ["pre"] * PRE_DAYS + ["on" if i % 2 == 0 else "off" for i in range(DAYS_PLAN - PRE_DAYS)]
    return plan[:n_days]


def poisson(rng: random.Random, lam: float) -> int:
    k, p, L = 0, 1.0, math.exp(-lam)
    while True:
        p *= rng.random()
        if p <= L:
            return k
        k += 1


def pick_times(rng: random.Random, windows: list, n: int) -> list:
    """空け 6 分・直近 20 分に 2 回までを満たす機会を、無作為な順に n 個まで取る（M2）。"""
    idx = list(range(len(windows)))
    rng.shuffle(idx)
    taken: list[int] = []
    out = []
    for i in idx:
        if len(out) >= n:
            break
        T = windows[i][0]
        k = bisect.bisect_left(taken, T)
        if k > 0 and T - taken[k - 1] < SPACING_MS:
            continue
        if k < len(taken) and taken[k] - T < SPACING_MS:
            continue
        trial = taken[:k] + [T] + taken[k:]
        if any(trial[j + CAP_N] - trial[j] < CAP_SPAN_MS for j in range(len(trial) - CAP_N)):
            continue
        taken = trial
        out.append(windows[i])
    return out


def person(pool: dict, scen: dict, rng: random.Random, cfg: dict, n_days: int) -> dict:
    """1 人の段 1 の使える機会（層・観測の腕・観測の結果・真の差）。"""
    L, g = cfg["window_ms"], cfg["stall_gap_ms"]
    after = cfg["intervention_margin_ms"][1]
    s, arm, y, bm, ya_minus_yc, bb_minus_bc = [], [], [], [], [], []
    dropped = 0
    for kind in day_kinds(n_days):
        src = pool["days"][rng.randrange(len(pool["days"]))]
        nd = scen["nday"](rng)
        for T, offs, missing in pick_times(rng, src, nd):
            a = rng.randrange(3)
            c = pool["card_ms"][rng.randrange(len(pool["card_ms"]))]
            u = rng.random()
            if missing:
                dropped += 1
                continue
            yc = stall(offs, L, g)
            if scen.get("sharp_null_ask"):
                ya = yc
            elif scen.get("ask_const_ms") is not None:
                ya = yc + scen["ask_const_ms"]
            else:
                ya = stall(ask_offsets(offs, c, after, scen["tau_ms"], L), L, g)
            bc = 1 if u < scen["p0"] else 0
            bb = 1 if u < scen["p0"] + scen["theta"] else 0
            s.append(KIND_IDX[kind])
            arm.append(a)
            y.append(ya if a == 0 else yc)
            bm.append(bb if a == 1 else bc)
            ya_minus_yc.append(ya - yc)
            bb_minus_bc.append(bb - bc)
    return {"s": np.array(s, dtype=np.int64), "arm": np.array(arm, dtype=np.int64),
            "y": np.array(y, dtype=np.float64), "bm": np.array(bm, dtype=np.float64),
            "dy": np.array(ya_minus_yc, dtype=np.float64),
            "db": np.array(bb_minus_bc, dtype=np.float64), "dropped": dropped}


# ---------------------------------------------------------------------------
# M4 解析（analysis.py の weighted_delta・p_two_sided・invert と一致させる）
# ---------------------------------------------------------------------------

def deltas(arms: np.ndarray, y: np.ndarray, s: np.ndarray, code: int) -> np.ndarray:
    """arms は (K, n)。行ごとの Δ ＝ Σ_s w_s（腕の平均_s − (c) の平均_s）。定まらない行は nan。"""
    arms = np.atleast_2d(arms)
    K = arms.shape[0]
    num = np.zeros(K)
    total = np.zeros(K)
    for st in np.unique(s):
        m = s == st
        A_ = arms[:, m]
        ya = (A_ == code).astype(np.float64)
        yc = (A_ == 2).astype(np.float64)
        na = ya.sum(1)
        nc = yc.sum(1)
        used = (na > 0) & (nc > 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            d = ya @ y[m] / na - yc @ y[m] / nc
        n = np.where(used, na + nc, 0.0)
        num += np.where(used, n * d, 0.0)
        total += n
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(total > 0, num / total, np.nan)


def p_two(obs: float, null: np.ndarray) -> float | None:
    if np.isnan(null).any():
        return None
    tol = 1e-9 * max(1.0, abs(obs))
    c = int((np.abs(null) >= abs(obs) - tol).sum())
    return (1 + c) / (1 + len(null))


def invert_np(grid: list[float], d_obs: float, r_obs: float, dys: np.ndarray, drs: np.ndarray,
              alpha: float) -> dict:
    G = np.array(grid)
    t = np.abs(d_obs - G * r_obs)
    tol = 1e-9 * np.maximum(1.0, t)
    stat = np.abs(dys[None, :] - G[:, None] * drs[None, :])
    c = (stat >= (t - tol)[:, None]).sum(1)
    p = (1 + c) / (1 + len(dys))
    acc = np.nonzero(p >= alpha)[0]
    meta = {"grid": [grid[0], grid[-1], grid[1] - grid[0]], "accepted_points": int(len(acc))}
    if len(acc) == 0:
        return {"lo": None, "hi": None, "noncontiguous": False, "at_grid_edge": False, **meta}
    return {"lo": grid[acc[0]], "hi": grid[acc[-1]],
            "noncontiguous": bool(acc[-1] - acc[0] + 1 != len(acc)),
            "at_grid_edge": bool(acc[0] == 0 or acc[-1] == len(grid) - 1), **meta}


def compare_np(pp: dict, redraw: np.ndarray, code: int, o: str, cfg: dict) -> dict:
    y = pp["y"] if o == "stall_ms" else pp["bm"]
    s = pp["s"]
    obs = float(deltas(pp["arm"][None, :], y, s, code)[0])
    if math.isnan(obs):
        return {"delta": None}
    dys = deltas(redraw, y, s, code)
    r = (pp["arm"] == code).astype(np.float64)
    drs = deltas(redraw, r, s, code)
    r_obs = float(deltas(pp["arm"][None, :], r, s, code)[0])
    p = p_two(obs, dys)
    e = {"delta": obs, "p": p}
    if p is not None:
        e["interval"] = invert_np(A.tau_grid(o, cfg["window_ms"]), obs, r_obs, dys, drs, cfg["alpha"])
    return e


def true_delta(pp: dict, code: int, diff: np.ndarray) -> float | None:
    """真の効果（M3）: 層ごとの潜在の結果の差の平均を、観測の腕の数の重みで合わせた値。"""
    num = 0.0
    total = 0.0
    for st in np.unique(pp["s"]):
        m = pp["s"] == st
        na = int((pp["arm"][m] == code).sum())
        nc = int((pp["arm"][m] == 2).sum())
        if na and nc:
            num += (na + nc) * float(diff[m].mean())
            total += na + nc
    return num / total if total else None


def covers(iv: dict, truth: float | None) -> tuple[bool | None, bool | None]:
    """被覆（v2・判断 7）: strict は [下端, 上端]、widened は棄却された隣の格子点まで広げた
    [下端 − 刻み, 上端 ＋ 刻み]（judge_k の「内側」と同じ広げ方）。区間か真の差が無ければ None。"""
    if truth is None or not iv or iv.get("lo") is None:
        return None, None
    step = iv["grid"][2]
    return (iv["lo"] <= truth <= iv["hi"], iv["lo"] - step <= truth <= iv["hi"] + step)


def judge(e: dict, n_arm: int, n_none: int, cfg: dict, arm: str, o: str) -> str:
    """analysis.judge_k を n_k ＝ 0 で呼ぶ（n_K は後から当て直す・M6）。"""
    res = {"comparisons": {arm: {o: e}}, "arms_reproduced": True,
           "usable_by_day_kind_and_arm": {"all": {arm: n_arm, "none": n_none}}}
    return A.judge_k(res, {**cfg, "n_k": 0})[arm]


# ---------------------------------------------------------------------------
# M5・M6 場面
# ---------------------------------------------------------------------------

def scenarios(nday_counts: list[int] | None, quick: bool) -> list[dict]:
    ndays = []
    if nday_counts:
        ndays.append(("records", nday_counts))
    ndays += [(f"poisson{m}", m) for m in POISSON_MEANS]
    out = []
    main_nd = ndays[0][0]
    for nd_name, nd in ndays:
        periods = PERIODS if nd_name == main_nd else (56,)
        for per in periods:
            for tau in TAUS_S:
                out.append({"name": f"ask:tau{tau}:{nd_name}:{per}d", "cmp": "ask",
                            "tau_ms": tau * 1000, "p0": 0.05, "theta": 0.0, "nd": nd,
                            "days": per})
            for dc in ASK_CONST_S:
                out.append({"name": f"ask:const{dc}:{nd_name}:{per}d", "cmp": "ask",
                            "ask_const_ms": dc * 1000, "tau_ms": 0, "p0": 0.05, "theta": 0.0,
                            "nd": nd, "days": per})
            out.append({"name": f"ask:sharp_null:{nd_name}:{per}d", "cmp": "ask",
                        "sharp_null_ask": True, "tau_ms": 0, "p0": 0.05, "theta": 0.0, "nd": nd,
                        "days": per})
            for p0 in P0S:
                for th in THETAS:
                    out.append({"name": f"invite:p0{p0}:theta{th}:{nd_name}:{per}d",
                                "cmp": "invite", "tau_ms": 0, "p0": p0, "theta": th, "nd": nd,
                                "days": per})
    if quick:
        out = [sc for sc in out if sc["days"] == 56 and ("const20:" in sc["name"] or "sharp" in
               sc["name"] or "theta0.1:" in sc["name"])][:4]
    return out


def nday_sampler(nd):
    if isinstance(nd, list):
        return lambda rng: nd[rng.randrange(len(nd))]
    return lambda rng: poisson(rng, nd)


def redraws(rng: random.Random, n: int, ks) -> dict:
    """引き直しの腕の行列を K ごとに作る。候補の K は 1 本の乱数列の先頭の行を共有し（v1 と同じ）、
    基準の K_REF は候補と独立な別の乱数列で引く（v2・判断 8: 先頭を共有すると一致が甘く出る）。"""
    nrng = np.random.default_rng(rng.getrandbits(63))
    ref_seed = rng.getrandbits(63)
    kc = [k for k in ks if k != K_REF]
    base = nrng.integers(0, 3, size=(max(kc), n)).astype(np.int8) if kc else None
    out = {k: base[:k] for k in kc}
    if K_REF in ks:
        out[K_REF] = np.random.default_rng(ref_seed).integers(0, 3, size=(K_REF, n)).astype(np.int8)
    return out


def run_one(args) -> dict:
    pool, cfg, sc, rep, seed, ks = args
    rng = random.Random(f"{seed}:{sc['name']}:{rep}")
    scn = {**sc, "nday": nday_sampler(sc["nd"])}
    pp = person(pool, scn, rng, cfg, sc["days"])
    code = 0 if sc["cmp"] == "ask" else 1
    o = "stall_ms" if sc["cmp"] == "ask" else "bookmark"
    arm_name = ARMS[code]
    n_arm = int((pp["arm"] == code).sum())
    n_none = int((pp["arm"] == 2).sum())
    truth = true_delta(pp, code, pp["dy"] if code == 0 else pp["db"])
    red = redraws(rng, len(pp["arm"]), ks)
    out = {"n_arm": n_arm, "n_none": n_none, "dropped": pp["dropped"], "truth": truth, "by_k": {}}
    for k in ks:
        t0 = time.perf_counter()
        e = compare_np(pp, red[k], code, o, cfg)
        j = judge(e, n_arm, n_none, cfg, arm_name, o) if e.get("delta") is not None else "判定不能（p が無い）"
        iv = e.get("interval") or {}
        cov_strict, cov = covers(iv, truth)
        out["by_k"][k] = {"judge": j, "p": e.get("p"), "cover": cov, "cover_strict": cov_strict,
                          "edge": bool(iv.get("at_grid_edge") or iv.get("noncontiguous")),
                          "width": (iv["hi"] - iv["lo"]) if iv.get("lo") is not None else None,
                          "secs": time.perf_counter() - t0}
    return out


_W: dict = {}


def _init_worker(pool_path: str, cfg: dict, seed: int) -> None:
    _W["pool"] = json.loads(Path(pool_path).read_text(encoding="utf-8"))
    _W["cfg"] = cfg
    _W["seed"] = seed


def _run_worker(args) -> dict:
    sc, rep, ks = args
    return run_one((_W["pool"], _W["cfg"], sc, rep, _W["seed"], ks))


def summarize(sc: dict, runs: list[dict], k: int, cfg: dict) -> dict:
    """判定の割合を n_K の候補ごとに当て直して出す（M6）。"""
    d = {"δ": cfg["delta_k1_ms"] if sc["cmp"] == "ask" else cfg["delta_k2"]}
    truths = [r["truth"] for r in runs if r["truth"] is not None]
    d["truth_mean"] = sum(truths) / len(truths) if truths else None
    narm = sorted(min(r["n_arm"], r["n_none"]) for r in runs)
    d["min_arm_n_q"] = [narm[int(q * (len(narm) - 1))] for q in (0.1, 0.5, 0.9)]
    d["dropped_mean"] = sum(r["dropped"] for r in runs) / len(runs)
    d["by_nk"] = {}
    for nk in (0, *NK_CANDIDATES):
        js = []
        cov = []
        cov_s = []
        for r in runs:
            b = r["by_k"][k]
            if min(r["n_arm"], r["n_none"]) < nk:
                js.append("判定不能（機会が n_k 未満）")
                continue
            js.append(b["judge"])
            cov.append(bool(b["cover"]))
            cov_s.append(bool(b.get("cover_strict")))
        n = len(runs)
        cnt: dict = {}
        for j in js:
            cnt[j] = cnt.get(j, 0) + 1
        eligible = sum(1 for r in runs if min(r["n_arm"], r["n_none"]) >= nk)
        d["by_nk"][nk] = {"judge_share": {kk: v / n for kk, v in sorted(cnt.items())},
                          "eligible": eligible,
                          "cover_all": (sum(cov) / len(cov)) if cov else 0.0,
                          "cover_strict_all": (sum(cov_s) / len(cov_s)) if cov_s else 0.0}
    ws = [r["by_k"][k]["width"] for r in runs if r["by_k"][k]["width"] is not None]
    d["width_strict_mean"] = sum(ws) / len(ws) if ws else None  # [下端, 上端] の幅（広げた区間は ＋ 2 刻み）
    d["edge_share"] = sum(1 for r in runs if r["by_k"][k].get("edge")) / len(runs)  # 被覆には数える（M4）
    d["secs_mean"] = sum(r["by_k"][k]["secs"] for r in runs) / len(runs)
    return d


MIN_ELIGIBLE_REPS = 100


def nk_targets(sc: dict, cfg: dict) -> dict:
    """M7 の規則をどの場面に当てるかを、模擬の値だけで前もって決める（結果の揺れで選ばない）。"""
    null = bool(sc.get("sharp_null_ask")) or (sc["cmp"] == "invite" and sc["theta"] == 0)
    if sc["cmp"] == "ask":
        # v2: τ の場面は (iii) に当てない（真の差が δ に届かない・判断 5・6）。一定の量の場面だけ。
        big = sc.get("ask_const_ms") is not None and sc["ask_const_ms"] >= cfg["delta_k1_ms"]
    else:
        big = sc["theta"] >= cfg["delta_k2"] - 1e-12
    return {"null": null, "big": big}


def pick_nk(summ: dict, scs: dict, cfg: dict | None = None) -> dict:
    """M7 の n_K の規則。割合は、各腕の使える機会が n_K 以上の回だけで数え直す。

    区間の無い回は被覆しないと数える。使える回が MIN_ELIGIBLE_REPS 未満の場面が 1 つでもある n_K は
    評価できないとして採らない（飛ばさない）。"""
    cfg = cfg or load_cfg()
    report = {}
    for nk in NK_CANDIDATES:
        bad = []
        for name, s in summ.items():
            b = s["by_nk"][nk]
            el = b["eligible"]
            if el < MIN_ELIGIBLE_REPS:
                bad.append((name, "評価できない（使える回が少ない）"))
                continue
            share = {k: v * s["reps"] / el for k, v in b["judge_share"].items()}
            tg = nk_targets(scs[name], cfg)
            if tg["null"] and share.get("あり（Δ > 0）", 0) + share.get("逆向き（Δ < 0）", 0) > NULL_FALSE_MAX:
                bad.append((name, "null"))
            if b["cover_all"] < COVER_MIN:
                bad.append((name, "cover"))
            if tg["big"] and share.get("δ より小さい", 0) > SMALL_FALSE_MAX:
                bad.append((name, "small"))
        report[nk] = bad
    chosen = next((nk for nk in NK_CANDIDATES if not report[nk]), None)
    return {"n_k": chosen, "violations": {nk: v[:10] for nk, v in report.items()}}


def run(pool_path: str, nday_path: str, out_path: str, quick: bool = False) -> None:
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    cond = (EXP / "conditions.md").read_text(encoding="utf-8")
    if COND_MARK not in cond:
        raise SystemExit("conditions.md が固定されていない（記録で回すのは固定の後）")
    cfg = load_cfg()
    if cfg["delta_k1_ms"] is None or cfg["delta_k2"] is None:
        raise SystemExit("設定の δ が空欄")
    pool = json.loads(Path(pool_path).read_text(encoding="utf-8"))
    nday = json.loads(Path(nday_path).read_text(encoding="utf-8"))
    if not (isinstance(nday, list) and nday and all(isinstance(x, int) and x >= 0 for x in nday)):
        raise SystemExit("1 日の機会の数は 0 以上の整数の配列")
    seed = int((EXP / "SEED").read_text().strip())
    reps = 20 if quick else REPS
    out: dict = {"sim_version": SIM_VERSION, "analysis_version": A.ANALYSIS_VERSION,
                 "pool_summary": pool["summary"], "reps": reps, "scenarios": {}}
    with mp.Pool(initializer=_init_worker, initargs=(pool_path, cfg, seed)) as mpool:
        for sc in scenarios(nday, quick):
            ref = (not quick and sc["days"] == 56 and sc["nd"] is nday
                   and any(x in sc["name"] for x in ("tau0:", "tau15:", "p00.05:theta0.0:",
                                                     "p00.05:theta0.1:")))
            ks = (*KS, K_REF) if ref else KS
            runs = mpool.map(_run_worker, [(sc, r, ks) for r in range(reps)])
            ent = {"reps": reps, "by_k": {k: summarize(sc, runs, k, cfg) for k in KS}}
            for k in KS:
                ent["by_k"][k]["reps"] = reps
            if ref:
                ent["k_agreement"] = {k: sum(1 for r in runs if r["by_k"][k]["judge"] ==
                                             r["by_k"][K_REF]["judge"]) / reps for k in KS}
                ent["p_cross_005"] = {k: sum(1 for r in runs if None not in (
                    r["by_k"][k]["p"], r["by_k"][K_REF]["p"]) and (r["by_k"][k]["p"] < 0.05) !=
                    (r["by_k"][K_REF]["p"] < 0.05)) for k in KS}
            out["scenarios"][sc["name"]] = ent
            print(sc["name"], file=sys.stderr)
    agree = {k: min((e["k_agreement"][k] for e in out["scenarios"].values() if "k_agreement" in e),
                    default=None) for k in KS}
    out["k_rule"] = {"min_agreement": agree,
                     "k": next((k for k in KS if agree[k] is not None and agree[k] >= K_AGREE_MIN),
                               None)}
    k_use = out["k_rule"]["k"]
    if k_use is None:
        out["nk_rule"] = {"n_k": None, "reason": "K が決まらない（M7）"}
    else:
        out["nk_rule"] = pick_nk({n: {**e["by_k"][k_use]} for n, e in out["scenarios"].items()},
                                 {n: sc for n, sc in ((s_["name"], s_) for s_ in scenarios(nday, quick))})
    Path(out_path).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


# ---------------------------------------------------------------------------
# 自己検査（合成のデータだけ）
# ---------------------------------------------------------------------------

def synth_pool(rng: random.Random, n_days: int = 20) -> dict:
    days = []
    for _ in range(n_days):
        ws = []
        T = 0
        for _ in range(150):
            T += GRID_MS
            if rng.random() < 0.4:
                offs = []
            else:
                t = 0
                offs = []
                while True:
                    t += int(rng.expovariate(1 / 1500)) + 50
                    if rng.random() < 0.02:
                        t += rng.randrange(5000, 60000)
                    if t >= 180000:
                        break
                    offs.append(t)
            ws.append([T, offs, rng.random() < 0.05])
        days.append(ws)
    cards = sorted(int(rng.lognormvariate(math.log(13000), 1.2)) for _ in range(300))
    return {"days": days, "card_ms": cards, "summary": {}}


def selftest() -> None:
    cfg = load_cfg()
    cfg = {**cfg, "delta_k1_ms": 15000, "delta_k2": 0.10, "n_k": 0}
    L, g = cfg["window_ms"], cfg["stall_gap_ms"]
    checks = 0

    def ok(c, msg):
        nonlocal checks
        if not c:
            raise SystemExit(f"selftest FAIL: {msg}")
        checks += 1

    # 1. 止まりの式（窓の端も間隔の端）
    ok(stall([], L, g) == L, "押下なしは L")
    ok(stall([1000, 1500], L, g) == 1000 * 0 + L - 1500, "端の 1 秒は g 未満で落ちる")
    ok(stall([3000], L, g) == L, "1 押下は両側とも g 以上")
    # 2. (a) の窓: カードの間を消し、τ 遅らせ、L で落とす
    ok(ask_offsets([1000, 5000, 20000, 179000], 3000, 2000, 10000, L) == [15000, 30000],
       "カードの区間と τ と頭打ち")
    ok(ask_offsets([10000], 0, 0, 0, L) == [10000], "τ 0・カード 0 は変えない")
    # 3. analysis.Outcomes.of と同じ止まりの値（合成の記録）
    rng = random.Random(1)
    offs = sorted(rng.sample(range(L), 40))
    pts = [0, *offs, L]
    ok(stall(offs, L, g) == sum(b - a for a, b in zip(pts, pts[1:]) if b - a >= g), "式の写し")
    # 4. 空けと上限
    ws = [[i * 60000, [], False] for i in range(200)]
    for s_ in range(20):
        got = sorted(w[0] for w in pick_times(random.Random(s_), ws, 30))
        ok(all(b - a >= SPACING_MS for a, b in zip(got, got[1:])), "空け 6 分")
        ok(all(got[j + 2] - got[j] >= CAP_SPAN_MS for j in range(len(got) - 2)), "20 分に 2 回")
    # 5. numpy の Δ・p・反転が analysis.py と一致する
    for trial in range(30):
        r = random.Random(100 + trial)
        n = r.randrange(20, 60)
        s = [r.randrange(3) for _ in range(n)]
        arm = [r.randrange(3) for _ in range(n)]
        y = [float(r.randrange(0, 180)) * 1000 for _ in range(n)]
        K = 199
        red = [[r.randrange(3) for _ in range(n)] for _ in range(K)]
        names = {0: "ask", 1: "invite", 2: "none"}
        for code in (0, 1):
            nm = names[code]
            ref_obs = A.weighted_delta([(si, names[a], yi) for si, a, yi in zip(s, arm, y)], nm)["delta"]
            ref_null = [A.weighted_delta([(si, names[a], yi) for si, a, yi in zip(s, rr, y)], nm)["delta"]
                        for rr in red]
            npd = deltas(np.array([arm]), np.array(y), np.array(s), code)[0]
            npn = deltas(np.array(red), np.array(y), np.array(s), code)
            if ref_obs is None:
                ok(math.isnan(npd), "定まらない Δ は nan")
                continue
            ok(abs(npd - ref_obs) < 1e-6, "観測の Δ")
            ok(all((x is None and math.isnan(v)) or (x is not None and abs(v - x) < 1e-6)
                   for x, v in zip(ref_null, npn)), "引き直しの Δ")
            ref_p = A.p_two_sided(ref_obs, ref_null)
            ok(ref_p == p_two(ref_obs, npn), "p")
            if ref_p is None:
                continue
            rr_ = [1.0 if a == code else 0.0 for a in arm]
            ref_r = [A.weighted_delta([(si, names[a], ri) for si, a, ri in zip(s, rr, rr_)], nm)["delta"]
                     for rr in red]
            r_obs = A.weighted_delta([(si, names[a], ri) for si, a, ri in zip(s, arm, rr_)], nm)["delta"]
            grid = A.tau_grid("stall_ms", L)
            ref_iv = A.invert(grid, ref_obs, r_obs, ref_null, ref_r, 0.05)
            npr = deltas(np.array(red), np.array(rr_), np.array(s), code)
            ok(ref_iv == invert_np(grid, ref_obs, r_obs, npn, npr, 0.05), "反転の区間")
    # 5b. しおりの格子（0/1 の結果）でも反転が一致する
    for trial in range(15):
        r = random.Random(500 + trial)
        n = r.randrange(30, 80)
        s = [r.randrange(3) for _ in range(n)]
        arm = [r.randrange(3) for _ in range(n)]
        y = [float(r.random() < 0.2) for _ in range(n)]
        red = [[r.randrange(3) for _ in range(n)] for _ in range(199)]
        nm = "invite"
        names = {0: "ask", 1: "invite", 2: "none"}
        obs = A.weighted_delta([(si, names[a_], yi) for si, a_, yi in zip(s, arm, y)], nm)["delta"]
        nul = [A.weighted_delta([(si, names[a_], yi) for si, a_, yi in zip(s, rr, y)], nm)["delta"]
               for rr in red]
        if obs is None or any(x is None for x in nul):
            continue
        rr_ = [1.0 if a_ == 1 else 0.0 for a_ in arm]
        nr = [A.weighted_delta([(si, names[a_], ri) for si, a_, ri in zip(s, rr, rr_)], nm)["delta"]
              for rr in red]
        r_obs = A.weighted_delta([(si, names[a_], ri) for si, a_, ri in zip(s, arm, rr_)], nm)["delta"]
        grid = A.tau_grid("bookmark", L)
        ok(A.invert(grid, obs, r_obs, nul, nr, 0.05) == invert_np(
            grid, obs, r_obs, deltas(np.array(red), np.array(y), np.array(s), 1),
            deltas(np.array(red), np.array(rr_), np.array(s), 1), 0.05), "しおりの反転の区間")
    # 5e. 要約: 区間の無い回は被覆しないと数え、n_K 未満の回は判定不能に当て直す
    runs_ = [{"n_arm": 50, "n_none": 50, "dropped": 0, "truth": 1.0,
              "by_k": {500: {"judge": "判定不能", "p": 0.5, "cover": True, "width": 1.0, "secs": 0}}},
             {"n_arm": 10, "n_none": 50, "dropped": 0, "truth": 1.0,
              "by_k": {500: {"judge": "判定不能", "p": 0.5, "cover": None, "width": None, "secs": 0}}}]
    sm_ = summarize({"cmp": "ask"}, runs_, 500, cfg)
    ok(sm_["by_nk"][0]["cover_all"] == 0.5, "区間の無い回は被覆しない")
    ok(sm_["by_nk"][20]["eligible"] == 1 and sm_["by_nk"][20]["cover_all"] == 1.0, "n_K で当て直す")
    ok(sm_["by_nk"][20]["judge_share"].get("判定不能（機会が n_k 未満）") == 0.5, "n_K 未満は判定不能")
    # 5d. しおりの間はファイルごとに閉じる
    from types import SimpleNamespace
    fake = SimpleNamespace(file_bounds=[(0, 1000), (2000, 3000)],
                           shiori=[(500, True), (2100, True), (2200, False)])
    ok(shiori_spans(fake) == [(500, 1001), (2100, 2201)], "閉じていない on はファイルの終わりで閉じる")
    # 5c. M7 の規則（合成の要約）
    def sm(eligible, share, cover, reps=200):
        return {"reps": reps, "by_nk": {nk: {"eligible": eligible, "judge_share": share,
                                              "cover_all": cover} for nk in NK_CANDIDATES}}
    scs = {"n": {"cmp": "ask", "sharp_null_ask": True, "tau_ms": 0, "theta": 0},
           "b": {"cmp": "ask", "ask_const_ms": 20000, "tau_ms": 0, "theta": 0},
           "i": {"cmp": "invite", "tau_ms": 0, "theta": 0.10}}
    good = {"n": sm(200, {"あり（Δ > 0）": 0.02}, 0.95), "b": sm(200, {"δ より小さい": 0.01}, 0.95),
            "i": sm(200, {"δ より小さい": 0.01}, 0.95)}
    ok(pick_nk(good, scs, cfg)["n_k"] == NK_CANDIDATES[0], "満たせば最小の候補")
    ok(pick_nk({**good, "n": sm(200, {"あり（Δ > 0）": 0.05, "逆向き（Δ < 0）": 0.02}, 0.95)},
               scs, cfg)["n_k"] is None, "鋭い帰無の偽の判定")
    ok(pick_nk({**good, "b": sm(200, {}, 0.90)}, scs, cfg)["n_k"] is None, "被覆")
    ok(pick_nk({**good, "i": sm(200, {"δ より小さい": 0.06}, 0.95)}, scs, cfg)["n_k"] is None,
       "θ ＝ δ の場面にも (iii) を当てる")
    ok(pick_nk({**good, "b": sm(50, {}, 0.95)}, scs, cfg)["n_k"] is None, "使える回が少ないと採らない")
    ok(pick_nk({**good, "n": sm(100, {"あり（Δ > 0）": 0.06}, 0.95)}, scs, cfg)["n_k"] is None,
       "割合は使える回で数え直す（0.06 × 200/100）")
    ok(pick_nk({**good, "b": sm(200, {"δ より小さい": 0.5}, 0.95)},
               {**scs, "b": {**scs["b"], "ask_const_ms": 10000}}, cfg)["n_k"] == NK_CANDIDATES[0],
       "δ 未満の場面には (iii) を当てない")
    ok(pick_nk({**good, "b": sm(200, {"δ より小さい": 0.5}, 0.95)},
               {**scs, "b": {"cmp": "ask", "tau_ms": 30000, "theta": 0}}, cfg)["n_k"]
       == NK_CANDIDATES[0], "v2: τ の場面には (iii) を当てない（τ 30 秒でも）")
    ok(nk_targets({"cmp": "ask", "ask_const_ms": 15000, "tau_ms": 0, "theta": 0}, cfg)["big"],
       "一定の量 ＝ δ にも (iii) を当てる")
    ok(not nk_targets({"cmp": "ask", "ask_const_ms": 20000, "tau_ms": 0, "theta": 0}, cfg)["null"],
       "一定の量の場面は帰無ではない")
    # 5f. 被覆の数え方（v2・判断 7）: 広げた区間で数え、strict も出す
    iv_ = {"lo": 3000.0, "hi": 8000.0, "grid": [-180000.0, 180000.0, 1000.0]}
    ok(covers(iv_, 8500.0) == (False, True), "上端と次の格子点の間は広げた区間で被覆")
    ok(covers(iv_, 2000.0) == (False, True), "下端の隣の格子点ちょうどは被覆")
    ok(covers(iv_, 9000.5) == (False, False), "隣の格子点の外は被覆しない")
    ok(covers(iv_, 5000.0) == (True, True), "内側")
    ok(covers({"lo": None}, 1.0) == (None, None) and covers(iv_, None) == (None, None), "区間か真の差が無い")
    runs_c = [{"n_arm": 50, "n_none": 50, "dropped": 0, "truth": 1.0,
               "by_k": {500: {"judge": "x", "p": 0.5, "cover": True, "cover_strict": False,
                              "width": 1.0, "secs": 0}}}]
    smc = summarize({"cmp": "ask"}, runs_c, 500, cfg)["by_nk"][0]
    ok(smc["cover_all"] == 1.0 and smc["cover_strict_all"] == 0.0, "M7 の (ii) は広げた区間")
    # 6. 模擬 1 人: (b) ≥ (c)・鋭い帰無で真の差 0・決定性
    pool = synth_pool(random.Random(7))
    sc = {"name": "t", "cmp": "ask", "tau_ms": 10000, "p0": 0.05, "theta": 0.10,
          "nday": lambda rr: 6, "days": 56}
    pp = person(pool, sc, random.Random(3), cfg, 56)
    ok((pp["db"] >= 0).all(), "(b) のしおりは (c) 以上")
    p0_ = person(pool, {**sc, "tau_ms": 0}, random.Random(3), cfg, 56)
    ok((p0_["dy"] >= 0).all(), "τ 0 なら代価は負にならない（押下を消すだけ）")
    pp2 = person(pool, sc, random.Random(3), cfg, 56)
    ok(all((pp[k] == pp2[k]).all() for k in ("s", "arm", "y", "bm")), "同じ種で同じ")
    pc = person(pool, {**sc, "ask_const_ms": 20000}, random.Random(3), cfg, 56)
    ok((pc["dy"] == 20000).all(), "一定の量の場面は全機会で差 ＝ D")
    ok(true_delta(pc, 0, pc["dy"]) == 20000, "一定の量の場面の真の差 ＝ D")
    ok(((pc["y"] - pp["y"])[pp["arm"] != 0] == 0).all(), "一定の量は (a) 以外の結果を変えない")
    pz = person(pool, {**sc, "sharp_null_ask": True}, random.Random(3), cfg, 56)
    ok(((pc["y"] - pz["y"])[pp["arm"] == 0] == 20000).all(), "(a) の結果 ＝ (c) の結果 ＋ D")
    pb = person(pool, {**sc, "sharp_null_ask": True, "ask_const_ms": 20000}, random.Random(3), cfg, 56)
    ok(not pb["dy"].any(), "鋭い帰無と一定の量が両方なら鋭い帰無")
    # 6b. 引き直し: 候補は先頭を共有し、基準は別の乱数列（判断 8）
    rd = redraws(random.Random(5), 40, (500, 1000, K_REF))
    ok(rd[500].shape == (500, 40) and (rd[1000][:500] == rd[500]).all(), "候補の K は先頭を共有")
    ok(rd[K_REF].shape == (K_REF, 40) and not (rd[K_REF][:1000] == rd[1000]).all(), "基準は別の乱数列")
    rd2 = redraws(random.Random(5), 40, (500, 1000))
    ok((rd2[1000] == rd[1000]).all(), "基準の有無で候補の乱数は変わらない")
    pn = person(pool, {**sc, "sharp_null_ask": True, "theta": 0.0}, random.Random(3), cfg, 56)
    ok(not pn["dy"].any() and not pn["db"].any(), "鋭い帰無は差 0")
    ok(set(np.unique(pp["s"]).tolist()) == {0, 1, 2}, "56 日は 3 つの層")
    # 7. 小さな模擬: 鋭い帰無の偽の判定が少なく、τ 30 秒では「あり」が多い・被覆
    def mini(sc_, reps=60):
        res = [run_one((pool, cfg, sc_, r, 1, (499,))) for r in range(reps)]
        js = [r["by_k"][499]["judge"] for r in res]
        cov = [r["by_k"][499]["cover"] for r in res if r["by_k"][499]["cover"] is not None]
        return js, cov
    base = {"cmp": "ask", "p0": 0.05, "theta": 0.0, "nd": 6.3, "days": 56}
    js, cov = mini({**base, "name": "null", "sharp_null_ask": True, "tau_ms": 0})
    ok(sum(j.startswith("あり") or j.startswith("逆向き") for j in js) <= 8, "鋭い帰無の偽の判定")
    ok(sum(cov) / len(cov) >= 0.85, "鋭い帰無の被覆")
    js, cov = mini({**base, "name": "big", "tau_ms": 30000})
    ok(sum(j.startswith("あり") for j in js) >= 40, "τ 30 秒で代価あり")
    ok(sum(cov) / len(cov) >= 0.80, "τ 30 秒の被覆（効果が一定でなくても）")
    js, cov = mini({**base, "name": "const", "tau_ms": 0, "ask_const_ms": 20000})
    ok(sum(j.startswith("あり") for j in js) >= 55, "一定の量 20 秒で代価あり")
    ok(sum(j == "δ より小さい" for j in js) == 0, "一定の量 20 秒で「δ より小さい」は出ない")
    ok(sum(cov) / len(cov) >= 0.90, "一定の量の被覆（広げた区間）")
    # v2 の場面の格子: 一定の量の場面が期間ごと・機会の数ごとにあり、K の候補と基準
    scs_all = scenarios([20] * 7, False)
    ok(sum(1 for x in scs_all if x.get("ask_const_ms") == 20000) == len(PERIODS) + len(POISSON_MEANS),
       "一定の量の場面は 4 期間 ＋ Poisson 3 つ")
    ok(KS == (500, 1000, 2000, 5000) and K_REF == 10000, "K の候補と基準（v2）")
    js, _ = mini({"cmp": "invite", "name": "inv", "tau_ms": 0, "p0": 0.05, "theta": 0.0,
                  "nd": 6.3, "days": 56})
    ok(sum(j.startswith("あり") or j.startswith("逆向き") for j in js) <= 8, "誘いの帰無")
    print(f"selftest OK ({checks} checks)")


def time_only() -> None:
    """合成の窓の元（記録を読まない）で、K ごとの 1 回の解析の秒数と場面の数から、全体の時間の目安を出す。"""
    cfg = {**load_cfg(), "delta_k1_ms": 15000, "delta_k2": 0.10}
    pool = synth_pool(random.Random(7), 60)
    sc = {"name": "time", "cmp": "ask", "tau_ms": 15000, "p0": 0.05, "theta": 0.0, "nd": 6.3,
          "days": 56}
    secs = {k: [] for k in (*KS, K_REF)}
    t0 = time.perf_counter()
    for r in range(5):
        res = run_one((pool, cfg, sc, r, 1, (*KS, K_REF)))
        for k in secs:
            secs[k].append(res["by_k"][k]["secs"])
    wall = (time.perf_counter() - t0) / 5
    n_sc = len(scenarios([6] * 7, False))
    print(json.dumps({"secs_per_analysis": {k: sum(v) / len(v) for k, v in secs.items()},
                      "secs_per_rep_all_k": wall, "scenarios": n_sc, "reps": REPS,
                      "cpu_hours_upper": wall * n_sc * REPS / 3600, "cpus": os.cpu_count()},
                     ensure_ascii=False))


def main(argv: list[str]) -> int:
    if argv[:1] == ["--selftest"]:
        selftest()
    elif argv[:1] == ["--extract"] and len(argv) == 3:
        cfg = load_cfg()
        pool = extract(argv[1], cfg)
        fd = os.open(argv[2], os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(pool, fh)
        os.chmod(argv[2], 0o600)
        print(json.dumps(pool["summary"], ensure_ascii=False))
    elif argv[:1] == ["--run"] and len(argv) == 4:
        run(argv[1], argv[2], argv[3])
    elif argv[:1] == ["--time"]:
        time_only()
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
