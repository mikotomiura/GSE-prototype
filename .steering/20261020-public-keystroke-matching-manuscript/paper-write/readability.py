r"""paper-write Step 3b の読みやすさの値を測る（2026-11-30・round 6 の前に作った）。

使い方: python3 -I readability.py <manuscript dir>
本文の 9 節（introduction〜conclusion）と、抄録・結論を別の行で測る。

数え方（版の間で比べるため固定する）:
- LaTeX の除去: コメント（% 以降）・\cite{..}・\ref{..}・\label{..}・環境の begin/end・表（tabular の中身）・
  図（figure 環境の中身。ただし caption は残す）を除き、残りのコマンド名を外して引数の文字を残す。数式 $..$ は "X" 1 語に置く。
- 文: . ? ! の後に空白と大文字・数字・記号が来る所で切る（e.g.・i.e.・et al.・Fig.・Sec.・cf.・vs. は切らない）。
- 語: 英字か数字を含む空白区切りの塊。
- 記号と略語: 2 文字以上で大文字を 2 つ以上含む塊（例 KLiCKe・R4・ENJA・IME）と、大文字 1 字＋数字（A0・C2・R7）と、
  数式の中の 1 文字の変数（N・λ など）。種類の数を数える。
- 否定・限定の語（1 文に 2 つ以上ある文を数える）: NEG のリスト。
"""
import re
import sys
from pathlib import Path

BODY = ["introduction", "related", "threat-model", "data", "attackers", "protocol", "results", "discussion", "conclusion"]
NEG = ["not", "no", "none", "never", "cannot", "only", "without", "neither", "nor", "except", "unless",
       "exploratory", "exploration", "preregistered", "registered", "after", "alone", "apart"]
ABBR_KEEP = {"e.g.", "i.e.", "et al.", "Fig.", "Sec.", "cf.", "vs."}


def strip_tex(t: str) -> str:
    t = re.sub(r"(?<!\\)%.*", "", t)
    # 表の中身を除く
    t = re.sub(r"\\begin\{tabular\*?\}.*?\\end\{tabular\*?\}", " ", t, flags=re.S)
    # 図: caption だけ残す
    def fig(m):
        caps = re.findall(r"\\caption\{((?:[^{}]|\{[^{}]*\})*)\}", m.group(0), flags=re.S)
        return " " + " ".join(caps) + " "
    t = re.sub(r"\\begin\{(figure\*?|table\*?)\}.*?\\end\{\1\}", fig, t, flags=re.S)
    t = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", " ", t, flags=re.S)
    t = re.sub(r"\\(cite|ref|label|eqref|autoref|tabinput|input)\*?(\[[^\]]*\])?\{[^}]*\}", " ", t)
    t = re.sub(r"\\(begin|end)\{[^}]*\}", " ", t)
    t = re.sub(r"\$[^$]*\$", lambda m: " MATH" + str(len(m.group(0))) + "_" + re.sub(r"[^A-Za-z\\]", "", m.group(0))[:12] + " ", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", t)
    t = re.sub(r"[{}~]", " ", t)
    t = t.replace("``", "\"").replace("''", "\"")
    return re.sub(r"\s+", " ", t).strip()


def sentences(t: str):
    out, cur = [], []
    toks = t.split(" ")
    for i, w in enumerate(toks):
        cur.append(w)
        nxt = toks[i + 1] if i + 1 < len(toks) else ""
        if re.search(r"[.?!]\"?\)?$", w) and w not in ABBR_KEEP and not w.endswith("al.") and nxt[:1].isupper() or not nxt:
            if w in ABBR_KEEP:
                continue
            out.append(" ".join(cur))
            cur = []
    if cur:
        out.append(" ".join(cur))
    return [s for s in out if re.search(r"[A-Za-z]", s)]


def words(s):
    return [w for w in s.split(" ") if re.search(r"[A-Za-z0-9]", w)]


def symbols(t):
    syms = set()
    for w in t.split(" "):
        w2 = re.sub(r"[^A-Za-z0-9′'\-]", "", w)
        if w2.startswith("MATH"):
            v = w.split("_", 1)[1] if "_" in w else ""
            v = v.replace("\\", "")
            if len(v) == 1:
                syms.add("$" + v + "$")
            elif v in ("lambda", "rho", "varepsilon", "epsilon"):
                syms.add("$" + v + "$")
            continue
        if re.fullmatch(r"[A-Z][0-9]+[′']?(-[a-z]+)?", w2) or (len(w2) >= 2 and sum(c.isupper() for c in w2) >= 2 and not w2.isdigit()):
            syms.add(w2)
    return syms


def neg_count(s):
    ws = [re.sub(r"[^a-z]", "", w.lower()) for w in s.split(" ")]
    return sum(1 for w in ws if w in NEG)


def measure(label, text):
    ss = sentences(text)
    lens = [len(words(s)) for s in ss]
    n = len(ss)
    avg = sum(lens) / n if n else 0
    over40 = sum(1 for x in lens if x > 40)
    neg2 = sum(1 for s in ss if neg_count(s) >= 2)
    syms = symbols(text)
    print(f"{label}\tsentences={n}\twords={sum(lens)}\tmean_len={avg:.1f}\tover40={over40}\tneg_or_limit>=2={neg2}\tsymbols={len(syms)}")
    return syms


def main():
    d = Path(sys.argv[1]) / "sections"
    body = " ".join(strip_tex((d / f"{s}.tex").read_text(encoding="utf-8")) for s in BODY)
    syms = measure("body(9 sections)", body)
    measure("abstract", strip_tex((d / "abstract.tex").read_text(encoding="utf-8")))
    measure("conclusion", strip_tex((d / "conclusion.tex").read_text(encoding="utf-8")))
    print("symbols:", " ".join(sorted(syms)))


if __name__ == "__main__":
    main()
