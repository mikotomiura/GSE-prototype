"""Print the heading skeleton of LaTeX files with a rough word count per heading block.

Usage: python -I skeleton.py <file.tex> [...]
Words are counted after dropping comments, \rv{...} as one word, and LaTeX commands.
"""
import re
import sys

HEAD = re.compile(r'\\(section|subsection|subsubsection|paragraph)\*?\{([^}]*)\}')
FLOAT = re.compile(r'\\begin\{(table|figure|longtable|sidewaystable|landscape)\*?\}')


def words(text):
    text = re.sub(r'\\rv\{[^}]*\}', ' X ', text)
    text = re.sub(r'\\(label|ref|cite[pt]?|input|include)\*?(\[[^\]]*\])*\{[^}]*\}', ' X ', text)
    text = re.sub(r'\\[a-zA-Z@]+\*?', ' ', text)
    text = re.sub(r'[{}$&~\\]', ' ', text)
    return len([w for w in text.split() if re.search(r'[A-Za-z0-9]', w)])


def strip_comments(src):
    out = []
    for line in src.splitlines():
        out.append(re.sub(r'(?<!\\)%.*', '', line))
    return '\n'.join(out)


for path in sys.argv[1:]:
    src = strip_comments(open(path, encoding='utf-8').read())
    marks = [(m.start(), m.group(1), m.group(2)) for m in HEAD.finditer(src)]
    inputs = re.findall(r'input\{([^}]*)\}', src)
    print(f'== {path}  total ~{words(src)} words, floats {len(FLOAT.findall(src))}, inputs {inputs}')
    bounds = marks + [(len(src), None, None)]
    if marks and marks[0][0] > 0:
        print(f'   (preamble) {words(src[:marks[0][0]])}')
    for (s, kind, title), (e, _, _) in zip(bounds, bounds[1:]):
        block = src[s:e]
        ind = {'section': '', 'subsection': '  ', 'subsubsection': '    ', 'paragraph': '      '}[kind]
        print(f'   {ind}{kind[:4]} {title[:70]}  ~{words(block)}  floats {len(FLOAT.findall(block))}')
