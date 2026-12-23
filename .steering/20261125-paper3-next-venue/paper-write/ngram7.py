#!/usr/bin/env python3
"""paper-write Step 4: 7-word sequences repeated across sections of the generated mbr.tex
(Introduction to Conclusion). Usage: python ngram7.py <path to mbr.tex or jowr.tex>"""
import collections
import re
import sys

t = open(sys.argv[1], encoding="utf-8").read()
end = "\\section*{Author note}" if "\\section*{Author note}" in t else "\\section*{Supplementary material}"
b = t[t.index("\\section{Introduction}"):t.index(end)]
secs = re.split(r"\\(?:sub)?section\{", b)
grams = collections.defaultdict(set)
for si, s in enumerate(secs):
    s = re.sub(r"\$[^$]*\$", " X ", s)
    s = re.sub(r"\\[a-zA-Z]+\*?", " ", s)
    w = re.findall(r"[A-Za-z0-9'-]+", s.lower())
    for i in range(len(w) - 6):
        grams[" ".join(w[i:i + 7])].add(si)
rep = sorted(g for g, v in grams.items() if len(v) > 1)
print(len(rep))
for g in rep:
    print(g)
