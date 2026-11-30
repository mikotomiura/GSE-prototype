"""段 1 の記録を読み、申告ごとの表と日ごとの表を作る（事前登録の S1-A1〜A7・S1-B1〜B3・S1-D1・S1-F）。

記録の本文を読まない: key 行は時刻・press・category だけ、ほかの行は数え方に要る欄だけを取る。
手応えのカード（ADR-058・判断 72）: 答えは `progress_label` の `progress`（4 値）で、probe_id で問いにつなぐ。
`progress_label` の無い古い記録（7 択・6 択の `activity_label` の answered）は読めるまま残すが、陽性の判定には使わず、
旧い計器（status = "old_instrument"）として区別して数える。
出力の表は記録の外（呼び出し側）で集計だけにしてから書き出す。表そのものを repo に置かない。
"""
import bisect
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "../../20261102-stall-decomposition/o1"))
import episodes as ep  # noqa: E402
import judge as jg  # noqa: E402

MUTATE = os.environ.get("S1_ANALYSIS_MUTATE") or None

DAY_CUTOFF_HOUR = 4          # eh3::DAY_CUTOFF_HOUR（S1-D1）
DAY_SECS = 86_400
LATENCY_CAP_MS = 600_000     # S1-A4（判断 19）
LAT_SENS_MS = (120_000, 30_000)   # S1-A4 の感度（2 分・判断 19 / 30 秒・判断 59）
STRATA = ("random", "low_operation_end", "resumption")
WINDOW_DAYS = 56             # S1-G2
TEXT_RHYTHM = ("alphabetic", "numeric", "punctuation", "sentence_punctuation", "space", "enter", "tab", "backspace")
BOUNDARY = ("space", "enter", "sentence_punctuation")


CLOCK_YEAR_RANGE = (2020, 2040)   # 終了判定の K1′ と同じ: 時計の狂った起動で始まった記録は名前で除く


def clock_excluded(name):
    """記録の名前（gse_<mode>_YYYYMMDD_HHMMSS.ndjson）の年が範囲の外なら True。"""
    import re
    m = re.search(r"_(\d{4})\d{4}_\d{6}", name)
    return bool(m) and not (CLOCK_YEAR_RANGE[0] <= int(m.group(1)) <= CLOCK_YEAR_RANGE[1])


def select_paths(records_dir, manifest=None):
    """記録の写しの一覧。manifest（prepare_records.py の対応表）があれば元の名前で時計の狂った記録を除く。
    戻り値 (paths, 除いた数)。"""
    paths = sorted(os.path.join(records_dir, n) for n in os.listdir(records_dir) if n.endswith(".ndjson"))
    if manifest is None:
        keep = [p for p in paths if not clock_excluded(os.path.basename(p))]
    else:
        names = {os.path.basename(r["copy"]): r["name"] for r in json.load(open(manifest))["records"]}
        keep = [p for p in paths if not clock_excluded(names.get(os.path.basename(p), ""))]
    return keep, len(paths) - len(keep)


def local_day(t_ms, off):
    cut = 0 if MUTATE == "cutoff0" else DAY_CUTOFF_HOUR
    return (t_ms // 1000 + off - cut * 3600) // DAY_SECS


def _int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def read_rows(path):
    """数え方に要る行だけ。知らない値は止める（黙って数えない側に倒さない）。"""
    r = {"session_start": None, "s1_mode": None, "probes": {}, "labels": {}, "prog": {}, "rt": {}, "suppressed": 0,
         "feat": [], "day_q": [], "hm": {}, "late_starts": set(), "debug": set()}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            o = json.loads(line)
            ty = o.get("type")
            if ty == "meta" and r["session_start"] is None and "session_start" in o:
                r["session_start"] = o["session_start"]
                r["s1_mode"] = o.get("s1_mode")
            elif ty == "probe_assignment":
                st = o.get("stratum")
                if st is None:
                    continue
                if st not in STRATA:
                    raise ValueError("知らない stratum")
                if o.get("debug") is True:
                    r["debug"].add(o.get("probe_id"))
                r["probes"][o["probe_id"]] = {"stratum": st, "scheduled": o["scheduled_ts"],
                                              "debug": o.get("debug") is True}
            elif ty == "activity_label":
                pid = o.get("probe_id")
                if pid in r["labels"]:
                    raise ValueError("同じ問いの回答の行が 2 つある")
                a, b = o["recall_window_start_ms"], o["recall_window_end_ms"]
                if not (_int(a) and _int(b)) or a >= b:
                    raise ValueError("回答の窓が壊れている")
                if _int(o.get("latency_ms")) and o["latency_ms"] < 0:
                    raise ValueError("回答の遅れが負")   # 終了判定（stoprule.py）とそろえる
                cat = o.get("category")
                if o.get("answered") is True and cat not in jg.CATEGORIES:
                    raise ValueError("知らない回答の類")
                r["labels"][pid] = {"cat": cat, "answered": o.get("answered") is True, "a": a, "b": b,
                                    "lat": o.get("latency_ms"), "debug": o.get("debug") is True}
            elif ty == "progress_label":
                pid = o.get("probe_id")
                if pid in r["prog"]:
                    raise ValueError("同じ問いの手応えの行が 2 つある")
                a, b = o["recall_window_start_ms"], o["recall_window_end_ms"]
                if not (_int(a) and _int(b)) or a >= b:
                    raise ValueError("手応えの窓が壊れている")
                if _int(o.get("latency_ms")) and o["latency_ms"] < 0:
                    raise ValueError("回答の遅れが負")   # 終了判定（stoprule.py）とそろえる
                pg = o.get("progress")
                if pg not in jg.PROGRESS:
                    raise ValueError("知らない手応えの値")
                r["prog"][pid] = {"progress": pg, "a": a, "b": b, "lat": o.get("latency_ms"),
                                  "debug": o.get("debug") is True}
            elif ty == "realtime_label":
                pid = o.get("probe_id")
                r["rt"][pid] = {"ts": o.get("ts"), "q1": o.get("q1_friction"), "q2": o.get("q2_progress"),
                                "answered": o.get("answered") is True}
            elif ty == "probe_suppressed":
                r["suppressed"] += 1
            elif ty == "feat":
                r["feat"].append((o["t"], o.get("p_stuck"), o.get("ewma_x")))
            elif ty == "day_question":
                if o.get("debug") is True:
                    continue
                r["day_q"].append({"t": o.get("t"), "target_day": o.get("target_day"), "answered": o.get("answered") is True,
                                   "delayed": o.get("delayed") is True, "motivation": o.get("motivation")})
            elif ty == "handmark_day":
                d = o["day"]
                if o.get("late_start_day") is not None:
                    r["late_starts"].add(o["late_start_day"])
                if d not in r["hm"] or o["t"] >= r["hm"][d][0]:
                    r["hm"][d] = (o["t"], o["assigned"])
    if r["session_start"] is None:
        raise ValueError("最初の meta に session_start が無い")
    r["feat"].sort()
    return r


def in_stall(spans, a, b, rule="majority"):
    """S1-B1: 窓 [a, b] と区間の重なりの和が窓の半分以上（ちょうど半分は中）。contain は丸ごと。"""
    if rule == "contain":
        return any(s <= a and b <= e for s, e in spans)
    ov = sum(max(0, min(b, e) - max(a, s)) for s, e in spans if e >= a and s <= b)
    if MUTATE == "endpoint":
        return any(s <= b <= e for s, e in spans)
    return 2 * ov >= (b - a)


def best_stall(spans, a, b):
    """窓との重なりがいちばん長い停滞の添字（H3 の手がかりと S1-B1 の段に使う）。"""
    best, bi = 0, None
    for i, (s, e) in enumerate(spans):
        ov = max(0, min(b, e) - max(a, s))
        if ov > best:
            best, bi = ov, i
    return bi


def segment(st, a, b):
    """S1-B1・B2: 停滞 st に対する段（外 / pre = [s, t0) / post = t0 の後）を過半で決め、混在の印を付ける。"""
    s, o, e = st["s"], st["o"], st["end"]
    parts = {"pre": max(0, min(b, o) - max(a, s)), "post": max(0, min(b, e) - max(a, o))}
    parts["out"] = (b - a) - parts["pre"] - parts["post"]
    # S1-B1: 窓の半分以上が入る段（ちょうど半分は入れる）。半分以上の段が 1 つに決まらなければ "mixed"（どの段にも入れない・判断 69）
    if MUTATE == "segmax":
        seg = max(parts, key=lambda k: parts[k])
    else:
        half = [k for k, v in parts.items() if 2 * v >= (b - a)]
        seg = half[0] if len(half) == 1 else "mixed"
    mixed = sum(1 for v in parts.values() if v > 0) >= 2
    return seg, mixed


def window_ops(mid_f, a, b):
    """[a, b) の操作（カードの区間は落とした入力）。"""
    keys = mid_f["keys"]
    kt = [k[0] for k in keys]
    i, j = bisect.bisect_left(kt, a), bisect.bisect_left(kt, b)
    ks = keys[i:j]
    pt = [p[0] for p in mid_f["pointer"]]
    ft = sorted(mid_f["focus"])
    n_ptr = bisect.bisect_left(pt, b) - bisect.bisect_left(pt, a)
    n_focus = bisect.bisect_left(ft, b) - bisect.bisect_left(ft, a)
    return ks, n_ptr, n_focus


def last_feat(feat, t):
    i = bisect.bisect_left([x[0] for x in feat], t) - 1
    return feat[i] if i >= 0 else None


def cues_at(mid_f, feat, s):
    """H3 の手がかり（S1-C3・判断 33）: [s − 30 秒, s) で数え、詰まりの側を高くする。"""
    ks, n_ptr, n_focus = window_ops(mid_f, s - 30_000, s)
    n = len(ks)
    bs = sum(1 for k in ks if k[1] == "backspace")
    lf = last_feat(feat, s)
    return {"p_stuck": None if lf is None else lf[1], "ewma_x": None if lf is None else lf[2],
            "del_ratio": (bs / n) if n else 0.0, "no_focus_out": 0.0 if n_focus > 0 else 1.0,
            "_bs": bs, "_n": n, "_ptr": n_ptr, "_focus": n_focus}


def mhd_features(mid_f, feat, a, b):
    """S1-E8 の基本 5（申告の窓 [a, b]）とリズム 2 量（判断 60）。"""
    ks, n_ptr, n_focus = window_ops(mid_f, a, b + 1)
    lf = last_feat(feat, b + 1)
    ts = [k[0] for k in ks]
    if len(ts) <= 1:
        gap = 30.0
    else:
        edges = [a] + ts + [b]
        gap = max(y - x for x, y in zip(edges, edges[1:])) / 1000.0
    import math
    base = {"ewma_x": None if lf is None else lf[2], "log_press": math.log1p(len(ks)),
            "log_bs": math.log1p(sum(1 for k in ks if k[1] == "backspace")), "max_gap_s": gap,
            "focus": 1.0 if n_focus > 0 else 0.0}
    rk = [k for k in ks if k[1] in TEXT_RHYTHM]
    after_b, inner = [], []
    for x, y in zip(rk, rk[1:]):
        d = y[0] - x[0]
        if d <= 50:
            continue
        if x[1] in BOUNDARY:
            after_b.append(d)
        elif y[1] not in BOUNDARY:
            inner.append(d)

    def med(v):
        v = sorted(v)
        if not v:
            return None
        m = len(v) // 2
        return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2
    ra = med(after_b)
    ri = med(inner)
    base["rhythm_a"] = None if ra is None else ra / 1000.0
    base["rhythm_b"] = None if (ra is None or not ri) else ra / ri
    return base


def build_person(paths, off, build_mid, table=None):
    """1 人の記録（paths）から申告の表・停滞の表・日の表を作る。build_mid(path) → build_o1 の中間。

    戻り値: dict(answers=[...], stalls={...}, days={...}, meta={...})。日付は日の番号（整数）のまま中で使い、
    出力の集計では窓の 1 日目からの経過日（0 始まり）にだけ直す。
    """
    recs = [read_rows(p) for p in paths]
    first = min(local_day(r["session_start"], off) for r in recs)
    lates = set().union(*(r["late_starts"] for r in recs))
    if table is not None:
        lates.add(table["late_start_day"])
    if len(lates) > 1:
        raise ValueError("late_start_day が 1 つに決まらない")
    late_start = next(iter(lates)) if lates else None
    answers, stalls_all, obs_all, day_q, hm = [], {"E2": {"C0": [], "C1": [], "C2": []},
                                                    "E1": {"C0": [], "C1": [], "C2": []}}, [], [], {}
    selfcheck_bad = 0
    dropped = {"keys": 0, "pointer": 0, "focus": 0}
    n_suppressed = 0
    day_ops = {}
    for p, r in zip(paths, recs):
        mid = build_mid(p)
        cards = []
        for pid, pr in r["probes"].items():
            lb = r["prog"].get(pid) or r["labels"].get(pid)
            disp = lb["b"] + 1000 if lb else pr["scheduled"]
            rt = r["rt"].get(pid)
            close = rt["ts"] if rt and _int(rt.get("ts")) else None
            cards.append((disp, close))
        res = ep.stalls(mid, cards)
        if not res["selfcheck_c0_matches_replay"]:
            selfcheck_bad += 1
        for k in dropped:
            dropped[k] += res["dropped"][k]
        mid_f, _ = ep.drop_card_ops(mid, ep.card_spans(cards))
        obs = res["obs"]
        obs_all += obs
        for kind in ("E2", "E1"):
            for k in ("C0", "C1", "C2"):
                for st in res[kind][k]:
                    x = dict(st)
                    x["day"] = local_day(st["o"], off)
                    x["day_first_obs"] = min((a for a, b in obs if local_day(a, off) == x["day"]), default=None)
                    if kind == "E2" and k == "C0":
                        x["cues"] = cues_at(mid_f, r["feat"], st["s"])
                        x["j"] = j_conditions(mid_f, r["feat"], st, obs, off)
                    stalls_all[kind][k].append(x)
        e2sp = {k: [(x["s"], x["end"]) for x in res["E2"][k]] for k in ("C0", "C1", "C2")}
        n_suppressed += r["suppressed"]
        for t, _c in mid["keys"]:
            d = local_day(t, off)
            day_ops.setdefault(d, []).append(t)
        for pid, pr in r["probes"].items():
            if pr["debug"]:
                continue
            lb = r["labels"].get(pid)
            pl = r["prog"].get(pid)
            rt = r["rt"].get(pid) or {}
            prog, instr, unpaired = None, "none", False
            if pl is not None:
                # 手応えのカード: progress_label の窓・遅れ・値（対の activity_label があっても使わない）
                a, b, cat, lat, prog, instr = pl["a"], pl["b"], None, pl["lat"], pl["progress"], "progress"
                status = "answered" if (_int(lat) and lat <= LATENCY_CAP_MS) else "over_cap"
            elif lb is None:
                a, b = pr["scheduled"] - 31_000, pr["scheduled"] - 1_000
                status, cat, lat = "no_label", None, None
                # 答えた realtime_label に対の progress_label が無い問いは無回答に数える（件数を出す・ADR-058）
                unpaired = rt.get("answered") is True
            else:
                a, b, cat, lat = lb["a"], lb["b"], lb["cat"], lb["lat"]
                if not lb["answered"]:
                    status = "unanswered"
                else:
                    # 古い記録（7 択・6 択）。読めるまま残すが陽性の判定には使わない（旧い計器）
                    status, instr = "old_instrument", "old"
            day = local_day(b, off)
            x = {"stratum": pr["stratum"], "scheduled": pr["scheduled"], "a": a, "b": b, "day": day,
                 "status": status, "cat": cat, "lat": lat, "q1": rt.get("q1"), "q2": rt.get("q2"),
                 "prog": prog, "instr": instr, "unpaired": unpaired,
                 "crossday": local_day(a, off) != local_day(b, off),
                 "unobserved": not any(x0 <= a and b <= y0 for x0, y0 in obs)}
            for k in ("C0", "C1", "C2"):
                x["in_" + k] = in_stall(e2sp[k], a, b)
                x["in_" + k + "_contain"] = in_stall(e2sp[k], a, b, "contain")
            bi = best_stall(e2sp["C0"], a, b)
            if bi is not None and x["in_C0"]:
                st = res["E2"]["C0"][bi]
                x["cues"] = cues_at(mid_f, r["feat"], st["s"])
                x["seg"], x["mixed"] = segment(st, a, b)
                x["j"] = j_conditions(mid_f, r["feat"], st, obs, off)
            else:
                x["cues"], x["seg"], x["mixed"], x["j"] = None, "out", False, None
            x["feat"] = mhd_features(mid_f, r["feat"], a, b)
            lf = last_feat(r["feat"], b + 1)
            x["p_stuck_end"] = None if lf is None else lf[1]
            x["strat_layers"] = a7_layers(mid_f, obs, pr["scheduled"], off)
            answers.append(x)
        day_q += r["day_q"]
        for d, v in r["hm"].items():
            if d not in hm or v[0] >= hm[d][0]:
                hm[d] = v
    return {"answers": answers, "stalls": stalls_all, "obs": obs_all, "day_q": day_q, "hm": hm,
            "first": first, "late_start": late_start, "selfcheck_bad": selfcheck_bad, "dropped": dropped,
            "suppressed": n_suppressed, "day_ops": {d: sorted(v) for d, v in day_ops.items()},
            "table_start_offset": (table["s1_start_day"] - first) if table else None}


def j_conditions(mid_f, feat, st, obs, off):
    """S1-J3 の候補の条件 8 つ（判断 37）。どれも停滞の始まり s までに見える量。"""
    s = st["s"]
    ks, n_ptr, n_focus = window_ops(mid_f, s - 30_000, s)
    n = len(ks)
    bs = sum(1 for k in ks if k[1] == "backspace")
    lf = last_feat(feat, s)
    d = local_day(s, off)
    starts = [a for a, b in obs if local_day(a, off) == d and a <= s]
    since = (s - min(starts)) / 60_000 if starts else None
    return {
        "j1_silent": n == 0 and n_ptr == 0 and n_focus == 0,
        "j2_deleting": bs >= 3 and n > 0 and bs / n >= 0.5,
        "j3_pointer": n_ptr > 0,
        "j4_focus": n_focus > 0,
        "j5_pstuck": lf is not None and lf[1] is not None and lf[1] >= 0.6,
        "j6_ewma": lf is not None and lf[2] is not None and lf[2] >= 0.6,
        "j7_early_day": since is not None and since < 60,
        "j8_late_day": since is not None and since >= 180,
    }


def a7_layers(mid_f, obs, T, off):
    """S1-A7 の主の層 3 つ（判断 41・42）。どれも問いの予定の時刻 T で見える量。"""
    iv = next(((a, b) for a, b in obs if a <= T <= b), None)
    if iv is None:
        elapsed = "outside"
    else:
        ins = [k[0] for k in mid_f["keys"] if k[1] in ep.cd.t2.TEXT and iv[0] <= k[0] < T]
        ref = ins[-1] if ins else iv[0]
        dt = T - ref
        elapsed = "lt30s" if dt < 30_000 else "lt2m" if dt < 120_000 else "lt10m" if dt < 600_000 else "ge10m"
    ks, n_ptr, n_focus = window_ops(mid_f, T - 30_000, T)
    ops = "ops" if (ks or n_ptr or n_focus) else "none"
    hour = ((T // 1000 + off) % DAY_SECS) // 3600
    tod = "morning" if 4 <= hour < 12 else "afternoon" if 12 <= hour < 18 else "night"
    return {"elapsed": elapsed, "ops": ops, "tod": tod}
