#!/usr/bin/env python3
"""Build the print-quality figure files for the JoWR submission (decision 41; JoWR asks for
"A zip file containing print-quality versions of all figures, if any").

Reads papers/per-person-learning/manuscript/jowr.tex, takes every tikzpicture inside a figure
environment in order of appearance, compiles each one alone with the preamble macros of jowr.tex
(standalone class, the same fonts and pgfplots data), and writes for each figure a vector PDF and a
600 dpi PNG. The figure files are named by the figure number in the article (Figure 1 to 3 in the
body, Figure 4 in the appendix). Writes the zip to the output directory given on the command line.

Usage: python make_jowr_figures.py <output_dir>
"""
import pathlib
import re
import shutil
import subprocess
import sys
import zipfile

TAG = "[jowr-figures]"
ROOT = pathlib.Path(__file__).resolve().parents[3]
MS = ROOT / "papers" / "per-person-learning" / "manuscript"

PREAMBLE = r"""\documentclass[border=4pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb,bm}
\usepackage{tikz}
\usetikzlibrary{positioning,arrows.meta,fit}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usepgfplotslibrary{groupplots}
"""


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = pathlib.Path(sys.argv[1]).resolve()
    work = out / "build"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    tex = (MS / "jowr.tex").read_text(encoding="utf-8")
    # Macros the figures use, copied from the preamble of jowr.tex (fail if one is missing).
    macros = []
    for name in ("figfont", "hmmthree", "hmmten", "arone", "artwo", "arthree"):
        m = re.search(r"^\\newcommand\{\\" + name + r"\}.*$", tex, re.M)
        if not m:
            sys.exit(f"{TAG} macro \\{name} not found in jowr.tex")
        macros.append(m.group(0))
    figures = re.findall(r"\\begin\{figure\}.*?\\end\{figure\}", tex, re.S)
    pictures = []
    for f in figures:
        p = re.findall(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", f, re.S)
        if len(p) != 1:
            sys.exit(f"{TAG} a figure environment has {len(p)} tikzpictures (expected 1)")
        pictures.append(p[0])
    if len(pictures) != 4:
        sys.exit(f"{TAG} found {len(pictures)} figures (expected 4)")
    shutil.copytree(MS / "figdata", work / "figdata")
    made = []
    for i, pic in enumerate(pictures, start=1):
        name = f"Figure{i}"
        doc = PREAMBLE + "\n".join(macros) + "\n\\begin{document}\n" + pic + "\n\\end{document}\n"
        (work / f"{name}.tex").write_text(doc, encoding="utf-8")
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{name}.tex"],
                           cwd=work, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0 or not (work / f"{name}.pdf").exists():
            sys.exit(f"{TAG} {name}: pdflatex failed (see {work / (name + '.log')})")
        r = subprocess.run(["pdftocairo", "-png", "-r", "600", "-singlefile", f"{name}.pdf", name],
                           cwd=work, capture_output=True, text=True)
        if r.returncode != 0 or not (work / f"{name}.png").exists():
            sys.exit(f"{TAG} {name}: pdftocairo failed: {r.stderr.strip()}")
        made += [work / f"{name}.pdf", work / f"{name}.png"]
    zpath = out / "figures.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for p in made:
            z.write(p, p.name)
    print(f"{TAG} wrote {zpath} with {len(made)} files: " + ", ".join(p.name for p in made))


if __name__ == "__main__":
    main()
