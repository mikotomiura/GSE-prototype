"""段 1 の節 K（腕のくじと 2 つの比べ）と節 R（鏡）の量を、記録から出す。

事前登録の草案（枝 docs/s1-prereg-adr060 の docs/preregistration-stage1.md）の S1-K2〜K6・S1-R2・R3。
空欄の値（§6）はすべて設定ファイルの 1 か所で受け、既定値を持たない（キーが無ければ止まる）。

読む行種: meta・feat（時刻だけ）・key（時刻・category・press）・shiori・probe_arm・probe_assignment・
realtime_label・day_question・mirror_trial・handmark_day・recording_pause・hook_health。
打鍵の本文は記録に無く、読まない。

版（`ANALYSIS_VERSION`）: s1-kr-2（2026-12-11・`.steering/20261211-s1-freeze-tools-2/`）。S1-K2 の欠けを
明示の 4 区間に、S1-K3 の行の無いカードを窓の終わりで閉じるように、S1-K5 の新しいカードを経験分布から
引くように変え、反転の区間・日の再標本・S1-K6 の最中／区切り・S1-R2 の日の再標本・S1-R3 の PAVA を足した。
s1-kr-3（2026-12-18・`.steering/20261211-s1-arms-power-sim/` 判断 7）: 反転の区間に、棄却された隣の格子点まで
広げた報告の区間 `reported`（[下端 − 刻み, 上端 ＋ 刻み]・水準は 1 − α）を足した。格子の端に届いたときと飛び飛びの
ときは None（印を読む）。判定（judge_k）は変えない。

標準ライブラリだけで書く（numpy に依らない・再現の環境を軽くする）。
"""

from __future__ import annotations

import bisect
import json
import math
import os
import random
import statistics
import subprocess
import tempfile
from collections import Counter
import sys
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# 設定（空欄の値はここだけで受ける）
# ---------------------------------------------------------------------------

#: τ の格子の時間の刻み（ms・S1-K5・2026-12-11 の判断 2）。
TAU_STEP_MS = 1000

#: 解析の版。結果に刻む（凍結の後の再現で、どの規則で数えたかを残す）。
ANALYSIS_VERSION = "s1-kr-3"

#: 設定のキー。どれも必須（既定値を持たない）。`None` を許すキーは判定の閾値だけで、
#: `None` なら判定をせず量だけを出す（値が §6 で埋まるまで）。
REQUIRED_KEYS = {
    "utc_offset_secs": int,
    "window_ms": int,  # L（S1-K2）
    "stall_gap_ms": int,  # g（S1-K4）
    "work_key_categories": (list, str),  # "all" か category の名の列（S1-K4）
    "intervention_margin_ms": list,  # [前, 後]（S1-K3 の余白）
    "incomplete_window": dict,  # 窓の欠け（S1-K2）: {"kind": "explicit", "feat_hole_ms": …}
    "new_card_rule": dict,  # 引き直しで新しく (a) になった機会のカードの長さ（S1-K5）
    "since_press_mid_ms": int,  # 最中と区切りの境（S1-K6・T 以前の最後の押下からの経過がこれ以下なら最中）
    "redraws": int,  # 無作為化検定の引き直しの回数（S1-K5）
    "alpha": float,  # 検定の水準（草案 S1-K5 は 0.05）
    "delta_k1_ms": (int, float, type(None)),
    "delta_k2": (int, float, type(None)),
    "n_k": (int, type(None)),
    "mirror_live_bits": int,  # 常時の設定の b（S1-R2・草案は 2）
    "mirror_live_window_ms": int,  # 常時の設定の窓（草案は 2000）
    "epsilon_r": (int, float, type(None)),
    "n_r": (int, type(None)),
}

KEY_CATEGORIES = {
    "alphabetic", "numeric", "punctuation", "sentence_punctuation", "tab", "backspace", "delete",
    "space", "enter", "navigation", "modifier", "function", "escape", "other",
}

#: 手跡の日の種類（`handmark_day.assigned`）→ 層（草案 S1-K5: 後期の初日は on に数える）。
#: 行の無い日は "none"、それ以外の値（after・unknown）はその名の層にして、そのまま出す。
DAY_KIND = {"before": "pre", "late_first": "on", "on": "on", "off": "off"}

DAY_CUTOFF_HOUR = 4


def load_config(path: str | Path) -> dict:
    cfg = json.loads(Path(path).read_text(encoding="utf-8"))
    return check_config(cfg)


def check_config(cfg: dict) -> dict:
    missing = [k for k in REQUIRED_KEYS if k not in cfg]
    if missing:
        raise SystemExit(f"設定に無いキー（既定値は持たない）: {missing}")
    extra = [k for k in cfg if k not in REQUIRED_KEYS and not k.startswith("_")]
    if extra:
        raise SystemExit(f"知らないキー: {extra}")
    for k, ty in REQUIRED_KEYS.items():
        v = cfg[k]
        if isinstance(v, bool) or not isinstance(v, ty):
            raise SystemExit(f"{k} の型が違う（空欄のまま回していないか）: {v!r}")
    for k in ("window_ms", "stall_gap_ms", "redraws"):
        if cfg[k] <= 0:
            raise SystemExit(f"{k} は正の数: {cfg[k]}")
    if cfg["window_ms"] % TAU_STEP_MS:
        # τ の格子（−L〜＋L を 1 秒おき）が L に届くように（/cross-review の Codex LOW）
        raise SystemExit(f"window_ms は {TAU_STEP_MS} の倍数: {cfg['window_ms']}")
    if cfg["since_press_mid_ms"] < 0:
        raise SystemExit(f"since_press_mid_ms は 0 以上: {cfg['since_press_mid_ms']}")
    if not 0 < cfg["alpha"] < 1:
        raise SystemExit(f"alpha は 0 と 1 の間: {cfg['alpha']}")
    cats = cfg["work_key_categories"]
    if isinstance(cats, str):
        if cats != "all":
            raise SystemExit(f"work_key_categories は \"all\" か列: {cats}")
    elif not cats or any(c not in KEY_CATEGORIES for c in cats):
        raise SystemExit(f"work_key_categories に知らない category: {cats}")
    m = cfg["intervention_margin_ms"]
    if len(m) != 2 or any(not isinstance(x, int) or x < 0 for x in m):
        raise SystemExit(f"intervention_margin_ms は [前, 後] の 0 以上の整数: {m}")
    iw = cfg["incomplete_window"]
    if (iw.get("kind") != "explicit" or set(iw) != {"kind", "feat_hole_ms"}
            or not isinstance(iw["feat_hole_ms"], int) or isinstance(iw["feat_hole_ms"], bool)
            or iw["feat_hole_ms"] <= 0):
        raise SystemExit(f"incomplete_window は {{\"kind\": \"explicit\", \"feat_hole_ms\": 正の整数}}: {iw}")
    rule = cfg["new_card_rule"]
    if rule.get("kind") == "empirical_random":
        if set(rule) != {"kind"}:
            raise SystemExit(f"new_card_rule empirical_random に余分なキー: {rule}")
    elif rule.get("kind") == "fixed_ms":
        if (set(rule) != {"kind", "ms"} or not isinstance(rule["ms"], int)
                or isinstance(rule["ms"], bool) or rule["ms"] < 0):
            raise SystemExit(f"new_card_rule fixed_ms は ms（0 以上の整数）を持つ: {rule}")
    else:
        raise SystemExit(f"new_card_rule の kind は empirical_random か fixed_ms: {rule}")
    return cfg


def local_day(ts_ms: int, utc_offset_secs: int) -> int:
    """`src-tauri/src/eh3.rs` の `local_day` と同じ（現地の 4:00 区切り）。"""
    local_secs = ts_ms // 1000 + utc_offset_secs
    return (local_secs - DAY_CUTOFF_HOUR * 3600) // 86400


# ---------------------------------------------------------------------------
# 記録
# ---------------------------------------------------------------------------


@dataclass
class Records:
    feat_ts: list = field(default_factory=list)
    #: (時刻, category)。押下だけ。
    presses: list = field(default_factory=list)
    #: (時刻, on)
    shiori: list = field(default_factory=list)
    #: probe_arm の行（dict）
    arms: list = field(default_factory=list)
    #: probe_assignment（probe_id → (予定の時刻, 層, debug)）
    assigned: dict = field(default_factory=dict)
    #: realtime_label（probe_id → 最初の閉じた時刻）
    label_ts: dict = field(default_factory=dict)
    #: realtime_label の skip_reason（probe_id → 最初の行の値）。差し替え（superseded）と終了・一時停止（ended）は本人の閉じた時刻でない
    label_skip: dict = field(default_factory=dict)
    #: 一時停止を始めた時刻（`recording_pause` の `paused: true`）
    pause_on: list = field(default_factory=list)
    #: 一時停止の区間 [paused: true, 次の paused: false]（無ければそのファイルの終わり）。半開区間 [a, b + 1) で持つ
    pause_spans: list = field(default_factory=list)
    #: フックの停止の区間 [alive: false, 次の alive: true]（無ければそのファイルの終わり）。半開区間 [a, b + 1)
    hook_dead_spans: list = field(default_factory=list)
    #: ファイルごとの (最初の feat 行, 最後の feat 行)。feat 行の無いファイルは入れない（S1-K2 の記録の端）
    file_feat_bounds: list = field(default_factory=list)
    #: ファイルごとの (始まり, 終わり)（meta の session_start と、最後の行の時刻か session_end）
    file_bounds: list = field(default_factory=list)
    #: ファイルごとの meta の o1_install_id（無ければ None・人をまたいで混ぜないための印）
    file_install_ids: list = field(default_factory=list)
    #: day_question の (出した時刻, 閉じた時刻)
    day_cards: list = field(default_factory=list)
    mirror: list = field(default_factory=list)
    #: しおりのメモの欄を開いていた区間（open_ts, t）。shiori_memo の行（配る前の条件 16）
    memo: list = field(default_factory=list)
    #: 現地の日 → handmark_day の assigned（日ごとに最後の行）
    handmark_day: dict = field(default_factory=dict)
    skipped_lines: int = 0


def read_records(paths: list[str | Path]) -> Records:
    rec = Records()
    hm_last: dict = {}
    for fi, p in enumerate(paths):
        f_start = None
        f_last = None
        f_iid = None
        f_pause: list = []
        f_hook: list = []
        f_feat: list = []
        with open(p, encoding="utf-8", errors="strict") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    v = json.loads(line)
                except json.JSONDecodeError:
                    rec.skipped_lines += 1
                    continue
                ty = v.get("type")
                for tk in ("t", "ts"):
                    if isinstance(v.get(tk), int):
                        f_last = v[tk] if f_last is None else max(f_last, v[tk])
                if ty == "meta":
                    if isinstance(v.get("session_start"), int) and f_start is None:
                        f_start = v["session_start"]
                    if isinstance(v.get("session_end"), int):
                        f_last = v["session_end"] if f_last is None else max(f_last, v["session_end"])
                    if v.get("o1_install_id") and f_iid is None:
                        f_iid = str(v["o1_install_id"])
                elif ty == "recording_pause":
                    if v.get("paused") is True:
                        rec.pause_on.append(int(v["t"]))
                    f_pause.append((int(v["t"]), v.get("paused") is True))
                elif ty == "hook_health":
                    f_hook.append((int(v["t"]), v.get("alive") is False))
                elif ty == "feat":
                    rec.feat_ts.append(int(v["t"]))
                    f_feat.append(int(v["t"]))
                elif ty == "key":
                    if v.get("press") is True:
                        rec.presses.append((int(v["t"]), str(v.get("category", "other"))))
                elif ty == "shiori":
                    rec.shiori.append((int(v["t"]), bool(v["on"])))
                elif ty == "probe_arm":
                    rec.arms.append({**v, "_file": fi})
                elif ty == "probe_assignment":
                    rec.assigned[v["probe_id"]] = (
                        int(v["scheduled_ts"]), v.get("stratum"), bool(v.get("debug", False)), fi)
                elif ty == "realtime_label":
                    pid = v.get("probe_id")
                    if pid is not None and pid not in rec.label_ts:
                        rec.label_ts[pid] = int(v["ts"])
                        rec.label_skip[pid] = str(v.get("skip_reason", ""))
                elif ty == "day_question":
                    rec.day_cards.append((int(v["shown_ts"]), int(v["t"])))
                elif ty == "mirror_trial":
                    rec.mirror.append(v)
                elif ty == "shiori_memo":
                    rec.memo.append((int(v["open_ts"]), int(v["t"])))
                elif ty == "handmark_day":
                    t = int(v["t"])
                    d = int(v["day"])
                    if d not in hm_last or t >= hm_last[d][0]:
                        hm_last[d] = (t, str(v["assigned"]))
        if f_start is None:
            # ★ ファイルの終わりで閉じるカードの終端が決まらない（/cross-review 2 巡目の両者一致）
            raise SystemExit("meta の session_start の無い記録がある（壊れた記録を外して回す）")
        f_end = max(f_start, f_last or f_start)
        rec.file_bounds.append((f_start, f_end))  # 入力の順（fi）
        rec.file_install_ids.append(f_iid)
        rec.pause_spans.extend(on_off_spans(f_pause, f_end))
        rec.hook_dead_spans.extend(on_off_spans(f_hook, f_end))
        if f_feat:
            rec.file_feat_bounds.append((min(f_feat), max(f_feat)))
    rec.feat_ts.sort()
    rec.pause_on.sort()
    rec.pause_spans.sort()
    rec.hook_dead_spans.sort()
    starts = [a for a, _ in rec.file_bounds]
    if len(set(starts)) != len(starts):
        # ★ 同じ記録の二重（/cross-review 2 巡目）。ローテートの数 ms の重なりは受ける（順と重なりの契約は
        #   gse-replay の order_inputs が持つ。ここで別の規則を作らない）
        raise SystemExit("session_start の同じ記録が 2 本ある（同じ記録を二重に渡していないか）")
    rec.presses.sort()
    rec.shiori.sort()
    rec.arms.sort(key=lambda a: (int(a["scheduled_ts"]), str(a["stratum"])))
    rec.handmark_day = {d: a for d, (_, a) in hm_last.items()}
    return rec


def on_off_spans(events: list[tuple[int, bool]], f_end: int) -> list[tuple[int, int]]:
    """1 つのファイルの (時刻, 始まりか) の列を、始まりから次の終わりまでの半開区間 [a, b + 1) にする。

    終わりの無い始まりはファイルの終わりで閉じる。始まりの重ね（true の後の true）は最初を採る。"""
    out = []
    start = None
    for t, on in sorted(events, key=lambda e: e[0]):
        if on and start is None:
            start = t
        elif not on and start is not None:
            out.append((start, max(start, t) + 1))
            start = None
    if start is not None:
        out.append((start, max(start, f_end) + 1))
    return out


#: 記録の端の区間の外側の果て。
FAR = 2**62

#: S1-K2 の明示の欠けの区間の種類（判断 3 の (1)〜(4)）。
MISSING_KINDS = ("pause", "feat_hole", "record_edge", "hook_dead")


def merge_half_open(spans: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[list[int]] = []
    for a, b in sorted(spans):
        if b <= a:
            continue
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


def missing_intervals(rec: "Records", feat_hole_ms: int) -> dict:
    """S1-K2 の欠け（2026-12-11・判断 3）。種類ごとに、重なりをまとめた半開区間 [a, b) の列。

    - pause: `recording_pause` の `paused: true` から次の `false` まで（無ければファイルの終わり）。
    - feat_hole: 時刻順の `feat` 行の隣り合う差が `feat_hole_ms` 以上の開いた区間 (前, 次)。
      開いた区間 (a, b) と窓 [T, T + L) の重なりの条件は、半開区間 [a, b) と同じ（T < b かつ a < T + L）。
    - record_edge: 最初の `feat` 行より前・最後の `feat` 行より後・記録のファイルの間（あるファイルの最後の
      `feat` 行から次のファイルの最初の `feat` 行まで・差の長さによらない。アプリの終了から起動まで・
      2026-12-11 の研究者の選択）。日をまたぐローテートの境も入る（1 日に 1 回ほど・保守の側）。
    - hook_dead: `hook_health` の `alive: false` から次の `alive: true` まで（無ければファイルの終わり）。
    """
    ts = sorted(set(rec.feat_ts))
    if ts:
        edge = [(-FAR, ts[0]), (ts[-1], FAR)]
        fb = sorted(rec.file_feat_bounds)
        for (_, last), (first, _) in zip(fb, fb[1:]):
            if last < first:  # ローテートの数 ms の重なりは切れ目でない
                edge.append((last, first))
        holes = [(a, b) for a, b in zip(ts, ts[1:]) if b - a >= feat_hole_ms]
    else:
        edge = [(-FAR, FAR)]
        holes = []
    return {"pause": merge_half_open(rec.pause_spans), "feat_hole": merge_half_open(holes),
            "record_edge": merge_half_open(edge), "hook_dead": merge_half_open(rec.hook_dead_spans)}


def overlaps_any(lo: int, hi: int, spans: list[tuple[int, int]], starts: list[int]) -> bool:
    """[lo, hi) が、まとめた半開区間の列のどれかと重なるか。"""
    k = bisect.bisect_left(starts, hi) - 1
    return k >= 0 and spans[k][1] > lo


def intervention_spans(rec: Records, margin: list[int], window_ms: int) -> list[tuple[int, int]]:
    """S1-K3 の介入の操作の区間（余白を足して、重なりをまとめる）。

    - (a) のカード: `probe_arm.t` から同じ `probe_id` の `realtime_label.ts` まで。閉じた行の無いカード
      （一時停止で下ろされた・終了で消えた）は、その機会の窓の終わり（`scheduled_ts` ＋ L）・次の一時停止の
      始まり・そのファイルの終わり・次の記録の始まりの早いほうで閉じる（S1-K3「窓の終わりまで」・2026-12-11
      の判断 2。/cross-review の両者一致 HIGH: 果てまで延ばすと、後の機会の打鍵がすべて落ちる）。
    - 腕の行の無いプローブのカード（腕の無い版・確かめ用）: `probe_assignment.scheduled_ts` から閉じた時刻まで
      （閉じた行が無ければ上と同じ規則）。
    - 日の終わりの問い: 出した時刻から閉じた時刻まで。
    - 鏡の課題: 試行ごとに `trial_t0` から `t` まで（飛ばした試行は `trial_t0` が無いので数えない）。
    - しおりのメモの欄: `shiori_memo` の `open_ts` から `t` まで（欄で打った打鍵を作業の打鍵に数えない・条件 16）。
    """
    before, after = margin
    far = 2**62

    all_starts = sorted(a for a, _ in rec.file_bounds)

    def close_of(pid: str, start: int, fi: int, sched: int) -> int:
        if pid in rec.label_ts:
            return rec.label_ts[pid]
        # ★ その機会の窓の終わり（判断 2）・カードの行のあるファイルの終わり・次の記録の始まり
        #   （/cross-review 2 巡目）・次の一時停止の早いほう
        end = max(start, min(rec.file_bounds[fi][1], sched + window_ms))
        k = bisect.bisect_right(all_starts, start)
        if k < len(all_starts):
            end = min(end, max(start, all_starts[k]))
        k = bisect.bisect_right(rec.pause_on, start)
        if k < len(rec.pause_on):
            end = min(end, rec.pause_on[k])
        return end

    spans = []
    armed_ids = set()
    for a in rec.arms:
        if a.get("arm") == "ask" and a.get("probe_id") is not None:
            pid = a["probe_id"]
            armed_ids.add(pid)
            spans.append((int(a["t"]), close_of(pid, int(a["t"]), a["_file"], int(a["scheduled_ts"]))))
    for pid, (sched, _st, _dbg, fi) in rec.assigned.items():
        if pid not in armed_ids:
            spans.append((sched, close_of(pid, sched, fi, sched)))
    spans.extend(rec.day_cards)
    spans.extend(rec.memo)
    for m in rec.mirror:
        if m.get("trial_t0") is not None:
            spans.append((int(m["trial_t0"]), int(m["t"])))
    spans = sorted((max(0, a - before), min(far, b + after)) for a, b in spans if b >= a)
    merged: list[list[int]] = []
    for a, b in spans:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return [(a, b) for a, b in merged]


def in_spans(t: int, spans: list[tuple[int, int]], starts: list[int]) -> bool:
    k = bisect.bisect_right(starts, t) - 1
    return k >= 0 and spans[k][0] <= t <= spans[k][1]




# ---------------------------------------------------------------------------
# 機会ごとの結果（S1-K2・K4）
# ---------------------------------------------------------------------------


@dataclass
class Outcomes:
    """記録から、時刻だけで決まる結果の量を出す（鋭い帰無の下で腕によらない）。"""

    rec: Records
    cfg: dict

    def __post_init__(self):
        cfg = self.cfg
        self.missing = missing_intervals(self.rec, cfg["incomplete_window"]["feat_hole_ms"])
        self.missing_starts = {k: [a for a, _ in v] for k, v in self.missing.items()}
        self.spans = intervention_spans(self.rec, cfg["intervention_margin_ms"], cfg["window_ms"])
        self.span_starts = [a for a, _ in self.spans]
        cats = cfg["work_key_categories"]
        keep = (lambda c: True) if cats == "all" else (lambda c, s=set(cats): c in s)
        self.work = [t for t, c in self.rec.presses
                     if keep(c) and not in_spans(t, self.spans, self.span_starts)]
        self.shiori_on = [t for t, on in self.rec.shiori if on]
        #: S1-K6 の最中／区切り: 押下は全キー・介入の区間の内外を問わない
        self.press_ts = [t for t, _ in self.rec.presses]
        self._memo: dict = {}

    def overlap(self, lo: int, hi: int) -> int:
        """[lo, hi) と介入の区間（閉区間の端を含めて長さで数える）の重なりの長さ。"""
        k = max(0, bisect.bisect_right(self.span_starts, lo) - 1)
        tot = 0
        while k < len(self.spans) and self.spans[k][0] < hi:
            a, b = self.spans[k]
            tot += max(0, min(b, hi) - max(a, lo))
            k += 1
        return tot

    def missing_kinds(self, t0: int) -> list[str]:
        """窓 [T, T + L) と重なる明示の欠けの区間の種類（空なら使える窓・S1-K2）。"""
        hi = t0 + self.cfg["window_ms"]
        return [k for k in MISSING_KINDS
                if overlaps_any(t0, hi, self.missing[k], self.missing_starts[k])]

    def usable(self, t0: int) -> bool:
        return not self.missing_kinds(t0)

    def since_press_class(self, t0: int) -> str:
        """S1-K6: T 以前の最後の押下からの経過が `since_press_mid_ms` 以下なら最中、それ以外（押下なし含む）は区切り。"""
        k = bisect.bisect_right(self.press_ts, t0)
        if k == 0:
            return "boundary"
        return "mid" if t0 - self.press_ts[k - 1] <= self.cfg["since_press_mid_ms"] else "boundary"

    def of(self, t0: int) -> dict:
        if t0 in self._memo:
            return self._memo[t0]
        L = self.cfg["window_ms"]
        g = self.cfg["stall_gap_ms"]
        lo = bisect.bisect_left(self.work, t0)
        hi = bisect.bisect_left(self.work, t0 + L)
        pts = [t0, *self.work[lo:hi], t0 + L]
        stall = sum(b - a for a, b in zip(pts, pts[1:]) if b - a >= g)
        first = (self.work[lo] - t0) if lo < hi else L
        s_lo = bisect.bisect_left(self.shiori_on, t0)
        bookmark = 1 if s_lo < len(self.shiori_on) and self.shiori_on[s_lo] < t0 + L else 0
        # 感度（S1-K3「答える操作の時間」）: 窓に重なる介入の区間の長さと、それを除いて数え直した止まりの総長
        overlap = self.overlap(t0, t0 + L)
        stall_excl = sum((b - a) - self.overlap(a, b) for a, b in zip(pts, pts[1:]) if b - a >= g)
        r = {"stall_ms": stall, "bookmark": bookmark, "first_press_ms": first,
             "intervention_overlap_ms": overlap, "stall_excl_intervention_ms": stall_excl}
        self._memo[t0] = r
        return r


# ---------------------------------------------------------------------------
# 推定量・無作為化検定・反転の区間・日の再標本（S1-K5）
# ---------------------------------------------------------------------------

#: 結果の量と、どの比べで主か。
OUTCOMES = ("stall_ms", "bookmark", "first_press_ms", "intervention_overlap_ms",
            "stall_excl_intervention_ms")
PRIMARY = {("ask", "stall_ms"), ("invite", "bookmark")}
COMPARISONS = ("ask", "invite")

#: 反転の区間を出す量（S1-K4 の主と副）。格子は script に固定する（事前登録 S1-K5・2026-12-11 の判断 2）。
INTERVAL_OUTCOMES = ("stall_ms", "bookmark", "first_press_ms")
#: 時間の量の格子の刻み（ms）は `TAU_STEP_MS`（設定の検査でも使うので上に置く）。範囲は −L〜＋L。
#: 割合の量（しおり）の格子: −1〜＋1 を 0.01 おき。
TAU_PROP_STEPS = 100

#: 日の再標本（S1-E5 の形・L ＝ 1 の巡回 ＝ 日を復元抽出）。
BOOT_REPS = 500
BOOT_MIN_VALID = 100
#: 日が 2 つ未満なら日の再標本の区間を出さない。
BOOT_MIN_DAYS = 2

Z95 = 1.959963984540054


def tau_grid(o: str, window_ms: int) -> list[float]:
    if o == "bookmark":
        return [i / TAU_PROP_STEPS for i in range(-TAU_PROP_STEPS, TAU_PROP_STEPS + 1)]
    n = window_ms // TAU_STEP_MS
    return [float(i * TAU_STEP_MS) for i in range(-n, n + 1)]


def day_kind(ts: int, rec: Records, utc_offset_secs: int) -> str:
    a = rec.handmark_day.get(local_day(ts, utc_offset_secs))
    if a is None:
        return "none"
    return DAY_KIND.get(a, a)


def weighted_delta(units: list[tuple[str, str, float]], arm: str) -> dict:
    """Δ = Σ_s w_s（腕の平均_s − (c) の平均_s）。units は (層, 腕, 結果)。

    w_s は層 s の 2 つの腕の機会の数 ÷ 入った層の和。片方の腕が 0 の層は入れない。
    """
    by: dict = {}
    for s, a, y in units:
        if a in (arm, "none"):
            by.setdefault(s, {arm: [], "none": []})[a].append(y)
    used = {s: v for s, v in by.items() if v[arm] and v["none"]}
    total = sum(len(v[arm]) + len(v["none"]) for v in used.values())
    if total == 0:
        return {"delta": None, "strata": {}, "n": 0}
    delta = 0.0
    strata = {}
    for s, v in sorted(used.items()):
        n = len(v[arm]) + len(v["none"])
        d = sum(v[arm]) / len(v[arm]) - sum(v["none"]) / len(v["none"])
        strata[s] = {"w": n / total, "diff": d, f"n_{arm}": len(v[arm]), "n_none": len(v["none"])}
        delta += n / total * d
    return {"delta": delta, "strata": strata, "n": total,
            "dropped_strata": sorted(set(by) - set(used))}


def p_two_sided(observed: float, null: list[float | None]) -> float | None:
    """両側の p（引き直しの統計量の絶対値が観測の絶対値以上の割合・(1 + 数) / (1 + 回数)）。

    引き直しのどれかで統計量が定まらない（ある腕の機会が 0）なら `None`（p を出さない・fail-closed。
    /cross-review の Codex HIGH: None を分母にだけ入れると p が小さく出る）。"""
    if any(x is None for x in null):
        return None
    tol = 1e-9 * max(1.0, abs(observed))
    c = sum(1 for x in null if x is not None and abs(x) >= abs(observed) - tol)
    return (1 + c) / (1 + len(null))


def p_tau(tau: float, d_obs: float, r_obs: float, dys: list[float], drs: list[float]) -> float:
    """反転の p(τ)（2026-12-11・判断 2: 比べる腕だけに τ・もう片方の腕は効果 0）。

    y0 ＝ y − τ r（r は記録の腕が比べる腕なら 1）。観測 T(τ) ＝ D_y − τ D_r（記録の腕で D_r ＝ 1）、
    引き直し k の T_k(τ) ＝ D_y,k − τ D_r,k（重みは腕の数だけで決まるので τ の 1 次式）。
    τ ＝ 0 で `p_two_sided` と一致する（同じ許容の幅）。"""
    t = d_obs - tau * r_obs
    at = abs(t)
    tol = 1e-9 * max(1.0, at)
    c = sum(1 for a, b in zip(dys, drs) if abs(a - tau * b) >= at - tol)
    return (1 + c) / (1 + len(dys))


def invert(grid: list[float], d_obs: float, r_obs: float, dys: list[float], drs: list[float],
           alpha: float) -> dict:
    """p(τ) ≥ α の格子の点の最小と最大。飛び飛び・格子の端に届いたら印を立てる。"""
    acc = [i for i, tau in enumerate(grid) if p_tau(tau, d_obs, r_obs, dys, drs) >= alpha]
    meta = {"grid": [grid[0], grid[-1], grid[1] - grid[0]], "accepted_points": len(acc)}
    if not acc:
        return {"lo": None, "hi": None, "noncontiguous": False, "at_grid_edge": False, **meta}
    return {"lo": grid[acc[0]], "hi": grid[acc[-1]],
            "noncontiguous": acc[-1] - acc[0] + 1 != len(acc),
            "at_grid_edge": acc[0] == 0 or acc[-1] == len(grid) - 1, **meta}


def day_sums(units: list[tuple[str, str, float]], arm: str) -> dict:
    """1 日の (層, 腕, 結果) を、層ごとの [腕の和, 腕の数, (c) の和, (c) の数] にまとめる。"""
    out: dict = {}
    for s, a, y in units:
        if a == arm:
            v = out.setdefault(s, [0.0, 0, 0.0, 0])
            v[0] += y
            v[1] += 1
        elif a == "none":
            v = out.setdefault(s, [0.0, 0, 0.0, 0])
            v[2] += y
            v[3] += 1
    return out


def delta_of_sums(parts: list[dict]) -> float | None:
    """日ごとの和を足し合わせた `weighted_delta` の Δ（同じ重み・同じ層の落とし方）。"""
    tot: dict = {}
    for part in parts:
        for s, v in part.items():
            t = tot.setdefault(s, [0.0, 0, 0.0, 0])
            t[0] += v[0]
            t[1] += v[1]
            t[2] += v[2]
            t[3] += v[3]
    used = [v for v in tot.values() if v[1] and v[3]]
    total = sum(v[1] + v[3] for v in used)
    if total == 0:
        return None
    return sum((v[1] + v[3]) / total * (v[0] / v[1] - v[2] / v[3]) for v in used)


def day_bootstrap(units: list, arm: str, o: str, utc_offset_secs: int, point: float,
                  tag: str) -> dict:
    """日（現地の 4 時区切り）を単位に復元抽出する再標本（S1-E5・L ＝ 1）の正規近似の 95% 区間（感度）。

    Δ が定まらない再標本は捨てて数え、残りが BOOT_MIN_VALID 未満なら区間を出さない。"""
    days: dict = {}
    for s, a, y, ts in units:
        days.setdefault(local_day(ts, utc_offset_secs), []).append((s, a, y[o]))
    keys = sorted(days)
    agg = {k: day_sums(v, arm) for k, v in days.items()}
    rng = random.Random(tag)
    vals = []
    dropped = 0
    for _ in range(BOOT_REPS):
        pick = [keys[rng.randrange(len(keys))] for _ in keys]
        d = delta_of_sums([agg[k] for k in pick])
        if d is None:
            dropped += 1
        else:
            vals.append(d)
    res = {"reps": BOOT_REPS, "valid": len(vals), "dropped": dropped, "days": len(keys)}
    # ★ 日が 1 つなら再標本は全部同じで、幅 0 の区間が出る（/cross-review の Claude MEDIUM）
    if len(vals) < BOOT_MIN_VALID or len(keys) < BOOT_MIN_DAYS:
        return {**res, "interval": None}
    sd = statistics.stdev(vals)
    return {**res, "sd": sd, "interval": [point - Z95 * sd, point + Z95 * sd]}


def compare(obs_units: list, null_units: list | None, rmap: dict, arm: str, o: str, cfg: dict,
            tag: str) -> dict:
    """1 つの比べ（腕 X 対 (c)）と 1 つの量の Δ・p・反転の区間・日の再標本。

    units は (日の種類, 腕, 結果の dict, 予定の時刻)。`rmap` は予定の時刻 → 記録の腕（その層）。"""
    obs = weighted_delta([(s, a, y[o]) for s, a, y, _ in obs_units], arm)
    entry = {"primary": (arm, o) in PRIMARY, **obs}
    if obs["delta"] is None:
        return entry
    if o in INTERVAL_OUTCOMES:
        entry["day_bootstrap"] = day_bootstrap(obs_units, arm, o, cfg["utc_offset_secs"],
                                               obs["delta"], tag)
    if null_units is None:
        return entry
    dys = []
    drs = []
    for nu in null_units:
        dys.append(weighted_delta([(s, a, y[o]) for s, a, y, _ in nu], arm)["delta"])
        if o in INTERVAL_OUTCOMES:
            drs.append(weighted_delta([(s, a, 1.0 if rmap.get(ts) == arm else 0.0)
                                       for s, a, _, ts in nu], arm)["delta"])
    entry["p"] = p_two_sided(obs["delta"], dys)
    entry["redraws_without_delta"] = sum(1 for x in dys if x is None)
    if o in INTERVAL_OUTCOMES and entry["p"] is not None:
        r_obs = weighted_delta([(s, a, 1.0 if a == arm else 0.0) for s, a, _, _ in obs_units],
                               arm)["delta"]
        entry["interval"] = invert(tau_grid(o, cfg["window_ms"]), obs["delta"], r_obs, dys, drs,
                                   cfg["alpha"])
        entry["interval"]["reported"] = reported_interval(entry["interval"])
    return entry


def reported_interval(iv: dict) -> list[float] | None:
    """報告する 1 − α の区間（S1-K5・判断 7）: 棄却された隣の格子点まで広げた [下端 − 刻み, 上端 ＋ 刻み]。
    真の受け入れの境は隣の格子点との間のどこにでもありうるため（judge_k の「内側」と同じ広げ方）。
    格子の端に届いたとき（外側が棄却されたか分からない）と飛び飛びのときは None にし、印を読ませる。"""
    if iv.get("lo") is None or iv.get("at_grid_edge") or iv.get("noncontiguous"):
        return None
    step = iv["grid"][2]
    return [iv["lo"] - step, iv["hi"] + step]


def null_deltas(null_units: list, arm: str, o: str) -> list:
    return [weighted_delta([(s, a, y[o]) for s, a, y, _ in nu], arm)["delta"] for nu in null_units]


def opportunity_units(opps: list[tuple[int, str, str]], out: Outcomes, rec: Records,
                      cfg: dict, stratum: str, tally: dict | None = None) -> list:
    """機会 (予定の時刻, 層, 腕) のうち `stratum` のものを、使える窓だけ (日の種類, 腕, 結果, 予定の時刻) にする。

    `tally` を渡すと、除いた数を腕ごと（`by_arm`）と区間の種類ごと（`by_kind`）に数える。"""
    units = []
    for ts, st, arm in opps:
        if st != stratum:
            continue
        kinds = out.missing_kinds(ts)
        if kinds:
            if tally is not None:
                tally["by_arm"][arm] = tally["by_arm"].get(arm, 0) + 1
                for k in kinds:
                    tally["by_kind"].setdefault(k, {}).setdefault(arm, 0)
                    tally["by_kind"][k][arm] += 1
            continue
        units.append((day_kind(ts, rec, cfg["utc_offset_secs"]), arm, out.of(ts), ts))
    return units


def empirical_lengths(rec: Records) -> list[int]:
    """S1-K5 の新しいカードの長さの経験分布（2026-12-11・判断 5）: 無作為の層・(a)・閉じた行のあるカードの
    `realtime_label.ts − probe_arm.t`（0 以上）。

    ★ 差し替えで閉じたカード（superseded）は本人の閉じた時刻でないので除く（再生の `recorded_close` と同じ・
      /cross-review）。終了・一時停止で下ろしたカード（ended・2026-12-09）も同じ理由で除く。
      期限で下ろしたカード（expired）は、答えないカードが実際に開いていた長さなので入れる。"""
    out = [rec.label_ts[a["probe_id"]] - int(a["t"]) for a in rec.arms
           if a.get("stratum") == "random" and a.get("arm") == "ask"
           and a.get("probe_id") in rec.label_ts
           and rec.label_skip.get(a["probe_id"]) not in ("superseded", "ended")]
    return sorted(x for x in out if x >= 0)


def card_args(rec: Records, rule: dict, workdir: str) -> tuple[list[str], list[int] | None]:
    """`gse-replay` に渡す新しいカードの規則の引数と、経験分布なら長さの列。"""
    if rule["kind"] == "fixed_ms":
        return ["--arm-new-card-ms", str(rule["ms"])], None
    dist = empirical_lengths(rec)
    if not dist:
        raise SystemExit("new_card_rule empirical_random: 無作為の層の閉じた (a) のカードが記録に無い")
    fd, path = tempfile.mkstemp(prefix="new-card-dist-", suffix=".json", dir=workdir)  # 0600
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(dist, fh)
    return ["--arm-new-card-dist", path], dist


# ---------------------------------------------------------------------------
# 引き直し（道具 1 を呼ぶ）
# ---------------------------------------------------------------------------

#: 1 回の gse-replay の呼び出しで引き直す回数（出力の大きさを抑える）。
REDRAW_BATCH = 500


def replay_redraws(replay_bin: str, paths: list[str], cfg: dict, seed: int, k: int,
                   card: list[str], dist: list[int] | None
                   ) -> tuple[list[list[tuple[int, str, str]]], list[int], dict]:
    """`gse-replay --probes --arm-seed` を回し、種ごとの機会の列と、開いているカードで抑止された数を返す。"""
    draws: list = []
    card_open: list = []
    meta: dict = {}
    allowed = set(dist) if dist is not None else None
    new_total = 0
    new_outside = 0
    done = 0
    while done < k:
        n = min(REDRAW_BATCH, k - done)
        cmd = [replay_bin, *paths, "--probes", "--utc-offset-secs", str(cfg["utc_offset_secs"]),
               "--arm-seed", str(seed + done), "--arm-redraws", str(n), *card]
        r = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if r.returncode != 0:
            raise SystemExit(f"gse-replay が失敗した（終了 {r.returncode}）: {r.stderr.strip()[-400:]}")
        rep = json.loads(r.stdout)
        if rep.get("mode") != "arm_redraw":
            raise SystemExit("gse-replay の出力が arm_redraw でない")
        if not meta:
            meta = {k2: rep.get(k2) for k2 in ("replay_version", "arbiter_version", "base_phase_ms",
                                                "base_mismatches", "new_card_ms",
                                                "new_card_dist_len")}
            meta["recorded_opportunities"] = len(rep["recorded"])
        for d in rep["draws"]:
            draws.append([(o["scheduled_ts"], o["stratum"], o["arm"]) for o in d["opportunities"]])
            card_open.append(len(d["card_open_suppressed"]))
            if allowed is not None:
                nc = d.get("new_cards")
                if nc is None:
                    raise SystemExit("gse-replay の出力に new_cards が無い（長さの列を渡したのに）")
                new_total += len(nc)
                new_outside += sum(1 for c in nc if c["ms"] not in allowed)
        done += n
    if allowed is not None:
        # ★ 新しいカードの長さがすべて渡した列の値か（規則を出力の外から確かめる・v2）
        meta["new_cards_total"] = new_total
        meta["new_cards_outside_dist"] = new_outside
        if new_outside:
            raise SystemExit(f"gse-replay の新しいカードの長さが列の外にある: {new_outside} 枚")
    return draws, card_open, meta


def arms_reproduced(replay_bin: str, paths: list[str], cfg: dict, rec: Records,
                    card: list[str]) -> tuple[bool, int]:
    """元の鍵で引き直しの経路を通し、記録の腕の行（層・予定の時刻・腕）がそのまま出るかを見る。

    ★ 引き直しの分布は、この経路が記録を再現するときだけ意味を持つ（/cross-review の両者一致 HIGH:
      `base_mismatches` は抑止の行の欠けも数えるので、それだけでは止めない）。食い違った機会の数も返す。
      新しいカードの規則は引き直しと同じものを渡す。"""
    cmd = [replay_bin, *paths, "--probes", "--utc-offset-secs", str(cfg["utc_offset_secs"]),
           "--arm-recorded-key", *card]
    r = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if r.returncode != 0:
        raise SystemExit(f"gse-replay が失敗した（終了 {r.returncode}）: {r.stderr.strip()[-400:]}")
    # ★ 多重度も比べる（集合にすると、記録の重複した腕の行を見逃す・/cross-review 2 巡目の Codex）
    got = Counter((o["scheduled_ts"], o["stratum"], o["arm"])
                  for o in json.loads(r.stdout)["draws"][0]["opportunities"])
    want = Counter(recorded_opps(rec))
    diff = sum(((got - want) + (want - got)).values())
    return diff == 0, diff


def recorded_opps(rec: Records) -> list[tuple[int, str, str]]:
    return [(int(a["scheduled_ts"]), str(a["stratum"]), str(a["arm"])) for a in rec.arms]


def compare_all(obs: list, nulls: list | None, rmap: dict, cfg: dict, tag: str) -> dict:
    return {arm: {o: compare(obs, nulls, rmap, arm, o, cfg, f"{tag}:{arm}:{o}") for o in OUTCOMES}
            for arm in COMPARISONS}


def counts_of(units: list) -> dict:
    counts: dict = {}
    for s, a, _, _ in units:
        counts.setdefault(s, {}).setdefault(a, 0)
        counts[s][a] += 1
    return counts


def section_k(rec: Records, cfg: dict, draws: list[list[tuple[int, str, str]]] | None,
              stratum: str = "random", arms_reproduced: bool = True, seed: int = 0) -> dict:
    """1 つの層の節 K の量（観測の Δ と、引き直しがあれば p・反転の区間）。無作為の層は S1-K6 の分けも。"""
    out = Outcomes(rec, cfg)
    tally: dict = {"by_arm": {}, "by_kind": {}}
    units = opportunity_units(recorded_opps(rec), out, rec, cfg, stratum, tally)
    res: dict = {"stratum": stratum, "arms_reproduced": arms_reproduced,
                 "usable_by_day_kind_and_arm": counts_of(units),
                 "excluded_incomplete_window_by_arm": tally["by_arm"],
                 "excluded_by_missing_kind_and_arm": tally["by_kind"]}
    null_units = None
    # ★ 元の鍵の再生が記録を再現しないなら、引き直しの分布に根拠が無いので p を出さない（2 巡目）
    if draws is not None and arms_reproduced:
        null_units = [opportunity_units(d, out, rec, cfg, stratum) for d in draws]
    rmap = {int(a["scheduled_ts"]): str(a["arm"]) for a in rec.arms if a["stratum"] == stratum}
    tag = f"{seed}:{stratum}"
    res["comparisons"] = compare_all(units, null_units, rmap, cfg, tag)
    res["judgement"] = judge_k(res, cfg)
    if stratum == "random":
        res["by_since_press"] = section_k6_press(rec, cfg, out, units, null_units, rmap, tag)
        kinds = sorted({s for s, _, _, _ in units})
        res["by_day_kind"] = {}
        for kd in kinds:
            sub = [u for u in units if u[0] == kd]
            nsub = None if null_units is None else [[u for u in nu if u[0] == kd] for nu in null_units]
            res["by_day_kind"][kd] = {"usable_by_arm": dict(Counter(a for _, a, _, _ in sub)),
                                      "comparisons": compare_all(sub, nsub, rmap, cfg,
                                                                 f"{tag}:day:{kd}")}
    return res


def section_k6_press(rec: Records, cfg: dict, out: Outcomes, units: list, null_units: list | None,
                     rmap: dict, tag: str) -> dict:
    """S1-K6 (2): 最中と区切りそれぞれの Δ・p・区間と、最中 − 区切りの差と、その差の引き直しの p。"""
    res: dict = {"since_press_mid_ms": cfg["since_press_mid_ms"]}
    parts = {}
    for cl in ("mid", "boundary"):
        sub = [u for u in units if out.since_press_class(u[3]) == cl]
        nsub = None if null_units is None else [
            [u for u in nu if out.since_press_class(u[3]) == cl] for nu in null_units]
        parts[cl] = (sub, nsub)
        res[cl] = {"usable_by_arm": dict(Counter(a for _, a, _, _ in sub)),
                   "comparisons": compare_all(sub, nsub, rmap, cfg, f"{tag}:press:{cl}")}
    diff: dict = {}
    for arm in COMPARISONS:
        diff[arm] = {}
        for o in OUTCOMES:
            dm = res["mid"]["comparisons"][arm][o]["delta"]
            db = res["boundary"]["comparisons"][arm][o]["delta"]
            e: dict = {"diff": None if dm is None or db is None else dm - db}
            if e["diff"] is not None and null_units is not None:
                nm = null_deltas(parts["mid"][1], arm, o)
                nb = null_deltas(parts["boundary"][1], arm, o)
                nd = [None if a is None or b is None else a - b for a, b in zip(nm, nb)]
                e["p"] = p_two_sided(e["diff"], nd)
                e["redraws_without_diff"] = sum(1 for x in nd if x is None)
            diff[arm][o] = e
    res["mid_minus_boundary"] = diff
    # 記録の probe_arm.since_press_ms の類と、script の規則の類の一致（食い違いを見る・記述）
    agree = disagree = 0
    for a in rec.arms:
        if a.get("stratum") != "random":
            continue
        sp = a.get("since_press_ms")
        rec_cl = "mid" if isinstance(sp, int) and sp <= cfg["since_press_mid_ms"] else "boundary"
        if rec_cl == out.since_press_class(int(a["scheduled_ts"])):
            agree += 1
        else:
            disagree += 1
    res["agreement_with_recorded_since_press"] = {"agree": agree, "disagree": disagree}
    return res


def judge_k(res: dict, cfg: dict) -> dict:
    """S1-K5 の判定。閾値が空欄（None）なら判定しない。

    p < α なら Δ の向きで「あり」か「逆向き」。そうでなければ、反転の区間を棄却された隣の格子点まで
    広げてなお [−δ, δ] の内側（−δ < 下端 − 刻み かつ 上端 ＋ 刻み < δ）で、格子の端に届いておらず
    飛び飛びでもないときだけ「δ より小さい」（真の受け入れの境は隣の格子点との間のどこにでもありうるため・
    /cross-review の両者一致 HIGH）。"""
    out = {}
    for arm, o, dkey in (("ask", "stall_ms", "delta_k1_ms"), ("invite", "bookmark", "delta_k2")):
        e = res["comparisons"].get(arm, {}).get(o, {})
        n_arm = sum(v.get(arm, 0) for v in res["usable_by_day_kind_and_arm"].values())
        n_none = sum(v.get("none", 0) for v in res["usable_by_day_kind_and_arm"].values())
        delta = cfg[dkey]
        iv = e.get("interval")
        if cfg["n_k"] is None or delta is None:
            out[arm] = "判定しない（n_k か δ が空欄）"
        elif min(n_arm, n_none) < cfg["n_k"]:
            out[arm] = "判定不能（機会が n_k 未満）"
        elif not res.get("arms_reproduced", False):
            out[arm] = "判定不能（元の鍵の再生が記録の腕を再現しない）"
        elif e.get("p") is None or e.get("delta") is None:
            out[arm] = "判定不能（p が無い）"
        elif e["p"] < cfg["alpha"]:
            out[arm] = "あり（Δ > 0）" if e["delta"] > 0 else "逆向き（Δ < 0）"
        elif iv is None or iv.get("lo") is None:
            out[arm] = "判定不能（反転の区間が無い）"
        elif iv["at_grid_edge"] or iv["noncontiguous"]:
            out[arm] = "判定不能（反転の区間が格子の端に届いたか飛び飛び）"
        elif -delta < iv["lo"] - iv["grid"][2] and iv["hi"] + iv["grid"][2] < delta:
            out[arm] = "δ より小さい"
        else:
            out[arm] = "判定不能"
    return out


# ---------------------------------------------------------------------------
# 鏡（S1-R2・R3）
# ---------------------------------------------------------------------------


def wilson(k: int, n: int, z: float = Z95) -> tuple[float, float] | None:
    if n == 0:
        return None
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def pava(ys: list[float], ws: list[float]) -> list[float]:
    """重みつきの単調（非減少）回帰（pool adjacent violators）。"""
    blocks: list[list[float]] = []  # [重み × 値の和, 重みの和, 点の数]
    for y, w in zip(ys, ws):
        blocks.append([y * w, w, 1])
        while len(blocks) > 1 and blocks[-2][0] / blocks[-2][1] > blocks[-1][0] / blocks[-1][1]:
            b = blocks.pop()
            blocks[-1][0] += b[0]
            blocks[-1][1] += b[1]
            blocks[-1][2] += b[2]
    out: list[float] = []
    for s, w, c in blocks:
        out.extend([s / w] * int(c))
    return out


def mirror_day_bootstrap(trials: list, utc_offset_secs: int, point: float, tag: str) -> dict:
    """S1-R2 の感度: 日を単位に復元抽出する再標本の正規近似の 95% 区間（試行の無い再標本は捨てる）。"""
    days: dict = {}
    for m in trials:
        days.setdefault(local_day(int(m["t"]), utc_offset_secs), []).append(1 if m["correct"] else 0)
    keys = sorted(days)
    res = {"reps": BOOT_REPS, "days": len(keys)}
    if not keys:
        return {**res, "valid": 0, "dropped": BOOT_REPS, "interval": None}
    rng = random.Random(tag)
    vals = []
    for _ in range(BOOT_REPS):
        xs = [x for _ in keys for x in days[keys[rng.randrange(len(keys))]]]
        if xs:
            vals.append(sum(xs) / len(xs))
    res.update({"valid": len(vals), "dropped": BOOT_REPS - len(vals)})
    if len(vals) < BOOT_MIN_VALID or len(keys) < BOOT_MIN_DAYS:
        return {**res, "interval": None}
    sd = statistics.stdev(vals)
    return {**res, "sd": sd, "interval": [point - Z95 * sd, point + Z95 * sd]}


def section_r(rec: Records, cfg: dict, seed: int = 0) -> dict:
    trials = [m for m in rec.mirror if not m.get("skipped") and m.get("correct") is not None]
    skipped = sum(1 for m in rec.mirror if m.get("skipped"))
    unchosen = sum(1 for m in rec.mirror if not m.get("skipped") and m.get("correct") is None)
    by: dict = {}
    for m in trials:
        key = (int(m["bits"]), int(m["window_ms"]))
        by.setdefault(key, [0, 0])
        by[key][0] += 1 if m["correct"] else 0
        by[key][1] += 1
    cells = []
    for (b, w), (k, n) in sorted(by.items()):
        cells.append({"bits": b, "window_ms": w, "correct": k, "n": n,
                      "rate": k / n, "wilson95": wilson(k, n)})
    # S1-R3: 窓ごとに b の点の正答率へ、試行の数で重みづけた PAVA（非減少）
    curves = {}
    for w in sorted({c["window_ms"] for c in cells}):
        pts = sorted((c for c in cells if c["window_ms"] == w), key=lambda c: c["bits"])
        fit = pava([c["rate"] for c in pts], [float(c["n"]) for c in pts])
        curves[str(w)] = [{"bits": c["bits"], "rate": c["rate"], "n": c["n"],
                           "wilson95": c["wilson95"], "pava": f} for c, f in zip(pts, fit)]
    live_key = (cfg["mirror_live_bits"], cfg["mirror_live_window_ms"])
    live = by.get(live_key, [0, 0])
    anchor = [0, 0]
    for (b, _w), (k, n) in by.items():
        if b == 0:
            anchor[0] += k
            anchor[1] += n
    ci = wilson(*live)
    a_ci = wilson(*anchor)
    live_trials = [m for m in trials if (int(m["bits"]), int(m["window_ms"])) == live_key]
    res = {"trials_used": len(trials), "skipped": skipped, "not_chosen": unchosen, "cells": cells,
           "curves_by_window": curves,
           "live": {"bits": cfg["mirror_live_bits"], "window_ms": cfg["mirror_live_window_ms"],
                    "correct": live[0], "n": live[1], "wilson95": ci,
                    "day_bootstrap": None if live[1] == 0 else mirror_day_bootstrap(
                        live_trials, cfg["utc_offset_secs"], live[0] / live[1], f"{seed}:mirror")},
           "anchor_b0": {"correct": anchor[0], "n": anchor[1], "wilson95": a_ci,
                         "contains_half": None if a_ci is None else a_ci[0] <= 0.5 <= a_ci[1]}}
    if cfg["n_r"] is None or cfg["epsilon_r"] is None:
        res["judgement"] = "判定しない（n_r か ε_R が空欄）"
    elif live[1] < cfg["n_r"] or ci is None:
        res["judgement"] = "判定不能（試行が n_r 未満）"
    elif ci[0] > 0.5:
        res["judgement"] = "見分けた"
    elif ci[1] < 0.5 + cfg["epsilon_r"]:
        res["judgement"] = "見分けは ε_R に届かない"
    else:
        res["judgement"] = "判定不能"
    return res


# ---------------------------------------------------------------------------
# 入口
# ---------------------------------------------------------------------------


def analyze(paths: list[str], cfg: dict, replay_bin: str | None, seed: int) -> dict:
    rec = read_records(paths)
    # ★ 推論は 1 人ごと（S1-K5）。人をまたいで時刻の列を混ぜない（/cross-review の Claude MEDIUM・2 巡目）
    ids = set(rec.file_install_ids)
    if len(ids - {None}) > 1:
        raise SystemExit(f"記録に {len(ids - {None})} 人分の o1_install_id がある。1 人ずつ回す")
    if None in ids and len(ids) > 1:
        raise SystemExit("o1_install_id のある記録と無い記録が混ざっている（同じ人か確かめられない）")
    res: dict = {"analysis_version": ANALYSIS_VERSION, "install_id_checked": None not in ids}
    res.update({"skipped_lines": rec.skipped_lines, "opportunities_recorded": len(rec.arms),
                "presses": len(rec.presses)})
    out = Outcomes(rec, cfg)
    res["missing_intervals"] = {k: len(v) for k, v in out.missing.items()}
    res["intervention_spans"] = len(out.spans)
    draws = None
    reproduced = True
    if replay_bin is not None and rec.arms:
        with tempfile.TemporaryDirectory(prefix="s1-kr-") as wd:
            os.chmod(wd, 0o700)
            card, dist = card_args(rec, cfg["new_card_rule"], wd)
            res["new_card_rule"] = {"kind": cfg["new_card_rule"]["kind"],
                                    "dist_len": None if dist is None else len(dist)}
            reproduced, n_diff = arms_reproduced(replay_bin, paths, cfg, rec, card)
            res["arms_reproduced"] = {"ok": reproduced, "mismatched_opportunities": n_diff}
            draws, card_open, meta = replay_redraws(replay_bin, paths, cfg, seed, cfg["redraws"],
                                                    card, dist)
        res["redraw"] = {**meta, "seed": seed, "redraws": len(draws),
                         "draws_with_card_open_suppression": sum(1 for c in card_open if c)}
    elif not rec.arms:
        res["redraw"] = "腕の行（probe_arm）が無い記録なので、節 K は量を出さない"
    res["section_k"] = {st: section_k(rec, cfg, draws, st, reproduced, seed)
                        for st in ("random", "low_operation_end", "resumption")} if rec.arms else None
    res["section_r"] = section_r(rec, cfg, seed)
    return res


def main(argv: list[str]) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", required=True)
    ap.add_argument("--seed-file", required=True)
    ap.add_argument("--replay-bin", help="gse-replay（無ければ無作為化検定をしない）")
    ap.add_argument("--out", required=True)
    ap.add_argument("records", nargs="+")
    a = ap.parse_args(argv)
    cfg = load_config(a.config)
    seed = int(Path(a.seed_file).read_text().strip())
    res = analyze(a.records, cfg, a.replay_bin, seed)
    res["config"] = cfg
    res["seed"] = seed
    Path(a.out).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
