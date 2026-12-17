#!/usr/bin/env python3
"""Make the round-5 briefs from the round-4 briefs (attack-me revision-mbr).

Every role-specific sentence that names the changes is replaced, and the script stops if
an old one is left (round 2 copied a stale "focus" section into the auditor's brief).
"""
import pathlib
import re
import sys

R5 = pathlib.Path(__file__).resolve().parent
R4 = R5.parent / "round-4"

STAGE_R = ("stage: revision。重く見るもの: 前の round のあなたの指摘が解消したかを、引き継ぎの表の 1 件ずつ判定する"
           "（解消・一部・未解消と根拠の位置）。そのうえで、直しが原稿の他の所と食い違わないか、直しで新しく生じた穴"
           "（主張の範囲の限定〔この 3 状態 HMM を選ぶ理由にならない・強い共有モデルを超える上積みを示さない〕と、"
           "考察の第 1 段落と \"What was established\" の理由の文・本人の連鎖への負けを入れた題・2 つの残りを名で呼ぶ抄録"
           "〔固定の平滑の残りと対称の残り〕・貢献 (1) と (3) の書き分け・対称の当て直しの地位〔限界と設計者の段〕・"
           "考察の多層の HMM の仮説の機構・節 4.4 の比の段落〔区間と規則は補足 S9 へ移した〕・節 3.3 の経験ベイズの 1 文と"
           "中央値の選択の理由・節 4.5 と 4.7 の範囲の句・図 3 と表 3 のキャプション・補足 S8・S10・S16・S17 の直し）を、"
           "評価表 a〜f の全体で見る（MBR の読者と判定の基準で）。前の round の指摘の再掲は求めない。")

OLD_AUDIT_STAGE = ("stage: revision（評価表は使わない）。MBR の様式に移した版を、前の 3 つの round の指摘で直した版を見る。"
                   "引き継ぎの各項目が解消したかを判定し、そのうえで新しい食い違いを探す。")
NEW_AUDIT_STAGE = ("stage: revision（評価表は使わない）。MBR の様式に移した版を、前の 4 つの round の指摘で直した版を見る。"
                   "引き継ぎの各項目が解消したかを判定し、そのうえで新しい食い違いを探す。")

OLD_FOCUS_RE = re.compile(r"## とくに見てほしいこと\n.*?\n\n", re.S)
NEW_FOCUS = (
    "## とくに見てほしいこと\n"
    "持ち帰り 1 の限定（同じ構造の得は、この 3 状態 HMM を選ぶ理由にならず、他の人で選んだ強い共有モデルを超える"
    "人ごとの上積みも示さない。人ごとの系列構造のモデル化一般を否定しない）が、題・抄録・序論の第 4 段落・貢献 (1)・"
    "考察の第 1 段落と \"What was established\"・結論で同じ範囲と強さで書かれているか。広すぎる言い方や、比が理由として"
    "読める文が残っていないか。抄録で 2 つの残り（固定の平滑の残り・対称の残り）の地位と、検出の限界がどちらに付くかが"
    "本文の限界と合っているか。対称の当て直しを設計者の判断に効く比べとすることの後付けの開示が足りているか。"
    "考察の多層の HMM の仮説が、序論の 2 つのありうる源と合成の結果と合い、示した知見として読めないか。"
    "節 4.4 から補足 S9 へ移した区間と読みの規則が本文から辿れるか。経験ベイズ（持ち帰り 7）が補強として読める箇所が"
    "本文と補足 S17 に残っていないか。\n\n"
)

STALE = ("round-4", "vanishes", "equal smoothing", "Shrinkage of the gain", "recovered about 1%",
         "Most of the gain", "前の 3 つの round", "returned little", "the second was unchecked",
         "for the first", "stayed large", "経験ベイズの縮め", "節 3.3 と 4.3")

for role in ("R1", "R2", "R3", "E", "audit"):
    t = (R4 / f"brief-{role}.md").read_text(encoding="utf-8")
    t = t.replace("/round-4/", "/round-5/")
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
    if f"/round-5/carryover-{role}.md" not in t:
        sys.exit(f"{role}: carryover path missing")
    (R5 / f"brief-{role}.md").write_text(t, encoding="utf-8", newline="\n")
    print(role, "ok")
