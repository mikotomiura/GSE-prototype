#!/usr/bin/env python3
"""Make the round-2 briefs from the round-1 briefs (attack-me revision-mbr)."""
import pathlib
import re
import sys

R2 = pathlib.Path(__file__).resolve().parent
R1 = R2.parent / "round-1"
STAGE_R = ("stage: revision。重く見るもの: 前の round のあなたの指摘が解消したかを、引き継ぎの表の 1 件ずつ判定する"
           "（解消・一部・未解消と根拠の位置）。そのうえで、直しが原稿の他の所と食い違わないか、直しで新しく生じた穴"
           "（足した系譜の段落と事後の分析〔節 3.3・4.3 の末尾・補足 S17〕・要約にした節 4.6 と 4.7・書き直した抄録と序論の"
           "第 3 段落）を、評価表 a〜f の全体で見る（MBR の読者と判定の基準で）。前の round の指摘の再掲は求めない。")
GREP_NOTE = "\nGrep を使うときは、context-A の一覧のファイル名を 1 つずつ指定する（dir や glob で Grep しない）。\n"

for role in ("R1", "R2", "R3", "E", "audit"):
    t = (R1 / f"brief-{role}.md").read_text(encoding="utf-8")
    t = t.replace("/round-1/", "/round-2/")
    n = t.count("carryover-common.md")
    if n != 1:
        sys.exit(f"{role}: carryover-common found {n} times")
    t = t.replace("carryover-common.md", f"carryover-{role}.md")
    if role.startswith("R"):
        t, k = re.subn(r"stage: revision。重く見るもの:[^\n]*", STAGE_R, t)
        if k != 1:
            sys.exit(f"{role}: stage line not found")
    if role == "audit":
        t = t.replace("stage: revision（評価表は使わない）。投稿先を Multivariate Behavioral Research（MBR）に替え、MBR の様式に移した版を見る。",
                      "stage: revision（評価表は使わない）。MBR の様式に移した版を前の round の指摘で直した版を見る。引き継ぎの各項目が解消したかを判定し、そのうえで新しい食い違いを探す。")
    if role == "E":
        old = "6. 投稿先との適合: MBR の読者に届く貢献か。MBR の系譜（個人ごとの模型と束ねた模型）との位置づけが本文で足りているか。"
        if t.count(old) != 1:
            sys.exit("E: item 6 not found")
        t = t.replace(old, old + "\n7. 改訂: 引き継ぎの各指摘が解消したか（1 件ずつ・解消／一部／未解消と位置）。改訂で本文が伸びていないか、貢献が埋もれていないか。")
    anchor = {"E": f"carryover-{role}.md", "audit": "他の round の記録は読まない"}.get(role, "これ以外は読まない")
    i = t.find(anchor)
    if i < 0:
        sys.exit(f"{role}: reading-scope sentence not found")
    j = t.find("\n", i)
    t = t[:j] + GREP_NOTE + t[j + 1:]
    if "round-1" in t:
        sys.exit(f"{role}: round-1 left")
    (R2 / f"brief-{role}.md").write_text(t, encoding="utf-8", newline="\n")
    print(role, "ok")
