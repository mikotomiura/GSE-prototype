"""Measure the manuscript body (paper-write Step 4 and 5).

Usage: python -I measure.py <main.tex> <work dir>
Writes body.tex (Introduction to the end of the Conclusion) into the work dir, runs texcount on it, and counts
7-word sequences repeated across sections, plus paragraphs dense in qualifying words.
"""
import collections
import re
import subprocess
import sys

src, work = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
a = s.index(r"\section{Introduction}")
b = s.index(r"\backmatter")
body = s[a:b]
open(f"{work}/body.tex", "w", encoding="utf-8", newline="\n").write(body)
out = subprocess.run(["texcount", "-sum", "-brief", f"{work}/body.tex"], capture_output=True, text=True)
print("texcount -sum -brief body.tex:", out.stdout.strip())
out = subprocess.run(["texcount", "-sub=section", f"{work}/body.tex"], capture_output=True, text=True)
print(out.stdout)


def plain(t):
    t = re.sub(r"(?m)%.*$", "", t)
    t = re.sub(r"\\begin\{(table|figure)\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t = re.sub(r"\$[^$]*\$", " MATH ", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^}]*\})?", " ", t)
    t = re.sub(r"[{}~]", " ", t)
    return t


secs = re.split(r"\\(?:sub)?section\{", body)
grams = collections.defaultdict(set)
for i, sec in enumerate(secs):
    words = re.findall(r"[A-Za-z][A-Za-z\-']*", plain(sec).lower())
    for j in range(len(words) - 6):
        grams[" ".join(words[j:j + 7])].add(i)
rep = {g: v for g, v in grams.items() if len(v) > 1 and "math" not in g}
print(f"7-word sequences in more than one section: {len(rep)}")
for g, v in sorted(rep.items()):
    print(f"  [{','.join(map(str, sorted(v)))}] {g}")

QW = ("only", "not", "exploratory", "preregistered", "cannot", "neither", "nor", "no ")
paras = [p for p in plain(body).split("\n\n") if len(p.split()) > 40]
dense = sorted(((sum(p.lower().count(q) for q in QW) / len(p.split()), p[:90]) for p in paras), reverse=True)[:5]
print("Paragraphs densest in qualifying words (rate, start):")
for r, p in dense:
    print(f"  {r:.3f}  {' '.join(p.split())}")
