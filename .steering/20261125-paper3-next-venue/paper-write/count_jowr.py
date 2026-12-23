#!/usr/bin/env python3
"""Body words of jowr.tex as JoWR counts them (excluding tables, references and abstract):
the text from the introduction to the conclusion, with figure captions and headings, without
tables and figure code. Writes a stripped copy and runs texcount on it."""
import pathlib, re, subprocess, sys, tempfile
ms = pathlib.Path(__file__).resolve().parents[3] / "papers/per-person-learning/manuscript"
t = (ms / "jowr.tex").read_text(encoding="utf-8")
b = t[t.index("\\section{Introduction}"):t.index("\\section*{Author note}")]
b = re.sub(r"\\begin\{table\}.*?\\end\{table\}", "", b, flags=re.S)
b = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", "", b, flags=re.S)
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "body.tex"
    f.write_text("\\documentclass{article}\\begin{document}\n" + b + "\n\\end{document}\n", encoding="utf-8")
    out = subprocess.run(["texcount", "-sum", "-sub=section", str(f)], capture_output=True, text=True).stdout
keep = [l for l in out.splitlines() if re.search(r"Words in text|Words in head|outside text|Section:", l)]
print("\n".join(keep))
n = [int(re.search(r"\d+", l).group(0)) for l in out.splitlines() if re.search(r"Words in text|Words in head|outside text", l)]
print(f"body (text + headings + figure captions): {sum(n)}")
