#!/usr/bin/env python3
"""Make the round-4 briefs from the round-3 briefs (attack-me revision-mbr).

Every role-specific sentence that names the changes is replaced, and the script stops if
an old one is left (round 2 copied a stale "focus" section into the auditor's brief).
"""
import pathlib
import re
import sys

R4 = pathlib.Path(__file__).resolve().parent
R3 = R4.parent / "round-3"

STAGE_R = ("stage: revision。重く見るもの: 前の round のあなたの指摘が解消したかを、引き継ぎの表の 1 件ずつ判定する"
           "（解消・一部・未解消と根拠の位置）。そのうえで、直しが原稿の他の所と食い違わないか、直しで新しく生じた穴"
           "（書き直した題と抄録〔事前に決めた主の残りを戻し、両側の平滑をそろえた値を post hoc として従えた・"
           "合成の比は数を外した論理の形〕・貢献 (1) と考察の第 1 段落の根拠の順〔本人の連鎖への負け → 強い比べが得を取り戻さない・"
           "比は記述〕・節 4.4 の倍率の留保と区間の読み・節 3.3 と 4.3 の経験ベイズの縮め〔補足 S17 へ寄せた〕・補足 S17 の精度の式・"
           "節 4.7 と推奨 (3) の対照に比べた約 1%・考察に足した多層の HMM の仮説・補足 S8〜S10 の体裁と記法）を、"
           "評価表 a〜f の全体で見る（MBR の読者と判定の基準で）。前の round の指摘の再掲は求めない。")

OLD_AUDIT_STAGE = ("stage: revision（評価表は使わない）。MBR の様式に移した版を、前の 2 つの round の指摘で直した版を見る。"
                   "引き継ぎの各項目が解消したかを判定し、そのうえで新しい食い違いを探す。")
NEW_AUDIT_STAGE = ("stage: revision（評価表は使わない）。MBR の様式に移した版を、前の 3 つの round の指摘で直した版を見る。"
                   "引き継ぎの各項目が解消したかを判定し、そのうえで新しい食い違いを探す。")

OLD_FOCUS_RE = re.compile(r"## とくに見てほしいこと\n.*?\n\n", re.S)
NEW_FOCUS = (
    "## とくに見てほしいこと\n"
    "持ち帰り 1 の根拠の順（本人の 1 次の連鎖への負けが先・強い比べが得を取り戻さないが次・比は記述で、"
    "安定した差の不在の証拠ではない）が、題・抄録・序論の第 4 段落（\"Most of the gain is not recovered by a stronger "
    "comparison.\" で始まる）・貢献 (1)・考察の第 1 段落・結論で同じ順と強さで書かれているか。比が理由として読める文が"
    "残っていないか。抄録で、事前に決めた主の残りと post hoc の値の地位、検出の限界がどちらの残りに付くかが、本文の限界と"
    "合っているか。持ち帰り 6 の「点検の対象として想定した説明」と、考察に足した多層の HMM の仮説の文が、示した知見として"
    "読めないか。経験ベイズ（持ち帰り 7）が補強として読める箇所が本文と補足 S17 に残っていないか。\n\n"
)

STALE = ("round-3", "vanishes", "equal smoothing", "Shrinkage of the gain", "recovered about 1%",
         "Most of the gain vanishes", "前の 2 つの round")

for role in ("R1", "R2", "R3", "E", "audit"):
    t = (R3 / f"brief-{role}.md").read_text(encoding="utf-8")
    t = t.replace("/round-3/", "/round-4/")
    if role.startswith("R"):
        t, k = re.subn(r"stage: revision。重く見るもの:[^\n]*", STAGE_R, t)
        if k != 1:
            sys.exit(f"{role}: stage line not found")
    if role == "audit":
        if t.count(OLD_AUDIT_STAGE) != 1:
            sys.exit("audit: stage line not found")
        t = t.replace(OLD_AUDIT_STAGE, NEW_AUDIT_STAGE)
        t, k = OLD_FOCUS_RE.subn(NEW_FOCUS, t)
        if k != 1:
            sys.exit("audit: focus section not found")
    for stale in STALE:
        if stale in t:
            sys.exit(f"{role}: stale text left: {stale}")
    if f"/round-4/carryover-{role}.md" not in t:
        sys.exit(f"{role}: carryover path missing")
    (R4 / f"brief-{role}.md").write_text(t, encoding="utf-8", newline="\n")
    print(role, "ok")
