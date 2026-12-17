#!/usr/bin/env python3
"""Make the round-3 briefs from the round-2 briefs (attack-me revision-mbr).

Round 2 copied a stale "focus" section into the auditor's brief; here every role-specific
sentence that names the changes is replaced, and the script stops if an old one is left.
"""
import pathlib
import re
import sys

R3 = pathlib.Path(__file__).resolve().parent
R2 = R3.parent / "round-2"

STAGE_R = ("stage: revision。重く見るもの: 前の round のあなたの指摘が解消したかを、引き継ぎの表の 1 件ずつ判定する"
           "（解消・一部・未解消と根拠の位置）。そのうえで、直しが原稿の他の所と食い違わないか、直しで新しく生じた穴"
           "（書き直した抄録・序論の第 4・第 5 段落と貢献 (1)・節 4.4 に足した事後の分析〔同じ平滑どうしの比と区間・補足 S9〕・"
           "節 3.3 と 4.3 の経験ベイズの書き方と補足 S17・節 3.4 の分析の地位の段落と補足 S8・節 4.6 と 4.7 の要約に足した留保・"
           "考察から補足 S14 へ移した文・補足 S15 の読みの規則と type の表）を、評価表 a〜f の全体で見る（MBR の読者と判定の基準で）。"
           "前の round の指摘の再掲は求めない。")

OLD_AUDIT_STAGE = ("stage: revision（評価表は使わない）。MBR の様式に移した版を前の round の指摘で直した版を見る。"
                   "引き継ぎの各項目が解消したかを判定し、そのうえで新しい食い違いを探す。")
NEW_AUDIT_STAGE = ("stage: revision（評価表は使わない）。MBR の様式に移した版を、前の 2 つの round の指摘で直した版を見る。"
                   "引き継ぎの各項目が解消したかを判定し、そのうえで新しい食い違いを探す。")

OLD_FOCUS_RE = re.compile(r"## とくに見てほしいこと\n.*?\n\n", re.S)
NEW_FOCUS = (
    "## とくに見てほしいこと\n"
    "書き直した抄録と、序論の第 4 段落（\"Most of the gain vanishes.\" で始まる）・第 5 段落（\"Whether to model each person "
    "separately\" で始まる）・貢献 (1) が、持ち帰り 1〜7 と既知の限界に沿っているか。とくに、持ち帰り 1 の比の言い方"
    "（一桁を超える・同じ平滑どうしでも）と持ち帰り 6 の「点検の対象として想定した説明」の地位が、抄録・序論・考察・結論で"
    "同じ強さで書かれているか。経験ベイズ（持ち帰り 7）が補強として読める箇所が残っていないか。\n\n"
)

for role in ("R1", "R2", "R3", "E", "audit"):
    t = (R2 / f"brief-{role}.md").read_text(encoding="utf-8")
    t = t.replace("/round-2/", "/round-3/")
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
    for stale in ("round-2", "The decision matters beyond keystrokes", "足した系譜の段落と事後の分析",
                  "MBR の様式に移した版を前の round の指摘で直した版"):
        if stale in t:
            sys.exit(f"{role}: stale text left: {stale}")
    if f"carryover-{role}.md" not in t:
        sys.exit(f"{role}: carryover path missing")
    (R3 / f"brief-{role}.md").write_text(t, encoding="utf-8", newline="\n")
    print(role, "ok")
