"""段 1 の確認の解析（事前登録 docs/preregistration-stage1.md・凍結の後に記録を開けてから回す）。

usage:
  analyze.py --config CONFIG.json --stage {a,b,c} --out OUT.json [--stage-a A.json] [--stage-b B.json]

CONFIG: {"replay": gse-replay のパス, "work": 中間の置き場（repo の外・700）, "seed": 整数,
         "people": [{"id": 仮名, "records": 記録の写しの場所, "utc_offset_secs": N,
                     "table": 割付の表 or null, "completed_early": 前期を終えたか（台帳から）}]}

開け方は 3 段（S1-G1・判断 50）。段ごとに、使ってよい日の外の申告は類・Q1・Q2 を読まずに封をしたまま扱う。
  a: S1-J2 の見つける側（各人の前期の観測日の前 ceil(0.6 n)）で S1-J3 の条件を選ぶ。
  b: S1-E2 の学習の側（56 日の観測日の前 ceil(0.6 n)）で S1-E7 の定義を選ぶ。H4b を出す（S1-E8 の当てはめは段 c・判断 74）。
  c: 残りを開け、S1-E8 を学習の側だけで当ててから評価の側に当て、H1〜H3・MhD の評価・S1-J1 の確かめ・記述を回す。
     a と b の結果がコミット済みであることを確かめる。
出力は集計だけ（日付・時刻・ファイル名・個々の申告を出さない。日は窓の 1 日目からの経過日にもしない）。
"""
import argparse
import hashlib
import json
import math
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "../../20261102-stall-decomposition/o1"))
import judge as jg  # noqa: E402
import mhd  # noqa: E402
import late  # noqa: E402
import records as rc  # noqa: E402

REPO = os.path.abspath(os.path.join(HERE, "../../.."))
KINDS = ("C0", "C1", "C2")
CUES = ("p_stuck", "ewma_x", "del_ratio", "no_focus_out")
# 判断 76: H3 の判定は 3 つだけ。フォーカスの外出（no_focus_out）は AUC と区間を出すが判定せず、読みの規則に入れない
JUDGE_CUES = ("p_stuck", "ewma_x", "del_ratio")
DESCRIBE_CUES = ("no_focus_out",)
NOT_JUDGED = "descriptive_only"
JCONDS = ("j1_silent", "j2_deleting", "j3_pointer", "j4_focus", "j5_pstuck", "j6_ewma", "j7_early_day", "j8_late_day")
J_HI, J_LO = 0.5, 0.10
E7_MIN, E7_MARGIN = 20, 0.05
MUTATE_AN = os.environ.get("S1_ANALYSIS_MUTATE") or None
SEED_FILE = os.path.join(HERE, "..", "SEED")


def read_seed(cfg):
    """乱数の種は SEED の 1 か所（凍結のコミットで固定する・判断 69）。CONFIG に別の値があれば止める。"""
    seed = int(open(SEED_FILE).read().strip())
    if MUTATE_AN == "cfgseed" and "seed" in cfg:
        return int(cfg["seed"])
    if "seed" in cfg and int(cfg["seed"]) != seed:
        sys.exit("CONFIG の seed が SEED と違う（種は SEED だけで決める）")
    return seed


def rng_for(seed, *tags):
    h = hashlib.sha256(("|".join(str(t) for t in tags)).encode()).digest()
    return np.random.default_rng([seed, int.from_bytes(h[:8], "big")])


# ---------------------------------------------------------------- 申告の分け方
def usable_base(x):
    """時点不明（S1-B2）と日をまたぐ窓（S1-D1）を除く。封をした申告は数えない。"""
    return not x["crossday"] and not x["unobserved"] and x["status"] != "sealed"


def cls_of(x, fn=jg.positive_main, flip=None, cap=rc.LATENCY_CAP_MS):
    """1（陽性）/ 0（陰性）/ None（数えない）。flip: 無回答を振る向き（1 か 0・None は振らない）。

    fn は手応えの値（progress）を受ける（判断 72）。旧い計器（old_instrument）の回答は陽性の判定に使わず、振りもしない。
    """
    if x["status"] == "old_instrument":
        return 1 if (MUTATE_AN == "oldpos" and x.get("cat") == "stuck") else None
    if x["status"] in ("sealed", "sealed_answered"):
        return None
    if x["status"] == "answered" and rc._int(x["lat"]) and x["lat"] <= cap:
        return fn(x["prog"])
    # 未回答・回答の行が無い・答えた行に対の progress_label が無い・遅れの上限（cap）を超えた回答は、振るときだけ数える（S1-A4）
    return flip


def per_day(xs, days, key, fn, flip=None, cap=rc.LATENCY_CAP_MS):
    """days（昇順の日の列）ごとの (詰まりの数, 数えた数)。key: 'in_C0' など（S1-B1 の過半）。"""
    idx = {d: i for i, d in enumerate(days)}
    s = np.zeros(len(days))
    t = np.zeros(len(days))
    for x in xs:
        if x["day"] not in idx or not x[key]:
            continue
        c = cls_of(x, fn, flip, cap)
        if c is None:
            continue
        t[idx[x["day"]]] += 1
        s[idx[x["day"]]] += c
    return s, t


def observed_days(P, period):
    """観測日（無作為の枠の回答が 1 件以上ある日・S1-E4）。period: 'early'・'window'・'late'。"""
    out = set()
    for x in P["answers"]:
        if x["stratum"] != "random" or x["crossday"] or x["unobserved"]:
            continue
        if x["status"] not in ("answered", "sealed_answered"):
            continue
        if not rc._int(x["lat"]) or x["lat"] > rc.LATENCY_CAP_MS:
            continue
        if in_period(P, x["day"], period):
            out.add(x["day"])
    return out


def in_period(P, d, period):
    first, ls = P["first"], P["late_start"]
    if d < first or d - first >= rc.WINDOW_DAYS:
        return False
    if period == "window":
        return True
    if ls is None:
        return period == "early"
    return d < ls if period == "early" else d >= ls


# ---------------------------------------------------------------- 封（S1-G1）
def seal(P, allowed):
    """allowed（日の集合）の外の申告の類・Q1・Q2 を消す。状態は答えたかどうかだけ残す（観測日の数に要る）。"""
    for x in P["answers"]:
        if x["day"] not in allowed:
            x["cat"] = x["q1"] = x["q2"] = x["prog"] = None
            x["status"] = "sealed_answered" if x["status"] == "answered" else "sealed"


# ---------------------------------------------------------------- H1〜H3
def early_random(P):
    return [x for x in P["answers"] if x["stratum"] == "random" and usable_base(x) and in_period(P, x["day"], "early")]


def h1_person(P, seed, fn=jg.positive_main, flip=None, cap=rc.LATENCY_CAP_MS, key="in_C0"):
    days = sorted(observed_days(P, "early"))
    s, t = per_day(early_random(P), days, key, fn, flip, cap)
    return jg.judge_h1(jg.day_weights(rng_for(seed, "h1", P["id"], flip, cap, key, fn.__name__), [len(days)]), s, t)


def pooled_arrays(people, key, fn, flips, cap=rc.LATENCY_CAP_MS):
    S, T, nds = [], [], []
    for P in people:
        days = sorted(observed_days(P, "early"))
        s, t = per_day(early_random(P), days, key, fn, flips.get(P["id"]), cap)
        S.append(s)
        T.append(t)
        nds.append(len(days))
    return (np.concatenate(S) if S else np.zeros(0)), (np.concatenate(T) if T else np.zeros(0)), nds


def h2_pooled(people, seed, fn=jg.positive_main, flips=None, cap=rc.LATENCY_CAP_MS, rule=""):
    use = jg.pool_ok(people)
    if use is None:
        return {"verdict": jg.UNDET, "reason": "fewer_than_2_completed"}
    flips = flips or {}
    s1, t1, nds = pooled_arrays(use, "in_C1" + rule, fn, flips, cap)
    s2, t2, _ = pooled_arrays(use, "in_C2" + rule, fn, flips, cap)
    M = jg.day_weights(rng_for(seed, "h2", fn.__name__, json.dumps(flips, sort_keys=True), cap, rule), nds)
    return {**jg.judge_diff(M, s1, t1, s2, t2, nds), "people": len(use)}


def h3_rows(people, fn, flips, cue, cap=rc.LATENCY_CAP_MS):
    days_all, y, sc, off, nds, who = [], [], [], 0, [], []
    dropped = 0
    for pi, P in enumerate(people):
        days = sorted(observed_days(P, "early"))
        idx = {d: i for i, d in enumerate(days)}
        for x in early_random(P):
            if x["day"] not in idx or not x["in_C0"] or x["cues"] is None:
                continue
            c = cls_of(x, fn, flips.get(P["id"]), cap)
            if c is None:
                continue
            v = x["cues"][cue]
            if v is None:
                dropped += 1
                continue
            days_all.append(idx[x["day"]] + off)
            who.append(pi)
            y.append(c)
            sc.append(v)
        off += len(days)
        nds.append(len(days))
    return np.array(days_all, int), np.array(y), np.array(sc, float), nds, dropped, np.array(who, int)


def h3_pooled(people, seed, fn=jg.positive_main, flips=None, cap=rc.LATENCY_CAP_MS):
    use = jg.pool_ok(people)
    if use is None:
        return {c: {"verdict": jg.UNDET, "reason": "fewer_than_2_completed"} for c in CUES}
    flips = flips or {}
    out = {}
    for cue in CUES:
        day, y, sc, nds, dropped, who = h3_rows(use, fn, flips, cue, cap)
        M = jg.day_weights(rng_for(seed, "h3", cue, fn.__name__, json.dumps(flips, sort_keys=True), cap), nds)
        r = jg.judge_auc(M, day, y, sc, who)
        if cue in DESCRIBE_CUES and MUTATE_AN != "h3focus":
            # 判断 76: AUC と区間は出すが判定しない（ポインタの操作と同じ扱い）
            r = {**r, "verdict_if_judged": r["verdict"], "verdict": NOT_JUDGED}
            r.pop("reason", None)
        out[cue] = {**r, "dropped_no_cue": dropped, "people": len(use)}
    return out


# ---------------------------------------------------------------- S1-A7
A7_LAYERS = ("elapsed", "ops", "tod", "half")   # 判断 69: 前期の前半・後半を足した（負担で回答が減ることへの手当て）


def early_half(d, first, early_len):
    """前期の前半・後半（経過日で前期の日数の半分より前が前半・ちょうど半分は後半）。"""
    if MUTATE_AN == "a7nohalf":
        return "first"
    return "first" if 2 * (d - first) < early_len else "second"


def a7(P):
    xs = [x for x in P["answers"] if x["stratum"] == "random" and in_period(P, x["day"], "early")
          and x["status"] != "sealed"]
    out = {}
    half_len = (P["late_start"] - P["first"]) if P["late_start"] is not None else rc.WINDOW_DAYS
    for layer in A7_LAYERS:
        levels = {}
        for x in xs:
            lv = early_half(x["day"], P["first"], half_len) if layer == "half" else x["strat_layers"][layer]
            n, a = levels.get(lv, (0, 0))
            ok = x["status"] in ("answered", "sealed_answered") and rc._int(x["lat"]) and x["lat"] <= rc.LATENCY_CAP_MS
            levels[lv] = (n + 1, a + int(ok))
        out[layer] = [(lv, (a / n) if n else None, n) for lv, (n, a) in sorted(levels.items()) if lv != "outside"]
        out[layer + "_outside_n"] = levels.get("outside", (0, 0))[0]
    fired = jg.a7_triggered({k: v for k, v in out.items() if not k.endswith("_n")})
    return {"rates": out, "fired": fired}


# ---------------------------------------------------------------- 判定をまとめる
def judged_cues():
    """H3 の読みに入れる手がかり（判断 76: 3 つ。変異 h3focus だけフォーカスの外出も入れる）。"""
    return CUES if MUTATE_AN == "h3focus" else JUDGE_CUES


def verdicts(people, seed):
    """H1（人ごと）・H2・H3（合わせた）の主と、S1-A7 の両端の出し直し。"""
    res = {"H1": {}, "H2": None, "H3": None, "A7": {}}
    fired = {}
    for P in people:
        a = a7(P)
        res["A7"][P["id"]] = {"fired_layers": a["fired"], "rates": a["rates"]}
        fired[P["id"]] = bool(a["fired"])
    for P in people:
        main = h1_person(P, seed)
        if fired[P["id"]]:
            f1, f0 = h1_person(P, seed, flip=1)["verdict"], h1_person(P, seed, flip=0)["verdict"]
            main = {**main, "verdict_after_a7": jg.combine_flip(main["verdict"], [f1, f0])}
        res["H1"][P["id"]] = main
    h2 = h2_pooled(people, seed)
    h3 = h3_pooled(people, seed)
    fired_ids = [i for i, v in fired.items() if v]
    if fired_ids:
        for v in (1, 0):
            fl = {i: v for i in fired_ids}
            h2.setdefault("flips", []).append(h2_pooled(people, seed, flips=fl)["verdict"])
            r3 = h3_pooled(people, seed, flips=fl)
            for c in judged_cues():
                h3[c].setdefault("flips", []).append(r3[c]["verdict"])
        h2["verdict_after_a7"] = jg.combine_flip(h2["verdict"], h2["flips"])
        for c in judged_cues():
            h3[c]["verdict_after_a7"] = jg.combine_flip(h3[c]["verdict"], h3[c]["flips"])
    res["H2"], res["H3"] = h2, h3
    # 読みの規則（判断 69）: S1-A7 の後の判定で読む
    done = [P for P in people if P["completed_early"]]
    res["H1_reading"] = jg.read_h1([res["H1"][P["id"]].get("verdict_after_a7", res["H1"][P["id"]]["verdict"]) for P in done])
    res["H3_reading_cues"] = list(judged_cues())
    res["H3_reading"] = jg.read_h3([h3[c].get("verdict_after_a7", h3[c]["verdict"]) for c in judged_cues()])
    res["coverage_note"] = {k: f"模擬の被覆は最低 {lo:.3f}・最高 {hi:.3f} で、帯 [0.90, 0.98] の外"
                            for k, (lo, hi) in jg.COVERAGE_NOTE.items()}
    return res


def sensitivities(people, seed):
    """記述の感度（判定に使わない）: 両端（S1-A4）・遅れの上限（2 分・30 秒）・陽性の定義の感度 2 つ（判断 72 の 4）・
    丸ごとの数え（S1-B2）。陽性の感度: (a) 「進まなかった」と「少し」を陽性にする・(b) 「作業から離れていた」を分母から外す。
    各感度でも H1〜H3 の件数の下限を当て、判定と点推定を並べる（判断 63 の閾値の格子と判断 38 の定義の感度は計器に無いので置き換えた）。
    """
    out = {}
    for name, kw in (("ends_all_positive", {"flip": 1}), ("ends_all_negative", {"flip": 0}),
                     ("latency_2min", {"cap": rc.LAT_SENS_MS[0]}), ("latency_30s", {"cap": rc.LAT_SENS_MS[1]}),
                     ("pos_a_not_progressed_or_slightly", {"fn": jg.positive_sens_a}),
                     ("pos_b_away_excluded", {"fn": jg.positive_sens_b})):
        fl = kw.get("flip")
        fn = kw.get("fn", jg.positive_main)
        cap = kw.get("cap", rc.LATENCY_CAP_MS)
        flips = {P["id"]: fl for P in people} if fl is not None else {}
        out[name] = {
            "H1": {P["id"]: _brief(h1_person(P, seed, fn=fn, flip=fl, cap=cap)) for P in people},
            "H2": _brief(h2_pooled(people, seed, fn=fn, flips=flips, cap=cap)),
            "H3": {c: _brief(v) for c, v in h3_pooled(people, seed, fn=fn, flips=flips, cap=cap).items()}}
    out["contain"] = {"H1": {P["id"]: h1_person(P, seed, key="in_C0_contain")["verdict"] for P in people},
                      "H2": h2_pooled(people, seed, rule="_contain")["verdict"]}
    return out


def _brief(r):
    return {k: r.get(k) for k in ("verdict", "est", "lo", "hi", "reason", "n")}


# ---------------------------------------------------------------- 記述
def a3_counts(P):
    """手応えの 4 値の件数と、数えない回答の件数（前期・無作為の枠・S1-A3・判断 72）。

    progress: 使える回答（遅れの上限の内）の 4 値。uncounted: 閉じる・思い出せない（unanswered）・回答の行が無い（no_label）・
    答えた realtime_label に対の progress_label が無い（unpaired_answer・無回答に数える）・遅れの上限超え・旧い計器（old_instrument）。
    """
    prog = {v: 0 for v in jg.PROGRESS}
    unc = {"unanswered": 0, "no_label": 0, "unpaired_answer": 0, "over_cap": 0, "old_instrument": 0}
    for x in early_random(P):
        if x["status"] == "answered":
            prog[x["prog"]] += 1
        elif x["status"] in unc:
            unc[x["status"]] += 1
            if x["status"] == "no_label" and x.get("unpaired"):
                unc["unpaired_answer"] += 1
                unc["no_label"] -= 1
    return {"progress": prog, "uncounted": unc}


def b5(P, bundle="E1"):
    """停滞の長さの三分位の層と、表示をまたいだ印の件数（S1-B5・判断 45・46・59）。"""
    out = {}
    for k in KINDS:
        sts = [s for s in P["stalls"][bundle][k] if in_period(P, s["day"], "window")]
        early = sorted(s["len_total"] for s in sts if in_period(P, s["day"], "early") and s["len_total"] is not None)
        if len(early) < 3:
            out[k] = {"cuts_s": None, "n": len(sts)}
            continue

        def nr(p):
            return early[max(1, min(len(early), math.ceil(p * len(early)))) - 1]
        q1, q2 = nr(1 / 3), nr(2 / 3)
        cells = {}
        for s in sts:
            lay = "censored" if s["len_total"] is None else "L1" if s["len_total"] <= q1 else "L2" if s["len_total"] <= q2 else "L3"
            cr = "crossed_prehand" if s["pre_display_hand"] else "crossed" if s["crossed"] else "not_crossed"
            per = "early" if in_period(P, s["day"], "early") else "late"
            key = f"{per}:{lay}:{cr}"
            cells[key] = cells.get(key, 0) + 1
        o = {"cuts_s": [q1 / 1000, q2 / 1000], "cells": cells}
        if k == "C0":
            o["type"] = {t: sum(1 for s in sts if s.get("type") == t) for t in ("hand", "silent")}
            o["type3"] = {t: sum(1 for s in sts if s.get("type3") == t) for t in ("C2", "C1", "neither")}
            if bundle == "E1":
                o["inner_reonsets_q"] = _quart([s["n_inner"] for s in sts])
        out[k] = o
    return out


def _quart(v):
    v = sorted(v)
    if not v:
        return None
    return [v[max(1, min(len(v), math.ceil(p * len(v)))) - 1] for p in (0.25, 0.5, 0.75)]


def _b6_class(x):
    """S1-B6 の類（手応えの 4 値・判断 72）。数えない回答は None。"""
    if x["status"] != "answered" or not rc._int(x["lat"]) or x["lat"] > rc.LATENCY_CAP_MS:
        return None
    return x["prog"]


def b6(P):
    """S1-B6（記述・判断 69）: 時間の内訳（申告の単位・重みなし）と件数の内訳（停滞の単位・重みなし）。

    件数の内訳: 前期の C0 の E1 の停滞のうち、中と数えた無作為の枠の回答があるものを、最初の回答の類で数える
    （申告が 2 件以上なら「1 件でも進まなかったなら進まなかった」を感度に並べる）。回答は窓との重なりがいちばん長い E1 の停滞に
    入れる。逆確率の重みは付けない（段 2 の前の課題）。
    """
    names = jg.PROGRESS
    tm = {n: 0 for n in names}
    eps = [e for e in P["stalls"]["E1"]["C0"] if in_period(P, e["day"], "early")]
    first, anystuck = {}, {}
    for x in sorted(early_random(P), key=lambda x: x["a"]):
        if not x["in_C0"]:
            continue
        c = _b6_class(x)
        if c is None:
            continue
        tm[c] += 1
        best, bi = 0, None
        for i, e in enumerate(eps):
            ov = max(0, min(x["b"], e["end"]) - max(x["a"], e["s"]))
            if ov > best:
                best, bi = ov, i
        if bi is None:
            continue
        first.setdefault(bi, c)
        anystuck[bi] = anystuck.get(bi, False) or c == "not_progressed"
    cnt = {n: 0 for n in names}
    for c in first.values():
        cnt[c] += 1
    sens = dict(cnt)
    for bi, c in first.items():
        if anystuck[bi] and c != "not_progressed":
            sens[c] -= 1
            sens["not_progressed"] += 1
    return {"time_share_counts": tm, "count_share_first": cnt, "count_share_any_stuck": sens,
            "stalls_with_answer": len(first), "stalls_early": len(eps), "weights": "none（判断 69）"}


def h4b(P, seed, bundle="E1"):
    """S1-D3: 日ごとの C0 の対数の率から割付の水準ごとの平均を引いた残差の、暦で続いた 2 日の組の相関。"""
    obs_h = {}
    for a, b in P["obs"]:
        t = a
        while t < b:
            d = rc.local_day(t, P["off"])
            nxt = (d + 1) * rc.DAY_SECS * 1000 - P["off"] * 1000 + rc.DAY_CUTOFF_HOUR * 3_600_000
            e = min(b, nxt)
            obs_h[d] = obs_h.get(d, 0) + (e - t) / 3_600_000
            t = e
    cnt = {}
    for s in P["stalls"][bundle]["C0"]:
        cnt[s["day"]] = cnt.get(s["day"], 0) + 1
    days = sorted(d for d, h in obs_h.items() if h >= 1 and in_period(P, d, "window"))
    lev = {d: level(P, d) for d in days}
    val = {d: math.log((cnt.get(d, 0) + 0.5) / obs_h[d]) for d in days}
    means = {}
    for d in days:
        means.setdefault(lev[d], []).append(val[d])
    res = {d: val[d] - float(np.mean(means[lev[d]])) for d in days}
    pairs = [(res[d], res[d + 1]) for d in days if d + 1 in res]
    r = jg.rho1_fisher([p[0] for p in pairs], [p[1] for p in pairs])
    return {**r, "days": len(days)}


def level(P, d):
    a = P["hm"].get(d, (None, None))[1]
    if P["late_start"] is None or d < P["late_start"]:
        return "early"
    return "on" if a in ("on", "late_first") else "off" if a == "off" else "unassigned"


def e7_select(P, train_days):
    """S1-E7: 学習の側の日だけで、C0・C1・C2 の中の詰まりの時間の割合を比べて定義を選ぶ。"""
    shares = {}
    for k in KINDS:
        s = t = 0
        for x in P["answers"]:
            if x["stratum"] != "random" or x["day"] not in train_days or not usable_base(x) or not x["in_" + k]:
                continue
            c = cls_of(x)
            if c is None:
                continue
            t += 1
            s += c
        shares[k] = (s / t if t else None, t)
    cand = {k: v for k, (v, n) in shares.items() if n >= E7_MIN and v is not None}
    if not cand or "C0" not in cand:
        choice = "C0" if not cand or max(cand, key=cand.get) == "C0" else max(cand, key=cand.get)
    else:
        best = max(cand, key=cand.get)
        choice = best if cand[best] - cand["C0"] >= E7_MARGIN else "C0"
    return {"choice": choice, "shares": {k: {"share": v, "n": n} for k, (v, n) in shares.items()}}


def j_eval(P, days, cond, seed, tag):
    xs = [x for x in P["answers"] if x["stratum"] == "random" and x["day"] in days and usable_base(x)
          and x["in_C0"] and x["seg"] == "post" and x["j"] is not None and x["j"][cond]]
    dl = sorted(days)
    s, t = per_day(xs, dl, "in_C0", jg.positive_main)
    r = jg.judge_ratio(jg.day_weights(rng_for(seed, "j", P["id"], cond, tag), [len(dl)]), s, t)
    lab = "hold"
    # 判断 74: 条件ごとの使える回答が 20 件未満なら保留すべき（SD 0 のときの Wilson の代えは judge_ratio に残る）
    floor = 0 if MUTATE_AN == "j1floor0" else jg.J1_FLOOR
    if r.get("n", 0) < floor:
        lab = "hold"
    elif r.get("lo") is not None and r["lo"] >= J_HI:
        lab = "stuck_side"
    elif r.get("hi") is not None and r["hi"] < J_LO:
        lab = "nonstuck_side"
    return {"label": lab, "est": r.get("est"), "lo": r.get("lo"), "hi": r.get("hi"), "n": r.get("n")}


def j_split(P):
    d = sorted(observed_days(P, "early"))
    k = math.ceil(0.6 * len(d))
    return set(d[:k]), set(d[k:])


def mhd_rows(P, days):
    rows = []
    for x in P["answers"]:
        if x["stratum"] != "random" or x["day"] not in days or not usable_base(x):
            continue
        c = cls_of(x)
        if c is None:
            continue
        rows.append({"y": c, "day": x["day"], "feat": x["feat"], "p_stuck_end": x.get("p_stuck_end"),
                     "hm_on": level(P, x["day"]) == "on"})
    return rows


# ---------------------------------------------------------------- 段の確かめ
def blocks_for(P, h4b_pass):
    """S1-D4: H4b が通らなければ、窓の 1 日目から 7 日ずつのブロックの始まりの日。"""
    return None if h4b_pass else [P["first"] + 7 * i for i in range(rc.WINDOW_DAYS // 7)]


def committed(path):
    """ファイルが repo でコミット済みで、作業ツリーで変わっていないか。戻り値 (ハッシュ, SHA-256)。"""
    rel = os.path.relpath(os.path.abspath(path), REPO)
    if os.environ.get("S1_ANALYSIS_MUTATE") == "nocommitcheck":
        return "mutated", "mutated"
    try:
        subprocess.run(["git", "-C", REPO, "ls-files", "--error-unmatch", rel], check=True, capture_output=True)
        subprocess.run(["git", "-C", REPO, "diff", "--quiet", "HEAD", "--", rel], check=True, capture_output=True)
    except subprocess.CalledProcessError:
        sys.exit("段の結果がコミットされていないか、コミットの後に変わっている: " + rel)
    h = subprocess.run(["git", "-C", REPO, "log", "-1", "--format=%H", "--", rel], check=True,
                       capture_output=True, text=True).stdout.strip()
    return h, hashlib.sha256(open(path, "rb").read()).hexdigest()


# ---------------------------------------------------------------- 入口
def load_people(cfg, build_mid_for):
    people = []
    for pc in cfg["people"]:
        paths, n_clock = rc.select_paths(pc["records"], pc.get("manifest"))
        table = None
        if pc.get("table"):
            t = json.load(open(pc["table"]))
            table = {"s1_start_day": t["s1_start_day"], "late_start_day": t["late_start_day"]}
        P = rc.build_person(paths, pc["utc_offset_secs"], build_mid_for, table)
        P.update(id=pc["id"], off=pc["utc_offset_secs"], completed_early=bool(pc["completed_early"]),
                 excluded_clock_files=n_clock)
        people.append(P)
    return people


def run(cfg, stage, out, stage_a=None, stage_b=None, people=None):
    seed = read_seed(cfg)
    if people is None:
        import build_o1
        os.makedirs(cfg["work"], mode=0o700, exist_ok=True)

        def build_mid(p):
            build_o1.build(cfg["replay"], cfg["work"], p)
            return json.load(open(os.path.join(cfg["work"], os.path.basename(p)[:-len(".ndjson")] + ".json")))
        people = load_people(cfg, build_mid)
    res = {"stage": stage, "people": len(people), "seed": seed,
           "selfcheck_c0_mismatch_files": sum(P["selfcheck_bad"] for P in people)}
    if res["selfcheck_c0_mismatch_files"]:
        sys.exit("検出器の C0 が gse-replay の onsets と一致しない記録がある")
    if stage == "a":
        for P in people:
            disc, _ = j_split(P)
            seal(P, disc)
        res["J3"] = {}
        for P in people:
            disc, _ = j_split(P)
            ev = {c: j_eval(P, disc, c, seed, "find") for c in JCONDS}
            order = sorted(JCONDS, key=lambda c: (-(ev[c]["lo"] if ev[c]["lo"] is not None else -1), JCONDS.index(c)))
            # 段 a の出力は選んだ条件だけ（割合の点推定は段 c で出す・S1-G1・判断 69）
            res["J3"][P["id"]] = {"chosen": order[:2]}
    elif stage == "b":
        if not stage_a:
            sys.exit("段 b の前に段 a の結果が要る")
        res["stage_a"] = committed(stage_a)
        res["E7"], res["H4b"] = {}, {}
        if MUTATE_AN == "e8inb":
            res["E8_fit"] = {}
        for P in people:
            # H4b は打鍵の停滞の数と割付だけで決まり C4 を読まないので、分割の前に出す（S1-D4 の境目に要る）
            hb = h4b(P, seed, "E1")
            res["H4b"][P["id"]] = hb
            tr, _ = mhd.split_days(observed_days(P, "window"), blocks_for(P, hb["pass"]))
            seal(P, tr)
            # 段 b の出力は選んだ定義と H4b だけ（陽性の割合は段 c で出す・判断 69。S1-E8 の当てはめは段 c・判断 74）
            res["E7"][P["id"]] = {"choice": e7_select(P, tr)["choice"]}
            if MUTATE_AN == "e8inb":
                fm = mhd.fit_main(mhd_rows(P, tr), [])
                res["E8_fit"][P["id"]] = {"beta": fm["beta"].tolist()}
    else:
        if not (stage_a and stage_b):
            sys.exit("段 c の前に段 a と段 b の結果が要る")
        res["stage_a"], res["stage_b"] = committed(stage_a), committed(stage_b)
        A, B = json.load(open(stage_a)), json.load(open(stage_b))
        res.update(stage_c(people, seed, A, B))
    json.dump(res, open(out, "w"), ensure_ascii=False, indent=1, default=float)
    return res


def stage_c(people, seed, A, B):
    out = {"verdicts": verdicts(people, seed), "sensitivities": sensitivities(people, seed)}
    out["E1"] = late.e1_composition(people)
    out["E7"] = {P["id"]: B["E7"][P["id"]]["choice"] for P in people}
    out["C4"] = {P["id"]: late.c4(P) for P in people}
    out["F3"] = {P["id"]: late.f3(P, rng_for, seed) for P in people}
    out["F9"] = {P["id"]: late.f9(P, rng_for, seed) for P in people}
    out["F11"] = {P["id"]: late.f11(P, rng_for, seed) for P in people}
    out["A3"] = {P["id"]: a3_counts(P) for P in people}
    out["B5"] = {P["id"]: {"E1": b5(P, "E1"), "E2": b5(P, "E2")} for P in people}
    out["B6"] = {P["id"]: b6(P) for P in people}
    out["H4b"] = {P["id"]: {"E1": h4b(P, seed, "E1"), "E2": h4b(P, seed, "E2")} for P in people}
    out["J1"], out["J3_tried"] = {}, {}
    for P in people:
        disc, ver = j_split(P)
        chosen = A["J3"][P["id"]]["chosen"]
        # 試した条件の全部を、見つける側の日で段 c に出す（S1-J2 の報告）。段 a と同じ選びになるかを確かめる
        ev = {c: j_eval(P, disc, c, seed, "find") for c in JCONDS}
        order = sorted(JCONDS, key=lambda c: (-(ev[c]["lo"] if ev[c]["lo"] is not None else -1), JCONDS.index(c)))
        if order[:2] != list(chosen):
            sys.exit("段 c で出し直した S1-J3 の選びが段 a と一致しない")
        out["J3_tried"][P["id"]] = ev
        out["J1"][P["id"]] = {c: j_eval(P, ver, c, seed, "verify") for c in chosen}
    out["MhD"] = {}
    for P in people:
        od = observed_days(P, "window")
        hb = out["H4b"][P["id"]]["E1"]["pass"]
        if hb != B["H4b"][P["id"]]["pass"]:
            sys.exit("段 c の H4b が段 b と一致しない")
        tr, ev = mhd.split_days(od, blocks_for(P, hb))
        e7 = e7_select(P, tr)
        if e7["choice"] != B["E7"][P["id"]]["choice"]:
            sys.exit("段 c で出し直した S1-E7 の選びが段 b と一致しない")
        out.setdefault("E7_shares", {})[P["id"]] = e7["shares"]
        train, evals = mhd_rows(P, tr), mhd_rows(P, ev)
        pos_days = len({r["day"] for r in train + evals if r["y"] == 1})
        e4_ok = len(od) >= mhd.E4_DAYS and pos_days >= mhd.E4_POS_DAYS
        # 判断 74: S1-E8 の当てはめは段 c。学習の側だけで当てて（評価の側を渡さない）係数を固定してから、評価の側に当てる
        fit_tr = mhd.fit_main(train, [])
        fm = mhd.fit_main(train, evals)
        if fit_tr["beta"].shape != fm["beta"].shape or not np.allclose(fit_tr["beta"], fm["beta"], rtol=0, atol=1e-9):
            sys.exit("段 c の当てはめが、学習の側だけで当てた係数と一致しない")
        unit_of = (lambda d: d) if hb else (lambda d: (d - P["first"]) // 7)
        units = sorted({unit_of(r["day"]) for r in fm["ev"]})
        uidx = {u: i for i, u in enumerate(units)}
        y = np.array([r["y"] for r in fm["ev"]], float)
        cal = mhd.calibration(y, fm["p_ev"], np.array([uidx[unit_of(r["day"])] for r in fm["ev"]], int),
                              rng_for(seed, "e3", P["id"]), len(units))
        # 判断 73: 打鍵の量だけの床との ΔAUC（評価の側）。再標本の単位は較正と同じ（同じ種・同じ引き方）
        fl = mhd.fit_floor(train, evals)
        dauc = mhd.delta_auc(y, fm["p_ev"], fl["p_ev"], np.array([uidx[unit_of(r["day"])] for r in fm["ev"]], int),
                             rng_for(seed, "e3", P["id"]), len(units))
        v, why = mhd.promote(cal, e4_ok, dauc)
        out["MhD"][P["id"]] = {"observed_days": len(od), "stuck_days": pos_days, "e4_ok": e4_ok, "h4b_pass": hb,
                               "train_days": len(tr), "eval_days": len(ev), "calibration": _cal_out(cal),
                               "auc_eval": jg.auc_ties(y, fm["p_ev"]) if len(y) else None,
                               "E8_fit": {"beta": fit_tr["beta"].tolist(), "converged": fit_tr["conv"], "names": fit_tr["names"],
                                          "n_train": len(fit_tr["tr"]), "dropped_no_feat": fit_tr["dropped_no_feat"][0]},
                               "floor": {"auc_floor": jg.auc_ties(y, fl["p_ev"]) if len(y) else None,
                                         "delta_auc": dauc},
                               "verdict": v, "reason": why,
                               "rhythm": mhd.rhythm_compare(train, evals, rng_for(seed, "e8", P["id"]))}
    return out


def _cal_out(c):
    return {k: c.get(k) for k in ("n", "pos", "units", "point", "ci", "discarded_one_class", "nonconv", "sep", "reason")}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--stage", choices=("a", "b", "c"), required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage-a")
    ap.add_argument("--stage-b")
    a = ap.parse_args(argv)
    run(json.load(open(a.config)), a.stage, a.out, a.stage_a, a.stage_b)


if __name__ == "__main__":
    main(sys.argv[1:])
