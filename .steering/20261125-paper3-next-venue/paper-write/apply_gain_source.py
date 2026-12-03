"""得の大きさの計算（gain-source・条件 D5）の英文を論文 3 の main.tex に入れる。
readings.json（機械で組み立てた文）を逐語で使う。旧い文の数が想定と違えば止める。
使い方: python3 -I apply_gain_source.py <readings.json> <main.tex>"""
import json, sys

R = json.load(open(sys.argv[1], encoding="utf-8"))["text"]
path = sys.argv[2]
t = open(path, encoding="utf-8").read()


def rep(old, new, count=1):
    global t
    n = t.count(old)
    if n != count:
        sys.exit(f"止める: {old[:60]!r} が {n} 回（想定 {count}）")
    t = t.replace(old, new)


E = {(e["where"], e["old"]): e["new"] for e in R["other_edits"]}
def ed(where, old): return E[(where, old)]

C = "contribution (1)"; rep(next(o for w, o in E if w == C), ed(C, next(o for w, o in E if w == C)))
D = "discussion, first sentence"; o = next(o for w, o in E if w == D); rep(o, ed(D, o))
S35 = "Section 3.5 paragraph 'The study consists of four analyses'"
rep("fourteen later checks", ed(S35, "fourteen later checks"))
rep("Six changes", ed(S35, "Six changes"))
rep("four additions", ed(S35, "four additions"))
# 新しい文が ", the score …" で始まるので、旧い文の前の空白ごと置き換える（語は変えない）
rep(" and the score without first symbols", ed(S35, "and the score without first symbols"))
rep("not counted among the six changes", "not counted among the seven changes", count=2)
L = "limitations, post hoc list"; o = next(o for w, o in E if w == L); rep(o, ed(L, o))
CA = "Code availability"
rep("other than \\Sref{14} and \\Sref{15}", ed(CA, "other than \\Sref{14} and \\Sref{15}"))
rep("The code and aggregate values of \\Sref{14} and \\Sref{15}", ed(CA, "The code and aggregate values of \\Sref{14} and \\Sref{15}"))
LS = "list of supplement sections (main.tex)"
rep("contains sections S1--S15:", ed(LS, "contains sections S1--S15:"))
rep("and the comparison of steps in unsmoothed symbols.\n", "and the comparison of steps in unsmoothed symbols" + ed(LS, "(before the final full stop of that list)") + ".\n")
rep("S1--S15", ed(LS, "S1--S15"))  # 注（17 行）
LY = "limitations, synthetic item"; o = next(o for w, o in E if w == LY); rep(o, ed(LY, o))
AB = "abstract, right after the fixed post hoc list sentence"
fixed = "a comparison of steps in unsmoothed symbols were added after seeing results."
rep(fixed, fixed + " " + ed(AB, None))

# 新しい小節: 節 4.6 の最初の段落の最初の 2 文を移す（最初の文を替える）
s1_old = R["p1"]["first_sentence_old"]
i = t.index(s1_old)
j = t.index(" Without the smoothing", i)
moved = t[i:j]
assert moved.count("(\\Sref{12}).") == 1 and moved.endswith("(\\Sref{12})."), moved[-40:]
t = t[:i] + t[j + 1:]
p1 = R["p1"]["first_sentence_new"] + moved[len(s1_old):]
new = ("\\subsection{" + R["heading"] + "}\\label{" + R["label"] + "}\n"
       + p1 + "\n\n" + R["p2"] + "\n\n" + R["p3"] + "\n\n")
anchor = "% ---------------------------------------------------------------------------\n\\section{Discussion}"
rep(anchor, new + anchor)
open(path, "w", encoding="utf-8").write(t)
print("入れた")
