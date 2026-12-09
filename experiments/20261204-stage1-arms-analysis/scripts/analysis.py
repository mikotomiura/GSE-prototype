"""段 1 の節 K（腕のくじと 2 つの比べ）と節 R（鏡）の量を、記録から出す。

事前登録の草案（枝 docs/s1-prereg-adr060 の docs/preregistration-stage1.md）の S1-K2〜K6・S1-R2・R3。
空欄の値（§6）はすべて設定ファイルの 1 か所で受け、既定値を持たない（キーが無ければ止まる）。

読む行種: meta・feat（時刻だけ）・key（時刻・category・press）・shiori・probe_arm・probe_assignment・
realtime_label・day_question・mirror_trial・handmark_day。打鍵の本文は記録に無く、読まない。

標準ライブラリだけで書く（numpy に依らない・再現の環境を軽くする）。
"""

from __future__ import annotations

import bisect
import json
import math
import subprocess
from collections import Counter
import sys
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# 設定（空欄の値はここだけで受ける）
# ---------------------------------------------------------------------------

#: 設定のキー。どれも必須（既定値を持たない）。`None` を許すキーは判定の閾値だけで、
#: `None` なら判定をせず量だけを出す（値が §6 で埋まるまで）。
REQUIRED_KEYS = {
    "utc_offset_secs": int,
    "hole_gap_ms": int,  # 観測区間（feat の行の時刻の隣り合う差がこれを超えたら切る）
    "window_ms": int,  # L（S1-K2）
    "stall_gap_ms": int,  # g（S1-K4）
    "work_key_categories": (list, str),  # "all" か category の名の列（S1-K4）
    "intervention_margin_ms": list,  # [前, 後]（S1-K3 の余白）
    "incomplete_window": str,  # 窓が 1 つの観測区間に入らない機会の扱い（今は "exclude" だけ）
    "new_card_rule": dict,  # 引き直しで新しく (a) になった機会のカードの閉じる規則（S1-K5）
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
    for k in ("hole_gap_ms", "window_ms", "stall_gap_ms", "redraws"):
        if cfg[k] <= 0:
            raise SystemExit(f"{k} は正の数: {cfg[k]}")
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
    if cfg["incomplete_window"] != "exclude":
        raise SystemExit("incomplete_window は今は \"exclude\" だけを実装している")
    rule = cfg["new_card_rule"]
    if rule.get("kind") == "median_open":
        if set(rule) != {"kind"}:
            raise SystemExit(f"new_card_rule median_open に余分なキー: {rule}")
    elif rule.get("kind") == "fixed_ms":
        if set(rule) != {"kind", "ms"} or not isinstance(rule["ms"], int) or rule["ms"] < 0:
            raise SystemExit(f"new_card_rule fixed_ms は ms（0 以上の整数）を持つ: {rule}")
    else:
        raise SystemExit(f"new_card_rule の kind は median_open か fixed_ms: {rule}")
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
                elif ty == "feat":
                    rec.feat_ts.append(int(v["t"]))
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
        rec.file_bounds.append((f_start, max(f_start, f_last or f_start)))  # 入力の順（fi）
        rec.file_install_ids.append(f_iid)
    rec.feat_ts.sort()
    rec.pause_on.sort()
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


def observed_intervals(feat_ts: list[int], hole_gap_ms: int) -> list[tuple[int, int]]:
    """`stall_onset::observed_intervals` と同じ規則（隣り合う差が hole_gap_ms を超えたら切る）。"""
    ts = sorted(set(feat_ts))
    if not ts:
        return []
    out = []
    start = prev = ts[0]
    for t in ts[1:]:
        if t - prev > hole_gap_ms:
            out.append((start, prev))
            start = t
        prev = t
    out.append((start, prev))
    return out


def inside_one_interval(lo: int, hi: int, intervals: list[tuple[int, int]]) -> bool:
    starts = [a for a, _ in intervals]
    k = bisect.bisect_right(starts, lo) - 1
    return k >= 0 and intervals[k][0] <= lo and hi <= intervals[k][1]


def intervention_spans(rec: Records, margin: list[int]) -> list[tuple[int, int]]:
    """S1-K3 の介入の操作の区間（余白を足して、重なりをまとめる）。

    - (a) のカード: `probe_arm.t` から同じ `probe_id` の `realtime_label.ts` まで。閉じた行の無いカード
      （一時停止で下ろされた・終了で消えた）は、次の一時停止の始まりか、そのファイルの終わりで閉じる
      （/cross-review の両者一致 HIGH: 果てまで延ばすと、後の機会の打鍵がすべて落ちる）。
    - 腕の行の無いプローブのカード（腕の無い版・確かめ用）: `probe_assignment.scheduled_ts` から閉じた時刻まで。
    - 日の終わりの問い: 出した時刻から閉じた時刻まで。
    - 鏡の課題: 試行ごとに `trial_t0` から `t` まで（飛ばした試行は `trial_t0` が無いので数えない）。
    - しおりのメモの欄: `shiori_memo` の `open_ts` から `t` まで（欄で打った打鍵を作業の打鍵に数えない・条件 16）。
    """
    before, after = margin
    far = 2**62

    all_starts = sorted(a for a, _ in rec.file_bounds)

    def close_of(pid: str, start: int, fi: int) -> int:
        if pid in rec.label_ts:
            return rec.label_ts[pid]
        # ★ カードの行のあるファイルの終わりと、次の記録の始まりの早いほう（/cross-review 2 巡目）
        end = max(start, rec.file_bounds[fi][1])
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
            spans.append((int(a["t"]), close_of(pid, int(a["t"]), a["_file"])))
    for pid, (sched, _st, _dbg, fi) in rec.assigned.items():
        if pid not in armed_ids:
            spans.append((sched, close_of(pid, sched, fi)))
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
        self.intervals = observed_intervals(self.rec.feat_ts, cfg["hole_gap_ms"])
        self.spans = intervention_spans(self.rec, cfg["intervention_margin_ms"])
        self.span_starts = [a for a, _ in self.spans]
        cats = cfg["work_key_categories"]
        keep = (lambda c: True) if cats == "all" else (lambda c, s=set(cats): c in s)
        self.work = [t for t, c in self.rec.presses
                     if keep(c) and not in_spans(t, self.spans, self.span_starts)]
        self.shiori_on = [t for t, on in self.rec.shiori if on]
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

    def usable(self, t0: int) -> bool:
        """窓 [T, T + L) が 1 つの観測区間に丸ごと入るか（S1-K2 の欠け）。"""
        return inside_one_interval(t0, t0 + self.cfg["window_ms"], self.intervals)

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
# 推定量と無作為化検定（S1-K5）
# ---------------------------------------------------------------------------

#: 結果の量と、どの比べで主か。
OUTCOMES = ("stall_ms", "bookmark", "first_press_ms", "intervention_overlap_ms",
            "stall_excl_intervention_ms")
PRIMARY = {("ask", "stall_ms"), ("invite", "bookmark")}
COMPARISONS = ("ask", "invite")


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


def opportunity_units(opps: list[tuple[int, str, str]], out: Outcomes, rec: Records,
                      cfg: dict, stratum: str) -> tuple[list, dict]:
    """機会 (予定の時刻, 層, 腕) のうち `stratum` のものを、使える窓だけ (日の種類, 腕, 結果の dict) にする。"""
    units = []
    excluded: dict = {}
    for ts, st, arm in opps:
        if st != stratum:
            continue
        if not out.usable(ts):
            excluded[arm] = excluded.get(arm, 0) + 1
            continue
        units.append((day_kind(ts, rec, cfg["utc_offset_secs"]), arm, out.of(ts)))
    return units, excluded


def deltas(units: list, arm: str) -> dict:
    return {o: weighted_delta([(s, a, y[o]) for s, a, y in units], arm) for o in OUTCOMES}


def new_card_ms(rec: Records, rule: dict) -> int:
    """引き直しで新しく (a) になった機会のカードを開いておく長さ（設定の規則から・S1-K5 の空欄）。"""
    if rule["kind"] == "fixed_ms":
        return rule["ms"]
    # ★ 差し替えで閉じたカードは本人の閉じた時刻でないので除く（再生の `recorded_close` と同じ・/cross-review）。
    #   終了・一時停止で下ろしたカード（ended・2026-12-09）も同じ理由で除く（行の無かった版でも数えていなかった）。
    #   期限で下ろしたカード（expired）は、答えないカードが実際に開いていた長さなので数える。
    opened = [rec.label_ts[a["probe_id"]] - int(a["t"]) for a in rec.arms
              if a.get("arm") == "ask" and a.get("probe_id") in rec.label_ts
              and rec.label_skip.get(a["probe_id"]) not in ("superseded", "ended")]
    opened = sorted(x for x in opened if x >= 0)
    if not opened:
        raise SystemExit("new_card_rule median_open: 閉じた (a) のカードが記録に無い")
    n = len(opened)
    return opened[n // 2] if n % 2 else (opened[n // 2 - 1] + opened[n // 2]) // 2


# ---------------------------------------------------------------------------
# 引き直し（道具 1 を呼ぶ）
# ---------------------------------------------------------------------------

#: 1 回の gse-replay の呼び出しで引き直す回数（出力の大きさを抑える）。
REDRAW_BATCH = 500


def replay_redraws(replay_bin: str, paths: list[str], cfg: dict, seed: int, k: int,
                   card_ms: int) -> tuple[list[list[tuple[int, str, str]]], list[int], dict]:
    """`gse-replay --probes --arm-seed` を回し、種ごとの機会の列と、開いているカードで抑止された数を返す。"""
    draws: list = []
    card_open: list = []
    meta: dict = {}
    done = 0
    while done < k:
        n = min(REDRAW_BATCH, k - done)
        cmd = [replay_bin, *paths, "--probes", "--utc-offset-secs", str(cfg["utc_offset_secs"]),
               "--arm-seed", str(seed + done), "--arm-redraws", str(n),
               "--arm-new-card-ms", str(card_ms)]
        r = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if r.returncode != 0:
            raise SystemExit(f"gse-replay が失敗した（終了 {r.returncode}）: {r.stderr.strip()[-400:]}")
        rep = json.loads(r.stdout)
        if rep.get("mode") != "arm_redraw":
            raise SystemExit("gse-replay の出力が arm_redraw でない")
        if not meta:
            meta = {k2: rep[k2] for k2 in ("replay_version", "arbiter_version", "base_phase_ms",
                                            "base_mismatches", "new_card_ms")}
            meta["recorded_opportunities"] = len(rep["recorded"])
        for d in rep["draws"]:
            draws.append([(o["scheduled_ts"], o["stratum"], o["arm"]) for o in d["opportunities"]])
            card_open.append(len(d["card_open_suppressed"]))
        done += n
    return draws, card_open, meta


def arms_reproduced(replay_bin: str, paths: list[str], cfg: dict, rec: Records,
                    card_ms: int) -> tuple[bool, int]:
    """元の鍵で引き直しの経路を通し、記録の腕の行（層・予定の時刻・腕）がそのまま出るかを見る。

    ★ 引き直しの分布は、この経路が記録を再現するときだけ意味を持つ（/cross-review の両者一致 HIGH:
      `base_mismatches` は抑止の行の欠けも数えるので、それだけでは止めない）。食い違った機会の数も返す。"""
    cmd = [replay_bin, *paths, "--probes", "--utc-offset-secs", str(cfg["utc_offset_secs"]),
           "--arm-recorded-key", "--arm-new-card-ms", str(card_ms)]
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


def section_k(rec: Records, cfg: dict, draws: list[list[tuple[int, str, str]]] | None,
              stratum: str = "random", arms_reproduced: bool = True) -> dict:
    """1 つの層の節 K の量（観測の Δ と、引き直しがあれば p）。"""
    out = Outcomes(rec, cfg)
    units, excluded = opportunity_units(recorded_opps(rec), out, rec, cfg, stratum)
    counts: dict = {}
    for s, a, _ in units:
        counts.setdefault(s, {}).setdefault(a, 0)
        counts[s][a] += 1
    res: dict = {"stratum": stratum, "arms_reproduced": arms_reproduced,
                 "usable_by_day_kind_and_arm": counts,
                 "excluded_incomplete_window_by_arm": excluded, "comparisons": {}}
    null_units = None
    # ★ 元の鍵の再生が記録を再現しないなら、引き直しの分布に根拠が無いので p を出さない（2 巡目）
    if draws is not None and arms_reproduced:
        null_units = [opportunity_units(d, out, rec, cfg, stratum)[0] for d in draws]
    for arm in COMPARISONS:
        obs = deltas(units, arm)
        comp = {}
        for o in OUTCOMES:
            entry = {"primary": (arm, o) in PRIMARY, **obs[o]}
            if null_units is not None and obs[o]["delta"] is not None:
                null = [weighted_delta([(s, a, y[o]) for s, a, y in nu], arm)["delta"]
                        for nu in null_units]
                entry["p"] = p_two_sided(obs[o]["delta"], null)
                entry["redraws_without_delta"] = sum(1 for x in null if x is None)
            comp[o] = entry
        res["comparisons"][arm] = comp
    res["judgement"] = judge_k(res, cfg)
    return res


def judge_k(res: dict, cfg: dict) -> dict:
    """S1-K5 の判定（草案の案）。閾値が空欄（None）なら判定しない。区間は §6 の空欄なので、
    「δ より小さい」の判定は区間が決まるまで出さない（p による「あり」だけを出す）。"""
    out = {}
    for arm, o, dkey in (("ask", "stall_ms", "delta_k1_ms"), ("invite", "bookmark", "delta_k2")):
        e = res["comparisons"].get(arm, {}).get(o, {})
        n_arm = sum(v.get(arm, 0) for v in res["usable_by_day_kind_and_arm"].values())
        n_none = sum(v.get("none", 0) for v in res["usable_by_day_kind_and_arm"].values())
        if cfg["n_k"] is None or cfg[dkey] is None:
            out[arm] = "判定しない（n_k か δ が空欄）"
        elif min(n_arm, n_none) < cfg["n_k"]:
            out[arm] = "判定不能（機会が n_k 未満）"
        elif not res.get("arms_reproduced", False):
            out[arm] = "判定不能（元の鍵の再生が記録の腕を再現しない）"
        elif e.get("p") is None or e.get("delta") is None:
            out[arm] = "判定不能（p が無い）"
        elif e["p"] < cfg["alpha"]:
            out[arm] = "あり（Δ > 0）" if e["delta"] > 0 else "逆向き（Δ < 0）"
        else:
            out[arm] = "判定不能（区間の作り方が空欄なので、δ より小さいかは未判定）"
    return out


# ---------------------------------------------------------------------------
# 鏡（S1-R2・R3）
# ---------------------------------------------------------------------------

Z95 = 1.959963984540054


def wilson(k: int, n: int, z: float = Z95) -> tuple[float, float] | None:
    if n == 0:
        return None
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))


def section_r(rec: Records, cfg: dict) -> dict:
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
    live = by.get((cfg["mirror_live_bits"], cfg["mirror_live_window_ms"]), [0, 0])
    anchor = [0, 0]
    for (b, _w), (k, n) in by.items():
        if b == 0:
            anchor[0] += k
            anchor[1] += n
    ci = wilson(*live)
    a_ci = wilson(*anchor)
    res = {"trials_used": len(trials), "skipped": skipped, "not_chosen": unchosen, "cells": cells,
           "live": {"bits": cfg["mirror_live_bits"], "window_ms": cfg["mirror_live_window_ms"],
                    "correct": live[0], "n": live[1], "wilson95": ci},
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
    res: dict = {"install_id_checked": None not in ids}
    res.update({"skipped_lines": rec.skipped_lines, "opportunities_recorded": len(rec.arms),
                "presses": len(rec.presses), "observed_intervals": None})
    out = Outcomes(rec, cfg)
    res["observed_intervals"] = len(out.intervals)
    res["intervention_spans"] = len(out.spans)
    draws = None
    reproduced = True
    if replay_bin is not None and rec.arms:
        card_ms = new_card_ms(rec, cfg["new_card_rule"])
        reproduced, n_diff = arms_reproduced(replay_bin, paths, cfg, rec, card_ms)
        res["arms_reproduced"] = {"ok": reproduced, "mismatched_opportunities": n_diff}
        draws, card_open, meta = replay_redraws(replay_bin, paths, cfg, seed, cfg["redraws"],
                                                card_ms)
        res["redraw"] = {**meta, "seed": seed, "redraws": len(draws),
                         "draws_with_card_open_suppression": sum(1 for c in card_open if c)}
    elif not rec.arms:
        res["redraw"] = "腕の行（probe_arm）が無い記録なので、節 K は量を出さない"
    res["section_k"] = {st: section_k(rec, cfg, draws, st, reproduced)
                        for st in ("random", "low_operation_end", "resumption")} if rec.arms else None
    res["section_r"] = section_r(rec, cfg)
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
