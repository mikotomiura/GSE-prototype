#!/usr/bin/env python3
"""Build the anonymized TMLR manuscript (manuscript/tmlr.tex) from the sn-jnl
main.tex and supplement.tex.

Format only, except three kinds of word changes, each listed in REWORD /
ANON below and recorded in decisions.md:
  - gate-3 rewording of the abstract's first sentence and the introduction's
    first paragraph (researcher's choice, 2026-12-03);
  - anonymization (repository/archive links, "the author" -> "the authors",
    Springer declaration items that only identify the author);
  - "Online Resource 1, S<n>" -> "Appendix S<n>" (the supplement becomes the
    appendix after the references, as the TMLR Author Guidelines allow).

Every replacement must match exactly once; otherwise the script stops.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve()
REPO = HERE.parents[3]
MS = REPO / "papers/per-person-learning/manuscript"


def once(text: str, old: str, new: str, tag: str) -> str:
    n = text.count(old)
    if n != 1:
        sys.exit(f"[to_tmlr] {tag}: expected 1 match, found {n}: {old[:80]!r}")
    return text.replace(old, new)


def between(text: str, start: str, end: str, tag: str) -> str:
    i = text.find(start)
    j = text.find(end)
    if i < 0 or j < 0 or j <= i or text.count(start) != 1 or text.count(end) != 1:
        sys.exit(f"[to_tmlr] {tag}: anchors not found once")
    return text[i + len(start):j]


main = (MS / "main.tex").read_text(encoding="utf-8")
supp = (MS / "supplement.tex").read_text(encoding="utf-8")

# ---------------------------------------------------------------- main body
body = between(main, "\\maketitle\n", "\\bibliography{references}", "main body")
abstract = between(main, "\\abstract{", "}\n\n\\keywords{", "abstract")

# Gate-3 rewording (abstract's first sentence; introduction's first paragraph).
REWORD = [
    (
        "abstract",
        "Adaptive systems that read behaviour logs often fit a model to each person, "
        "and the case for doing so usually rests on beating a model shared across people.",
        "Machine-learning systems that read behaviour logs are often personalized by "
        "fitting a model to each person, and the case for such personalization usually "
        "rests on beating a model shared across people.",
    ),
    (
        "body",
        "Adaptive systems that read behaviour logs, such as writing assistants, tutoring "
        "systems and personalized keyboards, often model each person separately, expecting",
        "Machine-learning systems that read behaviour logs, such as writing assistants, "
        "tutoring systems and personalized keyboards, are often personalized by modelling "
        "each person separately, expecting",
    ),
    (
        "body",
        "Whether this is worth collecting enough data and storing a model for each person",
        "Whether such personalization is worth collecting enough data and storing a model "
        "for each person",
    ),
]
for where, old, new in REWORD:
    if where == "abstract":
        abstract = once(abstract, old, new, "reword abstract")
    else:
        body = once(body, old, new, "reword intro")

# Table 1's last column was set for sn-jnl's smaller type; widen it only.
body = once(
    body,
    "\\begin{tabular}{@{}l r r r r >{\\raggedright\\arraybackslash}p{2.0cm}@{}}",
    "\\begin{tabular}{@{}l r r r r >{\\raggedright\\arraybackslash}p{2.6cm}@{}}",
    "table 1 width",
)

# Supplementary-information paragraph -> lead of the appendix.
supp_info = between(body, "\\bmhead{Supplementary information}\n", "\n\n\\section*{Declarations}",
                    "supplementary information")
supp_info = once(supp_info, "Online Resource 1 (ESM\\_1.pdf) contains sections S1--S16:",
                 "The appendix, after the references, contains sections S1--S16:", "supp info")
i = body.find("% ---------------------------------------------------------------------------\n\\backmatter")
if i < 0:
    sys.exit("[to_tmlr] backmatter not found")
back = body[i:]
body = body[:i]

# Declarations: keep the items that carry content; drop the Springer form items
# that only identify the author (funding none, competing interests, consent for
# publication). Anonymize the links.
def item(name: str) -> str:
    start = f"\\paragraph{{{name}.}} "
    k = back.find(start)
    if k < 0 or back.count(start) != 1:
        sys.exit(f"[to_tmlr] declaration {name} not found once")
    rest = back[k + len(start):]
    ends = [e for e in (rest.find("\n\\paragraph{"), rest.find("\n\n"),
                        rest.find("\n\\bibliography")) if e >= 0]
    return " ".join(rest[:min(ends)].split("\n")) if ends else rest.strip()

ethics = item("Ethics approval and consent to participate")
data = item("Data availability")
code = item("Code availability")
ai = item("Use of AI tools")
code = once(
    code,
    "are available at \\url{https://github.com/mikotomiura/per-person-keystroke-models} "
    "and archived at \\url{https://doi.org/10.5281/zenodo.24817852}.",
    "are available in a public repository with an archived release (links withheld for "
    "anonymous review; an anonymized copy is provided as supplementary material).",
    "anon code links",
)
ai = once(ai, "the author checked", "the authors checked", "anon ai")
for t in (ethics, data, code, ai):
    for bad in ("github", "zenodo", "Miura", "mikotomiura", "Hiroshima"):
        if bad.lower() in t.lower():
            sys.exit(f"[to_tmlr] identity left in declarations: {bad}")

statements = (
    "% ---------------------------------------------------------------------------\n"
    "\\subsubsection*{Ethics statement}\n" + ethics + "\n\n"
    "\\subsubsection*{Data and code availability}\n" + data + " " + code + "\n\n"
    "\\subsubsection*{Use of AI tools}\n" + ai + "\n\n"
)

# Cross-references to the supplement.
body = body.replace("\\Sref", "\\Aref")
statements = statements.replace("\\Sref", "\\Aref")
if "\\Sref" in body + statements:
    sys.exit("[to_tmlr] \\Sref left")
abstract_has_sref = "\\Sref" in abstract
if abstract_has_sref:
    sys.exit("[to_tmlr] abstract cites the supplement")

# ---------------------------------------------------------------- supplement
sbody = between(supp, "\\tableofcontents\n", "\\bibliographystyle{plainnat}", "supp body")
lead = between(supp, "\\maketitle\n\n", "\n\n\\tableofcontents", "supp lead")
sbody = once(sbody, "checked by the author against", "checked by the authors against", "anon s1")
sbody = once(sbody, "The author's check on the raw data", "The authors' check on the raw data", "anon s3")
# S15 names a branch of the project repository and a commit; withhold them.
sbody = once(
    sbody,
    "(repository branch \\texttt{exp/gse-per-person-window-overlap}, commit 298d56e7)",
    "(in a version-controlled repository; branch and commit withheld for anonymous review)",
    "anon s15 branch",
)
# Two tables were set for the supplement's 6.7in text width; TMLR's is 6.5in.
# Only the column separation changes.
sbody = once(
    sbody,
    "\\begin{small}\n\\begin{longtable}{>{\\raggedright}p{2.4cm}>{\\raggedright}p{2.6cm}",
    "\\begin{small}\\setlength{\\tabcolsep}{4pt}\n\\begin{longtable}{>{\\raggedright}p{2.4cm}>{\\raggedright}p{2.6cm}",
    "prior table width",
)
sbody = once(
    sbody,
    "\\centering\\scriptsize\\setlength{\\tabcolsep}{2.8pt}\n\\caption{CoAuthor 15-session panel (17 writers).}",
    "\\centering\\scriptsize\\setlength{\\tabcolsep}{1.6pt}\n\\caption{CoAuthor 15-session panel (17 writers).}",
    "p15 table width",
)
for bad in ("Miura", "mikotomiura", "Hiroshima", "github.com", "10.5281/zenodo", "User Modeling",
            "Online Resource", "ESM"):
    if bad.lower() in (sbody + lead).lower():
        sys.exit(f"[to_tmlr] left in supplement: {bad}")
for bad in ("Miura", "mikotomiura", "Hiroshima", "github.com", "10.5281/zenodo", "Online Resource",
            "ESM", "the author ", "The author "):
    if bad.lower() in (body + abstract).lower():
        sys.exit(f"[to_tmlr] left in main: {bad}")

PREAMBLE = r"""% Anonymized TMLR submission. Generated by
% .steering/20261125-paper3-next-venue/paper-write/to_tmlr.py from main.tex and
% supplement.tex (sn-jnl). Edit the sources or the script, not this file.
% OpenReview keywords: personalization, machine learning, evaluation protocol,
% baselines, hidden Markov models, keystroke logs.
\documentclass[10pt]{article}
\usepackage{tmlr}
\usepackage[hidelinks,bookmarksdepth=2]{hyperref}
\usepackage{url}
\usepackage{amsmath,amssymb}
\usepackage{booktabs}
\usepackage{graphicx}
\usepackage{longtable}
\usepackage{array}
\usepackage{tikz}
\usetikzlibrary{positioning,arrows.meta,fit}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usepgfplotslibrary{groupplots}
\usepackage{titletoc}
% Lettering in figures at 8 pt.
\newcommand{\figfont}{\fontsize{8}{9.5}\selectfont}

% Sections S1--S16 are the appendix, after the references.
\newcommand{\Aref}[1]{\hyperref[S#1]{Appendix~S#1}}
\newcommand{\e}[2]{#1e$#2$}
% Structures are named in words in the text, tables and figures.
\newcommand{\hmmthree}{\mbox{3-state} HMM}
\newcommand{\hmmten}{\mbox{10-state} HMM}
\newcommand{\arone}{\mbox{1-state} \mbox{AR-HMM}}
\newcommand{\artwo}{\mbox{2-state} \mbox{AR-HMM}}
\newcommand{\arthree}{\mbox{3-state} \mbox{AR-HMM}}
\newcommand{\Ssec}[2]{\section{#2}\label{S#1}}

\title{Per-person sequence models of keystroke behaviour: most of the gain over a shared model vanishes against stronger comparisons}
\author{Anonymous authors\\Paper under double-blind review}

\raggedbottom
\begin{document}
\maketitle

\begin{abstract}
"""

out = (
    PREAMBLE
    + abstract
    + "\n\\end{abstract}\n\n"
    + body.rstrip()
    + "\n\n"
    + statements
    + "\\bibliography{references}\n\\bibliographystyle{tmlr}\n\n"
    + "% ---------------------------------------------------------------------------\n"
    + "\\clearpage\n\\appendix\n"
    + "\\renewcommand{\\thesection}{S\\arabic{section}}\n"
    + "\\setcounter{table}{0}\\renewcommand{\\thetable}{S\\arabic{table}}\\renewcommand{\\theHtable}{S\\arabic{table}}\n"
    + "\\setcounter{figure}{0}\\renewcommand{\\thefigure}{S\\arabic{figure}}\\renewcommand{\\theHfigure}{S\\arabic{figure}}\n"
    + "\\section*{Appendix}\n"
    + supp_info.strip()
    + "\n\n"
    + lead.strip()
    + "\n\n\\dottedcontents{section}[3.2em]{}{2.8em}{1pc}\n\\startcontents[app]\n\\printcontents[app]{}{1}{\\setcounter{tocdepth}{1}}\n"
    + sbody.rstrip()
    + "\n\n\\end{document}\n"
)
# Check the whole output, not only the pieces (cross-review 2026-12-04).
low = out.lower()
for bad in ("miura", "mikotomiura", "hiroshima", "mmiura", "github.com", "10.5281/zenodo",
            "independent researcher", "user modeling and", "online resource", "esm\\_1",
            "exp/gse", "gse-per-person", "the author ", "the author's", "\\sref"):
    if bad in low:
        sys.exit(f"[to_tmlr] left in output: {bad}")
(MS / "tmlr.tex").write_text(out, encoding="utf-8")
print(f"[to_tmlr] wrote {MS / 'tmlr.tex'} ({len(out)} chars)")
