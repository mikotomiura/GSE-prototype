"""Count word sequences of N words (default 7) that recur across the sections of the manuscript.

Usage: python -I ngram_repeats.py <sections dir> [N]
Comments, \\rv{...}, \\ref{...} and \\cite{...} are removed and LaTeX commands dropped before counting. Each sequence
that occurs in two or more sections is printed once with the sections it occurs in (main text only, Declarations
excluded).
"""
import os
import re
import sys
from collections import defaultdict

FILES = ['introduction', 'related', 'observability', 'logger', 'method', 'results-agreement', 'recoverability', 'cost',
         'dataset', 'discussion', 'limitations', 'conclusions']


def tokens(path):
    t = open(path, encoding='utf-8').read()
    t = '\n'.join(re.sub(r'(?<!\\)%.*', '', line) for line in t.splitlines())
    t = re.sub(r'\\begin\{(table|longtable|landscape)\}.*?\\end\{\1\}', ' ', t, flags=re.S)
    t = re.sub(r'\\(rv|ref|cite[pt]?|label|input)\*?(\[[^\]]*\])*\{[^}]*\}', ' X ', t)
    t = re.sub(r'\\[a-zA-Z]+\*?', ' ', t)
    t = re.sub(r'[{}$~\\]', ' ', t)
    return re.findall(r"[A-Za-z0-9'-]+", t.lower())


def main():
    d = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    where = defaultdict(set)
    for f in FILES:
        w = tokens(os.path.join(d, f + '.tex'))
        for i in range(len(w) - n + 1):
            g = ' '.join(w[i:i + n])
            if 'x' in g.split():
                continue
            where[g].add(f)
    hits = sorted((g, s) for g, s in where.items() if len(s) > 1)
    for g, s in hits:
        print(f'{g}  |  {", ".join(sorted(s))}')
    print(f'{len(hits)} sequences of {n} words in two or more sections')


main()
