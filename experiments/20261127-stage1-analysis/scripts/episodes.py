"""停滞（C0・C1・C2）の検出・カードの区間の操作の除外（S1-B3）・E1 連結（S1-E7・判断 68）・印と型（S1-B5）。

検出の部品は experiments/20261103-stall-candidates-c1c2c6/candidates.py の Day（C0 は gse-replay の onsets と
一致することを自己検査で確かめてある）をそのまま使い、入力の打鍵・ポインタ・フォーカスからカードの区間の
操作を落としてから作り直す。記録の本文を読まない（key 行は時刻と category だけ）。
"""
import bisect
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CAND = os.path.join(HERE, "../../20261103-stall-candidates-c1c2c6")
sys.path.insert(0, CAND)
import candidates as cd  # noqa: E402

MUTATE = os.environ.get("S1_ANALYSIS_MUTATE") or None

W = cd.W                      # 30 秒（p1-episode 1.2.0）
CARD_AFTER_MS = 2_000         # S1-B3（判断 21）: 閉じた 2 秒後まで
CARD_BEFORE_MS = 5_000        # S1-B3（判断 69）: 落とす区間は [閉じた − 5 秒, 閉じた + 2 秒]（答えの操作だけ）
PRE_DISPLAY_MS = 10_000       # S1-B3（判断 59）: 表示の前 10 秒に押下があったか


# ---------------------------------------------------------------- カードの区間（S1-B3）
def _merge(raw):
    out = []
    for a, b in sorted(raw):
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def card_spans(cards):
    """落とす区間（S1-B3・判断 69）。cards: [(表示の時刻, 閉じた時刻 or None)]。

    区間は答えの操作の [閉じた − 5 秒, 閉じた + 2 秒]（表示より前には広げない）。閉じた時刻が無いカードは落とさない。
    重なる区間はつないで、互いに交わらない昇順の閉区間の列にする。
    """
    after = 0 if MUTATE == "cardafter0" else CARD_AFTER_MS
    before = 0 if MUTATE == "cardbefore0" else CARD_BEFORE_MS
    raw = []
    for a, b in cards:
        if b is None:
            if MUTATE == "cardnoclose":
                raw.append((a, a + 600_000))
            continue
        lo = a if MUTATE == "cardwhole" else max(a, b - before)
        raw.append((lo, b + after))
    return _merge(raw)


def card_shown(cards):
    """表示の区間 [表示, 閉じた + 2 秒]（閉じた時刻が無ければ表示の時刻だけ）。「表示をまたいだ」と
    「表示の直前まで手が動いていた」の印はこの区間と表示の時刻で決める（判断 69 で落とす区間と分けた）。"""
    return _merge((a, (b + CARD_AFTER_MS) if b is not None else a) for a, b in cards)


def _in_any(spans, t):
    i = bisect.bisect_right([a for a, _ in spans], t) - 1
    return i >= 0 and spans[i][1] >= t


def drop_card_ops(mid, spans):
    """中間（build_o1 の出力）から、カードの答えの区間 [閉じた − 5 秒, 閉じた + 2 秒] の押下・ポインタのビン・フォーカスの移りを落とす。"""
    if MUTATE == "nocarddrop" or not spans:
        return dict(mid), {"keys": 0, "pointer": 0, "focus": 0}
    n = {"keys": 0, "pointer": 0, "focus": 0}

    def keep(t, k):
        if _in_any(spans, t):
            n[k] += 1
            return False
        return True
    out = dict(mid)
    out["keys"] = [k for k in mid["keys"] if keep(k[0], "keys")]
    out["pointer"] = [p for p in mid["pointer"] if keep(p[0], "pointer")]
    out["focus"] = [f for f in mid["focus"] if keep(f, "focus")]
    return out, n


# ---------------------------------------------------------------- E1 連結（判断 68）
def _cond_false_at(dy, kind, t):
    if kind == "C1":
        return not dy.c1_cond(t)
    return dy.net(t) >= 1


def _first_persistent_resume(dy, kind, t_from, b):
    """t_from 以後の再開 r（条件 A が偽に落ちた時刻）のうち、r + W の時点でも条件 A が偽のもの（持続した再開）。

    C0 の再開の候補は挿入系の押下の時刻（純産出が増えるのはそこだけ）、C1 は活動の時刻。
    1 文字だけ打って止まると、r + W の窓 (r, r + W] にその 1 文字は入らないので持続しない（ADR-030 補訂 1 項目 6 の例）。
    見つからなければ None（区間の終わりまで閉じない＝打ち切り）。
    """
    ts = dy.act if kind == "C1" else dy.text
    i = bisect.bisect_left(ts, t_from)
    while i < len(ts) and ts[i] <= b:
        r = ts[i]
        if _cond_false_at(dy, kind, r):
            chk = r + (1 if MUTATE == "e1persist0" else W)
            if chk <= b and _cond_false_at(dy, kind, chk):
                return r
            if MUTATE == "e1anyresume":
                return r
        i += 1
    return None


def link_e1(dy, kind, e2rows):
    """E2 の行（day_rows の C0 か C1・s の昇順）を E1 のエピソードに束ねる。

    エピソードは最初の E2 の s で始まり、t0 の後の最初の持続した再開か、観測区間の終わり（打ち切り）で閉じる。
    閉じるより前に始まる E2 は同じエピソードの中の再立ち上がり（n_inner に数える）。観測区間をまたがない。
    戻り値: [{"s", "o"（最初の t0）, "end", "censored", "members": [E2 の添字]}]
    """
    eps = []
    i = 0
    rows = sorted(range(len(e2rows)), key=lambda j: e2rows[j]["s"])
    while i < len(rows):
        r0 = e2rows[rows[i]]
        iv = dy.interval_of(r0["o"])
        b = iv[1]
        end = _first_persistent_resume(dy, kind, r0["o"], b)
        members = [rows[i]]
        j = i + 1
        close = end if end is not None else b
        while j < len(rows) and e2rows[rows[j]]["s"] < close and dy.interval_of(e2rows[rows[j]]["o"]) == iv:
            members.append(rows[j])
            j += 1
        eps.append({"s": r0["s"], "o": r0["o"], "end": close, "censored": end is None, "members": members,
                    "n_inner": len(members) - 1})
        i = j
    return eps


# ---------------------------------------------------------------- 1 本の記録の停滞
def stalls(mid, cards):
    """mid: build_o1 の中間・cards: [(表示, 閉じた or None)]。

    戻り値: {"selfcheck_c0_matches_replay": bool, "dropped": {...},
             "E2": {"C0": [...], "C1": [...], "C2": [...]}, "E1": {"C0": [...], "C1": [...], "C2": [...]},
             "obs": [(a, b)]}
    E2 の行: s・o（t0）・end（S1-B1 の区間の終わり＝再開か区間の終わり）・len（再開までの長さ or None）・
    type（C0 だけ: "hand" / "silent"）・type3（C0: "C2" / "C1" / "neither"）・crossed（表示をまたいだ）・
    pre_display_hand（表示の直前まで手が動いていた）。
    """
    raw = cd.Day(mid)
    port = [(x[0], x[1]) for x in raw.c0()[0]]
    selfcheck = port == raw.replay_onsets
    spans = card_spans(cards)
    shown = card_shown(cards)
    fmid, dropped = drop_card_ops(mid, spans)
    dy = cd.Day(fmid)
    rows, _ = cd.day_rows(dy)
    cd.check_structure(dy, rows)
    presses_raw = raw.press
    displays = sorted(a for a, _ in cards)

    def crossed(s, e):
        return any(s <= a <= e for a, _ in cards) or any(a <= s <= b for a, b in shown)

    card_of = sorted((a, (b + CARD_AFTER_MS) if b is not None else a) for a, b in cards)

    def pre_hand(s, e):
        # 停滞が表示をまたぐ（表示が [s, e] に入る）か、カードを出している間に始まった（s がそのカードの区間に入る）とき、
        # そのカードの表示の前 10 秒に押下があるか
        for d, close in card_of:
            if (s <= d <= e) or (MUTATE != "prehandspan" and d <= s <= close):
                lo = bisect.bisect_left(presses_raw, d - PRE_DISPLAY_MS)
                hi = bisect.bisect_left(presses_raw, d)
                if hi > lo:
                    return True
        return False

    def ops_in(a, b):
        """[a, b] にどれかの操作（押下・ポインタのビン・フォーカスの移り）があるか（カードの区間は落としてある）。"""
        for ts in (dy.press, [p[0] for p in fmid["pointer"]], sorted(fmid["focus"])):
            i = bisect.bisect_left(ts, a)
            if i < len(ts) and ts[i] <= b:
                return True
        return False

    e2 = {}
    for k in ("C0", "C1", "C2"):
        lst = []
        for r in rows[k]:
            iv = dy.interval_of(r["o"])
            end = r["o"] + r["len"] if r["len"] is not None else iv[1]
            x = {"s": r["s"], "o": r["o"], "end": end, "len_total": (end - r["s"]) if r["len"] is not None else None,
                 "censored": r["len"] is None, "crossed": crossed(r["s"], end)}
            x["pre_display_hand"] = x["crossed"] and pre_hand(r["s"], end)
            if k == "C0":
                x["type"] = "hand" if ops_in(r["s"], r["o"]) else "silent"
                x["type3"] = "C2" if r["c2"] else "C1" if r["hit_c1"] else "neither"
            lst.append(x)
        e2[k] = lst
    e1 = {}
    for k in ("C0", "C1"):
        eps = link_e1(dy, k, e2[k])
        for ep in eps:
            first = e2[k][ep["members"][0]]
            ep["len_total"] = None if ep["censored"] else ep["end"] - ep["s"]
            ep["crossed"] = crossed(ep["s"], ep["end"])
            ep["pre_display_hand"] = ep["crossed"] and pre_hand(ep["s"], ep["end"])
            if k == "C0":
                ep["type"] = first["type"]
                ep["type3"] = first["type3"]
        e1[k] = eps
    # C2 の E1 は、最初の E2 が C2 である C0 の E1（C2 は C0 の部分集合・同じ s と t0）
    c2keys = {(r["s"], r["o"]) for r in e2["C2"]}
    e1["C2"] = [ep for ep in e1["C0"] if (ep["s"], ep["o"]) in c2keys]
    return {"selfcheck_c0_matches_replay": selfcheck, "dropped": dropped, "E2": e2, "E1": e1,
            "obs": list(dy.intervals), "day": dy}
