"""事前登録の本文から、本人の記録の集計を伏せた写しを作る（Codex に渡す前・判断 67）。

usage: python3 -I mask_for_codex.py IN.md OUT.md
- 「値の材料」の行と、その下に字下げで続く行は、中身を丸ごと伏せる。
- それ以外の行は「。」で文に分け、本人の記録・探索・率に触れる文と、数字を含み「本人」を含む文を伏せる。
- 伏せた数を標準エラーに出す（中身は出さない）。規則・判定・閾値の文は残る。
"""
import re
import sys

MARK = "（本人の記録の集計・伏せた）"
PAT = re.compile(r"本人の(記録|率|探索|今の率|版での値|中の作業)|値の材料|本人並み|本人の半分|本人と同じ率|熟考 2 件|本人の記録で|カード \d+ 枚|押下 [\d,]+|本人並|探索・|[0-9]+/[0-9]+ だった|0 件だが|0\.007|0\.65|0\.53|6\.35|3\.0 件")


def mask_line(line):
    head = re.match(r"^(\s*(?:- |\d+\. )?)", line).group(1)
    body = line[len(head):]
    parts = re.split(r"(?<=。)", body)
    out, n = [], 0
    for p in parts:
        if p and PAT.search(p):
            out.append(MARK + ("。" if p.endswith("。") else ""))
            n += 1
        else:
            out.append(p)
    return head + "".join(out), n


def main(src, dst):
    lines = open(src, encoding="utf-8").read().split("\n")
    out, n_lines, n_sent, in_mat, mat_indent = [], 0, 0, False, 0
    for ln in lines:
        ind = len(ln) - len(ln.lstrip(" "))
        if in_mat and ln.strip() and ind > mat_indent:
            out.append(" " * ind + "- " + MARK)
            n_lines += 1
            continue
        in_mat = False
        m = re.match(r"^(\s*- )値の材料[^:：]*[:：]", ln)
        if m:
            out.append(m.group(1) + "値の材料: " + MARK)
            in_mat, mat_indent = True, ind
            n_lines += 1
            continue
        new, k = mask_line(ln)
        n_sent += k
        out.append(new)
    open(dst, "w", encoding="utf-8").write("\n".join(out))
    print(f"masked: material_lines={n_lines} sentences={n_sent}", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
