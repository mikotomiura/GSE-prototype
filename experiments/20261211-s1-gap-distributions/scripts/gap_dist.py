"""段 1 の §6 の B の行の材料（conditions.md G1〜G7）。標準ライブラリだけ。

使い方: python3 -I gap_dist.py RECORDS_DIR OUT_JSON
    python3 -I gap_dist.py --selftest
出力は集計だけ（ファイル名・日付・時刻・本ごとの値を入れない・G7）。
"""
import bisect
import glob
import json
import math
import os
import re
import statistics
import sys

HOLE_GAP_MS = 2000
WARMUP_MS = 31000
AWAY_IDLE_MS = 180000
GRID_MS = 60000
POST_MS = 2000
SINCE_CAP_MS = 600000
MIN_SESSION_START = 1790812800000  # 2026-10-01T00:00:00Z
SET_B = {"alphabetic", "numeric", "punctuation", "sentence_punctuation",
         "space", "enter", "tab", "backspace", "delete"}
LS_MIN = [1, 2, 3, 4, 5]
GS_S = [2, 3, 5, 10, 20]
GAP_THRESH_S = [1, 2, 3, 5, 10, 20, 30, 60]
GAP_Q = [0.5, 0.75, 0.9, 0.95, 0.99, 0.995, 0.999]
WIN_Q = [0.1, 0.25, 0.5, 0.75, 0.9]
SINCE_THRESH_S = [5, 10, 30, 60, 120, 300]
TYPE_RE = re.compile(r'"type":"([a-z0-9_]+)"')
KEEP = {"meta", "feat", "key", "pointer_bin", "focus_transition", "realtime_label",
        "day_question", "shiori_memo", "mirror_trial", "shiori", "probe_arm"}


def vtuple(v):
    return tuple(int(x) for x in v.split("."))


def q_nr(sorted_vals, q):
    n = len(sorted_vals)
    if n == 0:
        return None
    idx = min(max(math.ceil(q * n), 1), n) - 1
    return sorted_vals[idx]


def observed_intervals(ts):
    if not ts:
        return []
    s = sorted(set(ts))
    out, start, prev = [], s[0], s[0]
    for t in s[1:]:
        if t - prev > HOLE_GAP_MS:
            out.append((start, prev))
            start = t
        prev = t
    out.append((start, prev))
    return out


def merge(iv):
    iv = sorted(iv)
    out = []
    for a, b in iv:
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def in_any(iv_starts, iv, t):
    """iv は merge 済み。閉区間 [a, b] に t が入るか。"""
    i = bisect.bisect_right(iv_starts, t) - 1
    return i >= 0 and iv[i][0] <= t <= iv[i][1]


def interval_of(obs_starts, obs, t):
    i = bisect.bisect_right(obs_starts, t) - 1
    if i >= 0 and obs[i][0] <= t <= obs[i][1]:
        return obs[i]
    return None


def stop_total(presses, T, L, g):
    """presses は昇順。窓 [T, T+L) の端も間隔の端に数え、g 以上の間隔の和（G5）。"""
    lo = bisect.bisect_left(presses, T)
    hi = bisect.bisect_left(presses, T + L)
    pts = [T] + presses[lo:hi] + [T + L]
    s = 0
    for a, b in zip(pts, pts[1:]):
        if b - a >= g:
            s += b - a
    first = presses[lo] - T if lo < hi else L
    return s, first


def last_before(sorted_ts, T):
    i = bisect.bisect_left(sorted_ts, T) - 1  # T より前（T ちょうどは含めない）
    return sorted_ts[i] if i >= 0 else None


def load(path):
    d = {"meta": None, "feat": [], "press_all": [], "press_b": [], "act": [], "focus": [],
         "op": [], "shiori": [], "arms": []}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = TYPE_RE.search(line)
            if not m or m.group(1) not in KEEP:
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            ty = r.get("type")
            if ty == "meta":
                if d["meta"] is None:
                    d["meta"] = r
            elif ty == "feat":
                d["feat"].append(r["t"])
            elif ty == "key":
                if r.get("press"):
                    d["press_all"].append(r["t"])
                    d["act"].append(r["t"])
                    if r.get("category") in SET_B:
                        d["press_b"].append(r["t"])
            elif ty == "pointer_bin":
                d["act"].append(r["t"])
            elif ty == "focus_transition":
                d["focus"].append(r["t"])
                d["act"].append(r["t"])
            elif ty == "realtime_label":
                end = r.get("analysis_window_end_ms")
                ts = r.get("ts")
                if isinstance(end, int) and isinstance(ts, int):
                    d["op"].append((end + 1000, ts + POST_MS))
            elif ty == "day_question":
                if isinstance(r.get("shown_ts"), int):
                    d["op"].append((r["shown_ts"], r["t"] + POST_MS))
            elif ty == "shiori_memo":
                if isinstance(r.get("open_ts"), int):
                    d["op"].append((r["open_ts"], r["t"] + POST_MS))
            elif ty == "mirror_trial":
                if isinstance(r.get("trial_t0"), int):
                    d["op"].append((r["trial_t0"], r["t"] + POST_MS))
            elif ty == "shiori":
                d["shiori"].append((r["t"], bool(r.get("on"))))
            elif ty == "probe_arm":
                d["arms"].append(r)
    return d


def prepare(d):
    for k in ("feat", "press_all", "press_b", "act", "focus"):
        d[k].sort()
    d["op"] = merge(d["op"])
    d["op_starts"] = [a for a, _ in d["op"]]
    # しおりの間（on〜off。off が無ければ記録の終わりまで）
    iv, on_at = [], None
    end = d["feat"][-1] if d["feat"] else 0
    for t, on in sorted(d["shiori"]):
        if on and on_at is None:
            on_at = t
        elif not on and on_at is not None:
            iv.append((on_at, t))
            on_at = None
    if on_at is not None:
        iv.append((on_at, end))
    d["shiori_iv"] = merge(iv)
    d["shiori_starts"] = [a for a, _ in d["shiori_iv"]]
    d["obs"] = observed_intervals(d["feat"])
    d["obs_starts"] = [a for a, _ in d["obs"]]

    def work(ps):
        return [p for p in ps if not in_any(d["op_starts"], d["op"], p)]
    d["work"] = {"A": work(d["press_all"]), "B": work(d["press_b"])}


def eligible(d, T):
    ss = d["meta"]["session_start"]
    if T < ss + WARMUP_MS:
        return None
    iv = interval_of(d["obs_starts"], d["obs"], T)
    if iv is None:
        return None
    la = last_before(d["press_all"], T + 1)  # (T−away, T]・押下だけ（条件 G4 の 3'）
    if la is None or T - la >= AWAY_IDLE_MS:
        return None
    if in_any(d["shiori_starts"], d["shiori_iv"], T) or in_any(d["op_starts"], d["op"], T):
        return None
    return iv


def gap_stats(work):
    gaps = []
    for ps, obs in work:
        obs_starts = [a for a, _ in obs]
        for a, b in zip(ps, ps[1:]):
            ia = interval_of(obs_starts, obs, a)
            if ia is not None and ia[0] <= b <= ia[1]:
                gaps.append(b - a)
    gaps.sort()
    tot = sum(gaps) or 1
    return {
        "n": len(gaps),
        "quantiles_ms": {str(q): q_nr(gaps, q) for q in GAP_Q},
        "ge": {str(g): {"n": sum(1 for x in gaps if x >= g * 1000),
                        "share_of_time": round(sum(x for x in gaps if x >= g * 1000) / tot, 4)}
               for g in GAP_THRESH_S},
    }


def summarize(vals_by_day):
    allv = sorted(v for vs in vals_by_day for v in vs)
    if not allv:
        return {"n": 0}
    n = len(allv)
    sd = statistics.pstdev(allv) if n > 1 else 0.0
    day_means = [statistics.fmean(vs) for vs in vals_by_day if len(vs) >= 10]
    return {
        "n": n,
        "mean": round(statistics.fmean(allv), 1),
        "sd": round(sd, 1),
        "quantiles": {str(q): q_nr(allv, q) for q in WIN_Q},
        "days_with_10plus": len(day_means),
        "sd_of_day_means": round(statistics.pstdev(day_means), 1) if len(day_means) > 1 else None,
        "mde_guide_100_each": round(2.8 * sd * math.sqrt(2 / 100), 1),
    }


def since_summary(vals):
    v = sorted(vals)
    if not v:
        return {"n": 0}
    return {"n": len(v),
            "quantiles_ms": {str(q): q_nr(v, q) for q in WIN_Q},
            "share_le": {str(s): round(sum(1 for x in v if x <= s * 1000) / len(v), 3)
                         for s in SINCE_THRESH_S}}


def window_block(ds, times_fn):
    """ds: 記録の list。times_fn(d) -> 窓の原点 T の list（条件 1〜4 は呼び出し側）。"""
    out = {}
    for L_min in LS_MIN:
        L = L_min * 60000
        fit_fail, fit_ok = 0, 0
        S = {(s, g): [] for s in "AB" for g in GS_S}
        F = {s: [] for s in "AB"}
        for d in ds:
            day_S = {k: [] for k in S}
            day_F = {s: [] for s in "AB"}
            for T, iv in times_fn(d):
                if T + L > iv[1]:
                    fit_fail += 1
                    continue
                fit_ok += 1
                for s in "AB":
                    w = d["work"][s]
                    for g in GS_S:
                        st, first = stop_total(w, T, L, g * 1000)
                        day_S[(s, g)].append(st)
                    day_F[s].append(first)
            for k in S:
                S[k].append(day_S[k])
            for s in "AB":
                F[s].append(day_F[s])
        blk = {"eligible": fit_ok + fit_fail,
               "window_not_in_one_interval_share": round(fit_fail / max(1, fit_ok + fit_fail), 4)}
        for s in "AB":
            for g in GS_S:
                summ = summarize(S[(s, g)])
                allv = [v for vs in S[(s, g)] for v in vs]
                if allv:
                    summ["share_zero"] = round(sum(1 for v in allv if v == 0) / len(allv), 3)
                    summ["share_full"] = round(sum(1 for v in allv if v >= L) / len(allv), 3)
                blk[f"stop_{s}_g{g}s"] = summ
            blk[f"first_press_{s}"] = summarize(F[s])
        out[f"L{L_min}min"] = blk
    return out


def grid_times(d):
    ss = d["meta"]["session_start"]
    if not d["feat"]:
        return []
    out = []
    T = ss + GRID_MS
    while T <= d["feat"][-1]:
        iv = eligible(d, T)
        if iv is not None:
            out.append((T, iv))
        T += GRID_MS
    return out


def arm_times(d, arm=None):
    out = []
    for r in d["arms"]:
        if r.get("stratum") != "random":
            continue
        if arm is not None and r.get("arm") != arm:
            continue
        T = r.get("scheduled_ts")
        if not isinstance(T, int):
            continue
        iv = interval_of(d["obs_starts"], d["obs"], T)
        if iv is not None:
            out.append((T, iv))
    return out


def since_block(ds, times_fn):
    sp, sf = [], []
    for d in ds:
        has_focus = bool(d["focus"])
        for T, _ in times_fn(d):
            lp = last_before(d["press_all"], T)
            sp.append(min(SINCE_CAP_MS, T - lp) if lp is not None else SINCE_CAP_MS)
            if has_focus:
                lf = last_before(d["focus"], T)
                sf.append(min(SINCE_CAP_MS, T - lf) if lf is not None else SINCE_CAP_MS)
    return {"since_press": since_summary(sp), "since_focus": since_summary(sf),
            "files_without_focus_rows": sum(1 for d in ds if not d["focus"])}


def recorded_since(ds):
    sp, sf = [], []
    for d in ds:
        for r in d["arms"]:
            if r.get("stratum") != "random":
                continue
            x = r.get("since_press_ms")
            sp.append(x if isinstance(x, int) else SINCE_CAP_MS)
            y = r.get("since_focus_ms")
            sf.append(y if isinstance(y, int) else SINCE_CAP_MS)
    return {"since_press": since_summary(sp), "since_focus": since_summary(sf)}


def cohort(ds):
    return {
        "files": len(ds),
        "observed_hours": round(sum(b - a for d in ds for a, b in d["obs"]) / 3.6e6, 1),
        "work_presses": {s: sum(len(d["work"][s]) for d in ds) for s in "AB"},
        "gaps": {s: gap_stats([(d["work"][s], d["obs"]) for d in ds]) for s in "AB"},
        "grid": {"n_eligible_T": sum(len(grid_times(d)) for d in ds),
                 "windows": window_block(ds, grid_times),
                 "since": since_block(ds, grid_times)},
    }


def run(records_dir, out_json):
    past, new = [], []
    skipped = {"clock": 0, "no_meta": 0, "other_version": 0}
    for p in sorted(glob.glob(os.path.join(records_dir, "gse_o1_*.ndjson"))):
        d = load(p)
        m = d["meta"]
        if m is None or not isinstance(m.get("session_start"), int):
            skipped["no_meta"] += 1
            continue
        if m["session_start"] < MIN_SESSION_START:
            skipped["clock"] += 1
            continue
        v = vtuple(m.get("app_version", "0.0.0"))
        prepare(d)
        for k in ("press_b", "shiori"):
            d.pop(k, None)
        if (0, 1, 40) <= v <= (0, 1, 49):
            past.append(d)
        elif v >= (0, 1, 54):
            new.append(d)
        else:
            skipped["other_version"] += 1
    res = {"conditions": "conditions.md (fixed 2026-12-11)", "skipped_files": skipped,
           "past": cohort(past), "new": cohort(new)}
    res["new"]["arm_none"] = {
        "n_opportunities": sum(len(arm_times(d, "none")) for d in new),
        "windows": window_block(new, lambda d: arm_times(d, "none")),
    }
    res["new"]["recorded_since_random_all_arms"] = recorded_since(new)
    res["new"]["n_random_opportunities_all_arms"] = sum(len(arm_times(d)) for d in new)
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1)


def selftest():
    # 窓の端も間隔の端: 窓 [0, 10000)・押下 3000, 4000・g = 2000 → 3000 + 6000 = 9000
    assert stop_total([3000, 4000], 0, 10000, 2000) == (9000, 3000)
    # 押下なし → 全長・最初の押下は L
    assert stop_total([], 0, 10000, 2000) == (10000, 10000)
    # 窓の外の押下は使わない（はみ出す分は切る）
    assert stop_total([-5000, 15000], 0, 10000, 2000) == (10000, 10000)
    # g 未満の間隔は数えない
    assert stop_total([1000, 2000, 9500], 0, 10000, 2000) == (7500, 1000)
    assert observed_intervals([0, 1000, 2000, 5000, 6000]) == [(0, 2000), (5000, 6000)]
    assert q_nr([1, 2, 3, 4], 0.5) == 2 and q_nr([1, 2, 3, 4], 0.99) == 4
    assert last_before([1, 5, 9], 5) == 1 and last_before([1, 5, 9], 1) is None
    assert merge([(5, 8), (0, 2), (1, 3)]) == [(0, 3), (5, 8)]
    print("selftest: ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    else:
        run(sys.argv[1], sys.argv[2])
