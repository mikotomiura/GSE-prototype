#!/usr/bin/env python3
"""Build the MBR (Multivariate Behavioral Research) submission files from the
sn-jnl main.tex and supplement.tex (decision 13):

  manuscript/mbr.tex             main document, suitable for blind review
  manuscript/mbr-titlepage.tex   title page: author, funding, disclosure, data availability
  manuscript/mbr-supplement.tex  supplementary material (S1--S16), anonymized

Format only, except the word changes listed in WORDS below and recorded in
decisions.md (decision 14):
  - the abstract is rewritten to MBR's limit of 200 words (numbers unchanged);
  - one paragraph is added to the introduction (the evaluation question for
    methodologists; cites Molenaar 2004 and two MBR articles);
  - anonymization for blind review (links, "the author");
  - "Online Resource 1, S<n>" -> "Supplementary Material, S<n>".

Every replacement must match exactly once; otherwise the script stops.
The rules are MBR's Instructions for Authors, read in full on 2026-12-17
(venue-fit-v2.md section 5.3).
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve()
REPO = HERE.parents[3]
MS = REPO / "papers/per-person-learning/manuscript"
TAG = "[to_mbr]"


def once(text: str, old: str, new: str, tag: str) -> str:
    n = text.count(old)
    if n != 1:
        sys.exit(f"{TAG} {tag}: expected 1 match, found {n}: {old[:80]!r}")
    return text.replace(old, new)


def between(text: str, start: str, end: str, tag: str) -> str:
    if text.count(start) != 1 or text.count(end) != 1:
        sys.exit(f"{TAG} {tag}: anchors not found once")
    i = text.find(start)
    j = text.find(end)
    if j <= i:
        sys.exit(f"{TAG} {tag}: anchors out of order")
    return text[i + len(start):j]


def words(tex: str) -> int:
    """Rough count of rendered words: drop commands' names, keep their text."""
    s = re.sub(r"\$[^$]*\$", " X ", tex)          # a formula counts as one word
    s = re.sub(r"\\[a-zA-Z]+\*?", " ", s)
    s = re.sub(r"[{}~\\]", " ", s)
    return len([w for w in s.split() if re.search(r"[A-Za-z0-9]", w)])


main = (MS / "main.tex").read_text(encoding="utf-8").replace("\r\n", "\n")
supp = (MS / "supplement.tex").read_text(encoding="utf-8").replace("\r\n", "\n")

title = between(main, "\\title[Per-person sequence models of keystroke behaviour]{", "}\n\n\\author*", "title")
old_abstract = between(main, "\\abstract{", "}\n\n\\keywords{", "abstract")
body = between(main, "\\maketitle\n", "\\bibliography{references}", "main body")

# ---------------------------------------------------------------- words
ABSTRACT = (
    "Per-person models are usually justified by how much they beat a model shared across "
    "people. On public "
    "keystroke logs, we show that this argument depends on the comparison. Typing was coded "
    "per second as one of 26 rhythm symbols, and models were scored on each writer's later "
    "sessions. In co-writing data, a per-writer three-state hidden Markov model beat a shared "
    "model of the same structure by up to 0.19 nats per symbol, "
    "yet lost to every writer's own first-order Markov chain. Against a "
    "stronger shared structure, with structure and shrinkage chosen on other writers, the "
    "advantage at five and fifteen training sessions shrank more than "
    "thirtyfold: to about $5\\times10^{-4}$ nats per symbol, or to $3.4\\times10^{-3}$ and "
    "$5.2\\times10^{-3}$ when the smoothing was also chosen on other writers (post hoc). "
    "Neither remainder could be attributed to stable differences between writers, and a ratio "
    "of this size also arose in synthetic writers with stable planted differences. In "
    "programming data, the shared model itself was chosen. The analyses were exploratory. "
    "Before crediting a gain to per-person modelling, studies should compare with the "
    "person's own first-order chain and with a stronger shared model chosen on other people."
)
# Every number of the new abstract must already be in the old one.
num = re.compile(r"\d+(?:\.\d+)?")
missing = set(num.findall(ABSTRACT)) - set(num.findall(old_abstract))
if missing:
    sys.exit(f"{TAG} abstract has numbers not in main.tex's abstract: {sorted(missing)}")
n_abs = words(ABSTRACT)
if n_abs > 200:
    sys.exit(f"{TAG} abstract has {n_abs} words (> 200)")

INTRO_ANCHOR = (
    "no study that compared a per-person model with both a stronger shared model and the "
    "person's own simple baseline on the person's later data.\n\n"
)
INTRO_ADD = (
    "The decision matters beyond keystrokes. Whether to model each person separately is a "
    "recurring question for intensive longitudinal data, because structure found across "
    "people need not hold within a person \\citep{Molenaar2004}. Methods that pool "
    "information across individuals have been compared by how well they recover planted "
    "subgroups in Monte Carlo simulations \\citep{ParkFisher2024,ParkChow2024}. When the "
    "decision is argued instead from the prediction of each person's later data, its outcome "
    "can depend on what the per-person model is compared with, and this paper shows how much. "
    "We do not propose a new estimator; the contribution is to the evaluation: on one public "
    "dataset, the per-person gain shown by a same-structure comparison is more than thirtyfold "
    "larger than what remains against a stronger comparison chosen on other people, and the "
    "checks we report state what such a remainder can and cannot be attributed to.\n\n"
)
body = once(body, INTRO_ANCHOR, INTRO_ANCHOR + INTRO_ADD, "intro paragraph")

# ---------------------------------------------------------------- notation
# MBR: matrices in bold uppercase.
body = once(body, "transition matrix $\\Pi$, an HMM emits $y_t$ with probability $B_{z_t y_t}$ and an AR-HMM with probability $A^{(z_t)}_{y_{t-1} y_t}$",
            "transition matrix $\\boldsymbol{\\Pi}$, an HMM emits $y_t$ with probability $\\mathbf{B}_{z_t y_t}$ and an AR-HMM with probability $\\mathbf{A}^{(z_t)}_{y_{t-1} y_t}$",
            "bold matrices (model)")
body = once(body, "(Dirichlet priors on every row of $\\Pi$, $B$ and $A^{(j)}$)",
            "(Dirichlet priors on every row of $\\boldsymbol{\\Pi}$, $\\mathbf{B}$ and $\\mathbf{A}^{(j)}$)",
            "bold matrices (priors)")

# ---------------------------------------------------------------- back matter
i = body.find("% ---------------------------------------------------------------------------\n\\backmatter")
if i < 0:
    sys.exit(f"{TAG} backmatter not found")
back = body[i:]
body = body[:i]


def item(name: str) -> str:
    start = f"\\paragraph{{{name}.}} "
    if back.count(start) != 1:
        sys.exit(f"{TAG} declaration {name} not found once")
    rest = back[back.find(start) + len(start):]
    ends = [e for e in (rest.find("\n\\paragraph{"), rest.find("\n\n")) if e >= 0]
    return " ".join(rest[:min(ends)].split("\n")) if ends else rest.strip()


supp_info = between(back, "\\bmhead{Supplementary information}\n", "\n\n\\section*{Declarations}", "supp info")
supp_info = once(supp_info, "Online Resource 1 (ESM\\_1.pdf) contains sections S1--S16:",
                 "The supplementary material contains sections S1--S16:", "supp info lead")
ethics = item("Ethics approval and consent to participate")
data = item("Data availability")
code = item("Code availability")
ai = item("Use of AI tools")

code_blind = once(
    code,
    "are available at \\url{https://github.com/mikotomiura/per-person-keystroke-models} "
    "and archived at \\url{https://doi.org/10.5281/zenodo.24817852}.",
    "are available in a public repository with an archived release (links on the title page; "
    "an anonymized copy of the repository is provided as supplementary material).",
    "blind code links",
)
ai = once(ai, "the author checked every cited statement against its source and every reported "
              "value against the analysis records,",
          "every cited statement was checked against its source and every reported value "
          "against the analysis records,", "blind ai")

statements = (
    "% ---------------------------------------------------------------------------\n"
    "\\section*{Supplementary material}\n" + supp_info + "\n\n"
    "\\section*{Data and code}\n" + data + " " + code_blind + "\n\n"
    "\\section*{Ethics}\n" + ethics + "\n\n"
    "\\section*{Declaration of generative AI use}\n" + ai + "\n\n"
)

body = body + statements

# ---------------------------------------------------------------- tables
# Tables go on individual pages after the references (endfloat). APA 7 (7.13) allows a
# single-spaced table body; the type is one step smaller. The widths of the main table
# were set for sn-jnl's narrower text block; only the widths change.
if body.count("\\begin{table}[t]\n") != 4:
    sys.exit(f"{TAG} expected 4 tables")
body = body.replace("\\begin{table}[t]\n", "\\begin{table}[t]\n\\singlespacing\\small\n")
body = once(
    body,
    "\\begin{tabular}{@{}>{\\raggedright}p{1.75cm} >{\\raggedright}p{1.95cm} >{\\raggedright}p{2.25cm} l >{\\raggedright}p{2.9cm} >{\\raggedright\\arraybackslash}p{2.0cm}@{}}",
    "\\begin{tabular}{@{}>{\\raggedright}p{2.2cm} >{\\raggedright}p{2.3cm} >{\\raggedright}p{2.9cm} l >{\\raggedright}p{3.9cm} >{\\raggedright\\arraybackslash}p{2.6cm}@{}}",
    "main table widths",
)

# ---------------------------------------------------------------- figures
# MBR: "Figures should be saved separately from the text" and the main document ends
# with "figures; figure captions (as a list)". Each figure environment is taken out of
# the text (its number and label stay in place, so \ref keeps working), its drawing goes
# to mbr-figures.tex, and its caption goes to the list at the end of mbr.tex.
fig_re = re.compile(r"\\begin\{figure\}\[t\]\n(.*?)\\end\{figure\}\n", re.S)
figs = fig_re.findall(body)
if len(figs) != 4:
    sys.exit(f"{TAG} expected 4 figures, found {len(figs)}")
captions, drawings, labels = [], [], []
for f in figs:
    m = re.search(r"\\caption\{(.*)\}\n\\label\{(fig:[a-z]+)\}\n?$", f, re.S)
    if not m:
        sys.exit(f"{TAG} figure without a final caption and label")
    captions.append(m.group(1))
    labels.append(m.group(2))
    drawings.append(f[:m.start()])
k = 0


def _fig(_m):
    global k
    lab = labels[k]
    k += 1
    return "\\refstepcounter{figure}\\label{" + lab + "}%\n"


body = fig_re.sub(_fig, body)
caption_list = "\\clearpage\n\\section*{Figure captions}\n" + "".join(
    "\\noindent\\textit{Figure~" + str(i + 1) + ".} " + c + "\\par\\medskip\n"
    for i, c in enumerate(captions)
)

PREAMBLE = r"""% MBR submission: main document suitable for blind review. Generated by
% .steering/20261125-paper3-next-venue/paper-write/to_mbr.py from main.tex; do not edit by hand.
% Author details, funding, disclosure and data availability are on the title page (mbr-titlepage.tex).
\documentclass[man,12pt,mask,donotrepeattitle]{apa7}
\usepackage[american]{babel}
\usepackage{csquotes}
\usepackage[style=apa,backend=biber,natbib=true,doi=true]{biblatex}
\addbibresource{references.bib}
\usepackage{amsmath,amssymb,bm}
\usepackage{booktabs}
\usepackage{graphicx}
\usepackage{array}
\usepackage{tikz}
\usetikzlibrary{positioning,arrows.meta,fit}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usepgfplotslibrary{groupplots}
% \singlespacing in the tables (see the tables block of to_mbr.py).
\usepackage{setspace}
% Numbered sections, so that the cross-references of main.tex keep their targets.
\setcounter{secnumdepth}{2}
% Lettering in figures at 8 pt.
\newcommand{\figfont}{\fontsize{8}{9.5}\selectfont}
\newcommand{\Sref}[1]{Supplementary Material, S#1}
\newcommand{\hmmthree}{\mbox{3-state} HMM}
\newcommand{\hmmten}{\mbox{10-state} HMM}
\newcommand{\arone}{\mbox{1-state} \mbox{AR-HMM}}
\newcommand{\artwo}{\mbox{2-state} \mbox{AR-HMM}}
\newcommand{\arthree}{\mbox{3-state} \mbox{AR-HMM}}

"""

KEYWORDS = ("idiographic modelling, personalization, model comparison, evaluation design, "
            "hidden Markov models, keystroke logs")

doc = (
    PREAMBLE
    + "\\title{" + title + "}\n"
    + "\\shorttitle{Per-person sequence models}\n"
    + "\\authorsnames{Anonymous}\n\\authorsaffiliations{Anonymous}\n"
    + "\\abstract{" + ABSTRACT + "}\n"
    + "\\keywords{" + KEYWORDS + "}\n\n"
    + "\\begin{document}\n\\maketitle\n"
    + body
    + "\\printbibliography\n\n"
    + "\\processdelayedfloats\n"
    + caption_list
    + "\\end{document}\n"
)

FIGURES = (
    "% MBR figures (saved separately from the text). Generated by to_mbr.py from main.tex.\n"
    "\\documentclass[12pt]{article}\n\\usepackage[margin=1in]{geometry}\n"
    "\\usepackage{amsmath,amssymb,bm,graphicx,tikz,pgfplots}\n"
    "\\usetikzlibrary{positioning,arrows.meta,fit}\n\\pgfplotsset{compat=1.18}\n"
    "\\usepgfplotslibrary{groupplots}\n\\pagestyle{empty}\n"
    + PREAMBLE[PREAMBLE.index("% Lettering"):].replace("\\newcommand{\\Sref}[1]{Supplementary Material, S#1}\n", "")
    + "\\begin{document}\n"
    + "".join("\\noindent\\textbf{Figure " + str(i + 1) + "}\\par\\bigskip\n" + d + "\\clearpage\n"
              for i, d in enumerate(drawings))
    + "\\end{document}\n"
)
if "\\caption" in FIGURES or "\\ref{" in FIGURES:
    sys.exit(f"{TAG} caption or reference left in the figure file")

# ---------------------------------------------------------------- title page
TITLEPAGE = (
    "% MBR title page (separate file). Generated by to_mbr.py from main.tex.\n"
    "\\documentclass[man,12pt]{apa7}\n\\usepackage[american]{babel}\n\\usepackage{csquotes}\n"
    "\\title{" + title + "}\n\\shorttitle{Per-person sequence models}\n"
    "\\authorsnames{Mikoto Miura}\n\\authorsaffiliations{Independent Researcher, Hiroshima, Japan}\n"
    "\\authornote{Correspondence concerning this article should be addressed to Mikoto Miura, "
    "Email: \\texttt{mmiura.network@gmail.com}.\n\n"
    "\\textbf{Funding details.} No funding was received for the work reported in this article.\n\n"
    "\\textbf{Disclosure statement.} The author reports there are no competing interests to declare.\n\n"
    "\\textbf{Data availability statement.} " + data + " " + code + "}\n"
    "\\begin{document}\n\\maketitle\n\\end{document}\n"
)
TITLEPAGE = re.sub(r"\\Sref\{(\d+)\}", r"the supplementary material, S\1", TITLEPAGE)
for key, txt in (("Lee2022", "Lee et al., 2022"), ("Edwards2023", "Edwards et al., 2023")):
    TITLEPAGE = once(TITLEPAGE, "\\citep{" + key + "}", "(" + txt + ")", "titlepage cite " + key)
if "\\cite" in TITLEPAGE:
    sys.exit(f"{TAG} citation left on the title page")

# ---------------------------------------------------------------- supplement
sup = supp
sup = once(sup, "% Online Resource 1 (supplementary information, file ESM_1.pdf) for the manuscript in main.tex.",
           "% Supplementary material for the MBR submission. Generated by to_mbr.py from supplement.tex; do not edit by hand.",
           "supp header")
sup = once(sup, "\\newcommand{\\journalline}{Journal: User Modeling and User-Adapted Interaction\\\\}\n", "",
           "supp journal line")
sup = once(sup,
           "\\title{Online Resource 1\\\\[2pt]\\large Supplementary information for ``Per-person sequence models of keystroke behaviour: what remains of the gain against stronger comparisons''}",
           "\\title{Supplementary material\\\\[2pt]\\large for ``" + title + "''}",
           "supp title")
sup = once(sup,
           "\\author{Mikoto Miura\\\\[2pt]\\small Independent Researcher, Hiroshima, Japan\\\\ \\small \\journalline Corresponding author: Mikoto Miura, \\texttt{mmiura.network@gmail.com}}",
           "\\author{}", "supp author")
sup = once(sup, "checked by the author against", "checked against", "blind s1")
sup = once(sup, "The author's check on the raw data", "A check on the raw data", "blind s3")
sup = once(sup,
           "(repository branch \\texttt{exp/gse-per-person-window-overlap}, commit 298d56e7)",
           "(in a version-controlled repository; branch and commit withheld for blind review)",
           "blind s15 branch")
# Bold matrices in S4 (the same objects as in the main text).
sup = once(sup, "a transition matrix $\\Pi$ ($K\\times K$) and emissions $B$ ($K\\times26$); an AR-HMM has $\\pi$, $\\Pi$, first-symbol emissions $H$ ($K\\times26$) and transition tables $A^{(j)}$",
           "a transition matrix $\\boldsymbol{\\Pi}$ ($K\\times K$) and emissions $\\mathbf{B}$ ($K\\times26$); an AR-HMM has $\\pi$, $\\boldsymbol{\\Pi}$, first-symbol emissions $\\mathbf{H}$ ($K\\times26$) and transition tables $\\mathbf{A}^{(j)}$",
           "supp bold S4 a")
sup = once(sup, "\\,B_{j y_t}$ (HMM)", "\\,\\mathbf{B}_{j y_t}$ (HMM)", "supp bold S4 b")
sup = once(sup, "every entry of $\\pi$ and $\\Pi$ and 0.5 for every entry of $B$, $H$ and $A^{(j)}$",
           "every entry of $\\pi$ and $\\boldsymbol{\\Pi}$ and 0.5 for every entry of $\\mathbf{B}$, $\\mathbf{H}$ and $\\mathbf{A}^{(j)}$",
           "supp bold S4 c")
sup = sup.replace("Online Resource~1, S", "S")

# ---------------------------------------------------------------- checks
BAD_ALL = ("mikotomiura", "github.com", "10.5281/zenodo", "exp/gse", "gse-per-person",
           "Online Resource", "ESM", "User Modeling", "GSE")
for name, text in (("mbr.tex", doc), ("mbr-figures.tex", FIGURES), ("mbr-supplement.tex", sup)):
    low = text.lower()
    for bad in BAD_ALL + ("Miura", "Hiroshima", "mmiura", "the author ", "The author "):
        if bad.lower() in low:
            sys.exit(f"{TAG} identity or old venue left in {name}: {bad}")
if "\\citep{Molenaar2004}" not in doc:
    sys.exit(f"{TAG} intro paragraph missing")

for name, text in (("mbr.tex", doc), ("mbr-titlepage.tex", TITLEPAGE), ("mbr-figures.tex", FIGURES), ("mbr-supplement.tex", sup)):
    (MS / name).write_text(text, encoding="utf-8", newline="\n")
print(f"{TAG} wrote mbr.tex, mbr-titlepage.tex, mbr-figures.tex, mbr-supplement.tex; abstract {n_abs} words")
