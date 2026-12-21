"""Count the words of the abstract of main.tex with every \\rv{} replaced by its generated value.

Usage: python -I abstract_words.py <manuscript dir>
A value such as "0.280--1.000" or "24.4\\%" counts as one word; "$K$" counts as one word.
"""
import re
import sys

d = sys.argv[1]
values = {}
for line in open(d + '/generated/values.tex', encoding='utf-8'):
    m = re.match(r'\\expandafter\\def\\csname rv:(.+?)\\endcsname\{(.*)\}\s*$', line)
    if m:
        values[m.group(1)] = m.group(2)
src = open(d + '/main.tex', encoding='utf-8').read()
start = src.index('\\abstract{') + len('\\abstract{')
depth, i = 1, start
while depth:
    c = src[i]
    depth += c == '{'
    depth -= c == '}'
    i += 1
text = src[start:i - 1]
text = re.sub(r'\\rv\{([^}]*)\}', lambda m: values[m.group(1)], text)
text = re.sub(r'\\texttt\{([^}]*)\}', r'\1', text)
text = text.replace('~', ' ').replace('$', '').replace('\\%', '%').replace('{', '').replace('}', '')
words = text.split()
print(len(words))
print(' '.join(words))
