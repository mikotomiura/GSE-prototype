"""手跡の後期の記述（S1-F3・F9・F11・判断 55・67）と、標本の構成（S1-E1）・層化の記述（S1-C4）。どれも判定に使わない。"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import judge as jg  # noqa: E402
import records as rc  # noqa: E402

MUTATE = os.environ.get("S1_ANALYSIS_MUTATE") or None
F9_GAP = 0.20


def arm(P, d):
    """'early' / 'late_first' / 'on' / 'off' / None（窓の外・割付の行が無い後期の日）。"""
    if d < P["first"] or d - P["first"] >= rc.WINDOW_DAYS:
        return None
    if P["late_start"] is None or d < P["late_start"]:
        return "early"
    a = P["hm"].get(d, (None, None))[1]
    return a if a in ("late_first", "on", "off") else None


def obs_hours(P):
    oh = {}
    for a, b in P["obs"]:
        t = a
        while t < b:
            d = rc.local_day(t, P["off"])
            nxt = (d + 1) * rc.DAY_SECS * 1000 - P["off"] * 1000 + rc.DAY_CUTOFF_HOUR * 3_600_000
            e = min(b, nxt)
            oh[d] = oh.get(d, 0.0) + (e - t) / 3_600_000
            t = e
    return oh


def day_values(P, bundle="E1", exclude_days=()):
    """日ごとの (a) 動機づけ（当日の回答）・(b) C0 の対数の率・(c) 詰まりの (数, 回答の数)・問いの密度。"""
    oh = obs_hours(P)
    mot = {}
    for q in P["day_q"]:
        if q["answered"] and not q["delayed"] and rc._int(q["motivation"]):
            d = q["target_day"] if rc._int(q["target_day"]) else rc.local_day(q["t"], P["off"])
            mot[d] = q["motivation"]
    cnt = {}
    for s in P["stalls"][bundle]["C0"]:
        cnt[s["day"]] = cnt.get(s["day"], 0) + 1
    st = {}
    nprobe = {}
    for x in P["answers"]:
        nprobe[x["day"]] = nprobe.get(x["day"], 0) + 1
        if x["stratum"] != "random" or x["crossday"] or x["unobserved"] or not x["in_C0"]:
            continue
        if x["status"] != "answered" or not rc._int(x["lat"]) or x["lat"] > rc.LATENCY_CAP_MS:
            continue
        c = jg.stuck_class(x["cat"], x["q1"], x["q2"])
        if c in (0, 1):
            k, n = st.get(x["day"], (0, 0))
            st[x["day"]] = (k + c, n + 1)
    days = {}
    for d in set(oh) | set(mot):
        if arm(P, d) is None or d in exclude_days:
            continue
        v = {"arm": arm(P, d), "mot": mot.get(d)}
        h = oh.get(d, 0.0)
        v["rate"] = math.log((cnt.get(d, 0) + 0.5) / h) if h >= 1 else None
        v["stuck"] = st.get(d, (0, 0))
        v["density"] = (nprobe.get(d, 0) / h) if h > 0 else None
        days[d] = v
    return days


def _mean_ci(vals, rng):
    v = np.array([x for x in vals if x is not None], float)
    if len(v) == 0:
        return {"mean": None, "lo": None, "hi": None, "days": 0}
    m = float(v.mean())
    if len(v) < 2:
        return {"mean": m, "lo": None, "hi": None, "days": len(v)}
    W = rng.multinomial(len(v), np.full(len(v), 1 / len(v)), size=jg.R).astype(float)
    bs = (W @ v) / len(v)
    sd = float(bs.std(ddof=1))
    return {"mean": m, "lo": m - jg.Z * sd, "hi": m + jg.Z * sd, "days": len(v)}


def _diff(on, off, rng, ratio=False):
    """on − off と、腕ごとに日を引く再標本 500 回の正規近似の区間。ratio: (数, 回答の数) の和の割合の差。"""
    if ratio:
        on = [x for x in on if x[1] > 0]
        off = [x for x in off if x[1] > 0]
    else:
        on = [x for x in on if x is not None]
        off = [x for x in off if x is not None]
    out = {"days_on": len(on), "days_off": len(off), "est": None, "lo": None, "hi": None}
    if not on or not off:
        return out

    def stat(a):
        a = np.array(a, float)
        return a[:, 0].sum() / a[:, 1].sum() if ratio else a.mean()
    out["est"] = float(stat(on) - stat(off))
    if len(on) < 2 or len(off) < 2:
        return out
    A, B = np.array(on, float), np.array(off, float)
    Wa = rng.multinomial(len(on), np.full(len(on), 1 / len(on)), size=jg.R).astype(float)
    Wb = rng.multinomial(len(off), np.full(len(off), 1 / len(off)), size=jg.R).astype(float)
    if ratio:
        da, db = Wa @ A[:, 1], Wb @ B[:, 1]
        ok = (da > 0) & (db > 0)
        d = (Wa @ A[:, 0])[ok] / da[ok] - (Wb @ B[:, 0])[ok] / db[ok]
    else:
        d = (Wa @ A) / len(on) - (Wb @ B) / len(off)
    sd = float(np.std(d, ddof=1))
    out.update(lo=out["est"] - jg.Z * sd, hi=out["est"] + jg.Z * sd)
    return out


def _ols_on(days, key, rng, ratio=False):
    """密度で調整した副: 値 ~ 1 + on + 密度 の on の係数（(c) は回答の数で重み）。区間は腕ごとに日を引く。"""
    rows = [v for v in days.values() if v["arm"] in ("on", "off") and v["density"] is not None
            and (v[key][1] > 0 if ratio else v[key] is not None)]
    on = [v for v in rows if v["arm"] == "on"]
    off = [v for v in rows if v["arm"] == "off"]
    if len(on) < 2 or len(off) < 2:
        return {"coef_on": None, "days_on": len(on), "days_off": len(off)}

    def fit(sel):
        X = np.array([[1.0, 1.0 if v["arm"] == "on" else 0.0, v["density"]] for v in sel])
        if ratio:
            y = np.array([v[key][0] / v[key][1] for v in sel])
            w = np.array([v[key][1] for v in sel], float)
        else:
            y = np.array([v[key] for v in sel], float)
            w = np.ones(len(sel))
        Xw = X * np.sqrt(w)[:, None]
        b, *_ = np.linalg.lstsq(Xw, y * np.sqrt(w), rcond=None)
        return float(b[1])
    est = fit(rows)
    bs = []
    for _ in range(jg.R):
        sel = [on[i] for i in rng.integers(0, len(on), len(on))] + [off[i] for i in rng.integers(0, len(off), len(off))]
        bs.append(fit(sel))
    sd = float(np.std(bs, ddof=1))
    return {"coef_on": est, "lo": est - jg.Z * sd, "hi": est + jg.Z * sd, "days_on": len(on), "days_off": len(off)}


def f3(P, rng_for, seed, exclude_days=()):
    days = day_values(P, exclude_days=exclude_days)
    by = {a: [v for v in days.values() if v["arm"] == a] for a in ("early", "late_first", "on", "off")}
    out = {}
    for key, ratio in (("mot", False), ("rate", False), ("stuck", True)):
        out[key] = {
            "on_minus_off": _diff([v[key] for v in by["on"]], [v[key] for v in by["off"]],
                                  rng_for(seed, "f3", P["id"], key, len(exclude_days)), ratio),
            "density_adjusted": _ols_on(days, key, rng_for(seed, "f3d", P["id"], key, len(exclude_days)), ratio),
            "late_first": [v[key] for v in by["late_first"]] if not ratio else
            [list(v[key]) for v in by["late_first"]],
        }
        if not ratio:
            out[key]["early"] = _mean_ci([v[key] for v in by["early"]], rng_for(seed, "f3e", P["id"], key))
    # 持ち越し（判断 55）: 前日の割付（初日はあり）で後期の日を分ける
    carry = {}
    for d, v in days.items():
        if v["arm"] not in ("on", "off"):
            continue
        prev = arm(P, d - 1)
        prev = "on" if prev in ("on", "late_first") else prev
        if prev not in ("on", "off"):
            continue
        carry.setdefault(prev, {"on": [], "off": []})[v["arm"]].append(v)
    out["carryover"] = {}
    for prev, g in carry.items():
        out["carryover"]["prev_" + prev] = {
            key: _diff([v[key] for v in g["on"]], [v[key] for v in g["off"]],
                       rng_for(seed, "f3c", P["id"], prev, key), key == "stuck")
            for key in ("mot", "rate", "stuck")}
    return out


def f9(P, rng_for, seed):
    """S1-F9（判断 67）: 回答率・弱める注記・回答の後の作業が多い日を除いた感度・遅れた回答。"""
    asked, same, delayed = {}, {}, {}
    for q in P["day_q"]:
        d = q["target_day"] if rc._int(q["target_day"]) else rc.local_day(q["t"], P["off"])
        if q["delayed"]:
            if q["answered"]:
                delayed[d] = q["motivation"]
            continue
        asked[d] = True
        if q["answered"]:
            same[d] = q["t"]
    rate = {}
    for a in ("early", "late_first", "on", "off"):
        ds = [d for d in asked if arm(P, d) == a]
        rate[a] = {"asked_days": len(ds), "answered_same_day": sum(1 for d in ds if d in same),
                   "rate": (sum(1 for d in ds if d in same) / len(ds)) if ds else None,
                   "delayed_answers": sum(1 for d in delayed if arm(P, d) == a)}
    flag = (rate["on"]["rate"] is not None and rate["off"]["rate"] is not None
            and abs(rate["on"]["rate"] - rate["off"]["rate"]) >= F9_GAP)

    def after_presses(d):
        t = same[d]
        end = (d + 1) * rc.DAY_SECS * 1000 - P["off"] * 1000 + rc.DAY_CUTOFF_HOUR * 3_600_000
        ts = P["day_ops"].get(d, [])
        return sum(1 for x in ts if t <= x < end)
    early_counts = sorted(after_presses(d) for d in same if arm(P, d) == "early")
    if early_counts:
        m = len(early_counts) // 2
        med = early_counts[m] if len(early_counts) % 2 else (early_counts[m - 1] + early_counts[m]) / 2
        busy = {d for d in same if arm(P, d) in ("on", "off", "late_first") and after_presses(d) > med}
    else:
        med, busy = None, set()
    sens = f3(P, rng_for, seed, exclude_days=busy)["mot"]["on_minus_off"]
    dl = {a: _mean_ci([v for d, v in delayed.items() if arm(P, d) == a], rng_for(seed, "f9d", P["id"], a))
          for a in ("early", "on", "off")}
    return {"response": rate, "weaken_flag": flag, "after_answer_median_early": med, "busy_days_excluded": len(busy),
            "mot_on_minus_off_without_busy": sens, "delayed_mean": dl}


def f11(P, rng_for, seed):
    days = day_values(P)
    return {a: _mean_ci([v["mot"] for v in days.values() if v["arm"] == a], rng_for(seed, "f11", P["id"], a))
            for a in ("early", "late_first", "on", "off")}


def e1_composition(people):
    """S1-E1: 人数・人ごとの日数・申告の件数・停滞のエピソードの件数（E1・E2）を四分位で（端の値を出さない）。"""
    def q(v):
        v = sorted(v)
        if not v:
            return None
        return [v[max(1, min(len(v), math.ceil(p * len(v)))) - 1] for p in (0.25, 0.5, 0.75)]
    obs = []
    ans = []
    e1 = []
    e2 = []
    for P in people:
        od = {x["day"] for x in P["answers"] if x["stratum"] == "random" and x["status"] == "answered"
              and rc._int(x["lat"]) and x["lat"] <= rc.LATENCY_CAP_MS and arm(P, x["day"]) is not None}
        obs.append(len(od))
        ans.append(sum(1 for x in P["answers"] if x["stratum"] == "random" and x["status"] == "answered"
                       and arm(P, x["day"]) is not None))
        e1.append(sum(1 for s in P["stalls"]["E1"]["C0"] if arm(P, s["day"]) is not None))
        e2.append(sum(1 for s in P["stalls"]["E2"]["C0"] if arm(P, s["day"]) is not None))
    return {"people": len(people), "observed_days_q": q(obs), "random_answers_q": q(ans),
            "C0_episodes_E1_q": q(e1), "C0_episodes_E2_q": q(e2),
            "bundling": "E1 連結（持続した再開か観測区間の終わりで閉じる・判断 68）・E2 は検出列の onset"}


def c4(P):
    """S1-C4: 層化の層ごとの H1・H2 と同じ割合（前期・判定に使わない・無作為の枠と合わせない）。"""
    out = {}
    for st in ("random", "low_operation_end", "resumption"):
        o = {}
        for k in ("C0", "C1", "C2"):
            s = t = 0
            for x in P["answers"]:
                if x["stratum"] != st or x["crossday"] or x["unobserved"] or not x["in_" + k]:
                    continue
                if arm(P, x["day"]) != "early" or x["status"] != "answered" or not rc._int(x["lat"]) \
                        or x["lat"] > rc.LATENCY_CAP_MS:
                    continue
                c = jg.stuck_class(x["cat"], x["q1"], x["q2"])
                if c in (0, 1):
                    s += c
                    t += 1
            o[k] = {"stuck": s, "n": t, "share": (s / t) if t else None}
        out[st] = o
    return out
