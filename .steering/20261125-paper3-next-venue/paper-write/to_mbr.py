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
# Revision after attack-me revision-mbr round 1 (decision 18): the abstract restores the
# overlapping 30-second windows, the grids widened after seeing results, "not ruled out",
# and states that the ratio compares medians of differences against two shared models.
ABSTRACT = (
    # (control characters are checked after the abstract: a "\t" in a non-raw string once
    # turned "\times" into a tab)
    "Per-person models are often justified by beating a model shared across people. On "
    "public keystroke logs, this argument depended on the comparison. "
    "Typing was coded per second as one of 26 rhythm symbols over overlapping 30-second "
    "windows; models were scored on each writer's later sessions. In co-writing data, a "
    "per-writer three-state hidden Markov model beat a same-structure shared model by "
    "up to 0.19 nats per symbol, yet lost to every writer's own first-order Markov chain. "
    "Against a stronger shared model, with structure and shrinkage chosen on other writers, "
    "the remainder at five and fifteen training sessions was about "
    "$5\\times10^{-4}$, or $3.4\\times10^{-3}$ and $5.2\\times10^{-3}$ when "
    "the smoothing was also chosen so (post hoc): in the median, over thirtyfold "
    "below the gain, a difference against another shared model. It could not be "
    "attributed to stable differences between writers, nor were differences up to "
    "$3\\times10^{-2}$ ruled out; synthetic writers with stable differences also gave "
    "a thirtyfold ratio. In programming data, the protocol chose the shared model itself. "
    "The analyses were exploratory; grids were widened after seeing results. Before "
    "crediting a gain to per-person modelling, studies should compare with the person's own "
    "first-order chain and a stronger shared model chosen on other people."
)
# Every number of the new abstract must already be in the old one.
num = re.compile(r"\d+(?:\.\d+)?")
missing = set(num.findall(ABSTRACT)) - set(num.findall(old_abstract))
if missing:
    sys.exit(f"{TAG} abstract has numbers not in main.tex's abstract: {sorted(missing)}")
if re.search(r"[\x00-\x08\x0b-\x1f]", ABSTRACT):
    sys.exit(f"{TAG} control character in the abstract")
n_abs = words(ABSTRACT)
if n_abs > 200:
    sys.exit(f"{TAG} abstract has {n_abs} words (> 200)")

# Revision (decision 18, verdict item 1): the paragraph now follows the summary of results,
# so that CoAuthor and the symbols are defined; generality is a hypothesis; the ratio is a
# ratio of medians of differences against two shared models; synthetic writers only state
# the detection limit.
INTRO_ANCHOR = (
    "In programming data (CS1), the shared model itself is chosen.\n\n"
)
INTRO_ADD = (
    "Whether to model each person separately is a recurring question for intensive "
    "longitudinal data, because structure found across people need not hold within a person "
    "\\citep{Molenaar2004}. Methods that pool information across individuals are often "
    "compared by how well they recover planted subgroups in Monte Carlo simulations "
    "\\citep{ParkFisher2024,ParkChow2024}. We argue the decision instead from the prediction "
    "of each person's later data, as in comparisons of no, complete and partial pooling by "
    "cross-validated prediction (Section~\\ref{sec:related}), and show that its outcome "
    "depends on what the per-person model is compared with. We do not propose a new "
    "estimator. The contribution is to the evaluation: a mechanism by which a structure too "
    "simple for the data turns into an apparent per-person gain, and a cheap check that "
    "exposes it; the checks we report state what the remainder can and cannot be attributed "
    "to, and synthetic writers serve only to state what the protocol can detect. The same reasoning may apply, as a hypothesis not tested "
    "here, wherever consecutive observations are strongly dependent and per-person and shared "
    "models are compared within one structure.\n\n"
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
# The shared model's expected counts are a collection of matrices (verdict item 7).
if body.count("\\bar S") != 3:
    sys.exit(f"{TAG} expected 3 occurrences of \\bar S in the body")
body = body.replace("\\bar S", "\\bar{\\mathbf{S}}")

# ---------------------------------------------------------------- revision (decision 18)
# attack-me revision-mbr round 1, verdict section 3, items 1-9, and the empirical Bayes
# check (decision 17). Prespecified sentences of Sections 4.6 and 4.7 (and of the places the
# step comparison fixed in contribution (1), Section 4.2 and the Discussion) move without
# change of words to S15 and S16; the main text summarizes them (a change of placement,
# recorded as a deviation).

SECNUM = {"sec:intro": "1", "sec:related": "2", "sec:methods": "3", "sec:data": "3.1",
          "sec:symbols": "3.2", "sec:models": "3.3", "sec:eval": "3.4",
          "sec:checks-method": "3.5", "sec:sens-method": "3.6", "sec:results": "4",
          "sec:res-hmm": "4.1", "sec:res-chain": "4.2", "sec:res-protocol": "4.3",
          "sec:res-smooth": "4.4", "sec:res-sens": "4.5", "sec:res-step": "4.6",
          "sec:res-source": "4.7", "sec:discussion": "5", "sec:limits": "6",
          "sec:conclusion": "7", "fig:step": "4"}


def for_supplement(tex: str) -> str:
    """Main-text cross-references in a quotation moved to the supplement."""
    def ref(m):
        lab = m.group(1)
        if lab not in SECNUM:
            sys.exit(f"{TAG} unknown label in moved text: {lab}")
        return SECNUM[lab]
    tex = re.sub(r"\\ref\{([^}]+)\}", ref, tex)
    return re.sub(r"\\Sref\{(\d+)\}", r"S\1", tex)


def cut(text: str, start: str, end: str, tag: str):
    """Return (the text between start and end, text with it removed); anchors stay."""
    if text.count(start) != 1 or text.count(end) != 1:
        sys.exit(f"{TAG} {tag}: anchors not found once")
    i = text.find(start) + len(start)
    j = text.find(end)
    if j <= i:
        sys.exit(f"{TAG} {tag}: anchors out of order")
    return text[i:j], text[:i] + text[j:]


# Contribution (1): scope as on CoAuthor and the symbols (verdict item 1, auditor B4).
body = once(body,
            "(1) A finding: for sequence models of keystroke behaviour, the per-person gain shown by a "
            "same-structure comparison is more than thirtyfold larger than the remainder against a stronger "
            "comparison chosen on other people",
            "(1) A finding: on CoAuthor, for overlapping, smoothed rhythm symbols, the median per-person gain "
            "shown by a same-structure comparison is more than thirtyfold the median remainder against a "
            "stronger comparison chosen on other people",
            "contribution 1 scope")
MOVED_C1 = ("In an added comparison in unsmoothed symbols, conditioned on the known ends and with the step's "
            "components not separated, the prediction that a difference in the same-structure gain between "
            "steps remains at an equal number of symbols was not supported; the same number of symbols did "
            "not carry the same independent information (Section~\\ref{sec:res-step}).")
body = once(body, MOVED_C1,
            "An added comparison of steps, conceived after the two ends were known, did not support the guess "
            "that the step, rather than the number of symbols, drives the shrinkage of the gain with "
            "non-overlapping windows (Section~\\ref{sec:res-step}).",
            "contribution 1 step")
# Contribution (2): the own chain also needs the person's training data (R3 m3).
body = once(body, "Designers can fit it next to any per-person sequence model before deciding to collect per-person data;",
            "Designers can fit it from the same training data next to any per-person sequence model, before "
            "investing in per-person models;", "contribution 2")
# Contribution (3) and the limitations: the detection limit is that of the second null (R1 9).
body = once(body, "and that planted differences up to $3\\times10^{-2}$ were not reliably detected;",
            "and that, in the second null, planted differences up to $3\\times10^{-2}$ were not reliably "
            "detected;", "contribution 3 second null")
body = once(body, "planted differences up to $3\\times10^{-2}$ were not reliably detected at the fixed base smoothing,",
            "planted differences up to $3\\times10^{-2}$ were not reliably detected in the second null at the "
            "fixed base smoothing,", "limits second null")
# Introduction, summary of results: the ratio is one of medians against two shared models (E).
body = once(body, "applied to both models (post hoc): more than thirtyfold below the gain.",
            "applied to both models (post hoc): in the median more than thirtyfold below the gain, which is "
            "a difference against a different shared model.", "intro ratio")

# Related work: the lineage of person-specific, pooled and multilevel models (verdict item 2).
LINEAGE = (
    "\\paragraph{Person-specific, pooled and multilevel models.}\n"
    "Between fitting each person separately and pooling all persons, multilevel models of intensive "
    "longitudinal data pool partially by treating person-specific parameters as random effects whose "
    "spread is estimated from the data, as in multilevel vector autoregressions \\citep{Bringmann2013}, "
    "dynamic structural equation models \\citep{Asparouhov2018}, and mixed Markov and hidden Markov models "
    "with random effects on the transitions \\citep{deHaanRietdijk2017,Altman2007,AartsHaslbeck2025}. "
    "Such methods are often evaluated by recovering planted subgroups in simulations "
    "\\citep{ParkFisher2024,ParkChow2024}; no, complete and partial pooling can also be compared by "
    "cross-validated prediction \\citep{Gelman2006}. We take the predictive route, on each person's later "
    "data, and ask how the per-person model's apparent advantage depends on the shared model it is "
    "compared with.\n\n"
)
body = once(body, "\\paragraph{Adaptation, pooling and smoothing.}\n",
            LINEAGE + "\\paragraph{Adaptation, pooling and smoothing.}\n", "lineage paragraph")
body = once(body,
            "as in speaker adaptation \\citep{Gauvain1994,Reynolds2000}, not a multilevel HMM with person-level "
            "random effects \\citep{Altman2007,AartsHaslbeck2025}.",
            "as in speaker adaptation \\citep{Gauvain1994,Reynolds2000}; its shrinkage is chosen on other "
            "people's predictions rather than estimated as in a multilevel model (Section~\\ref{sec:models}).",
            "adaptation paragraph")

# Methods: MAP adaptation versus a multilevel HMM, and the empirical Bayes check (item 8, decision 17).
body = once(body, "The sequence models have no person-level intercept.",
            "The sequence models have no person-level intercept. This is not a multilevel HMM, in which "
            "person-specific parameters are random effects whose spread is estimated with the shared "
            "parameters, often in a fully Bayesian fit with normal random effects on a logit scale "
            "\\citep{Altman2007,AartsHaslbeck2025}. Here $\\tau$, the precision of Dirichlet random effects "
            "centred on $\\bar{\\mathbf{S}}$, is chosen on other writers' predictions; a post hoc check "
            "estimates it by empirical Bayes instead \\citep{Beal2003,Minka2000}, with everything else "
            "unchanged (Section~\\ref{sec:res-protocol}, \\Sref{17}).", "methods multilevel")
# Status of the analyses: the empirical Bayes check is post hoc.
body = once(body, "(the detection threshold of Section~\\ref{sec:sens-method} is not one).",
            "(the detection threshold of Section~\\ref{sec:sens-method} is not one). An empirical Bayes "
            "estimate of $\\tau$ (Section~\\ref{sec:res-protocol}) was added post hoc, after a review of this "
            "manuscript, with its conditions committed before its code.", "status EB")

# Results 4.3: the prespecified sentence of the empirical Bayes check (conditions D5, filled in
# notes.md), followed by its relation to the smoothing effect.
body = once(body,
            "the remainder may reflect how the shared model is smoothed rather than the writer; the next two "
            "sections test this.",
            "the remainder may reflect how the shared model is smoothed rather than the writer; the next two "
            "sections test this.\n\n"
            "In a post hoc check, we replaced the choice of $\\tau$ on other writers by its empirical Bayes "
            "estimate: the value maximizing the variational lower bound on the marginal likelihood of the "
            "panel's training units, under the same Dirichlet prior centred on the shared model (a multilevel "
            "model with writer-level random effects on every row). In the 15-session panel at $k=5$ and 15, "
            "the estimated $\\tau$ was 18 and 56 for the \\hmmthree{} and the top of the grid ($10^7$) for "
            "every AR-HMM, and the bound selected the \\arthree{}. The per-person \\hmmthree{} still beat the "
            "shared \\hmmthree{} ($+0.186$ and $+0.165$), it still lost to the own chain for every writer, and "
            "the remainder against the shared \\arthree{} ($+7.0\\times10^{-4}$ and $+7.2\\times10^{-4}$) "
            "stayed below one thirtieth of the gain (ratios 267 and 229) (\\Sref{17}). This remainder is about "
            "the size of the smoothing effect (Section~\\ref{sec:res-smooth}), so at the estimated $\\tau$ it "
            "mostly reflects smoothing that uses none of the writer's data.",
            "results EB")

# Section 4.2: the sentence fixed by the step comparison moves to S15.
MOVED_42 = ("In unsmoothed symbols and in this comparison, with the step's components not separated, the median "
            "paired difference in the per-person gain over the shared HMM between the same number of symbols "
            "from a contiguous stretch at the 1-second step and the non-overlapping windows was small against "
            "the shrinkage (ratio $-$0.05 / $-$0.05), and the same number of symbols did not carry the same "
            "independent information (Section~\\ref{sec:res-step}).")
body = once(body, MOVED_42,
            "Section~\\ref{sec:res-step} asks whether this shrinkage reflects the step or the number of symbols.",
            "section 4.2 step sentence")

# Section 4.6: summary in the main text; the prespecified text moves to S15 (verdict item 4).
MOVED_46, body = cut(
    body,
    "with non-overlapping windows it shrank (\\Sref{13}).\n\n",
    "\n\n\\begin{figure}[t]\n\\centering\n\\begin{tikzpicture}\n\\begin{groupplot}[group style={group size=2 by 1, horizontal sep=1.6cm}",
    "section 4.6")
SUMMARY_46 = (
    "Because non-overlapping windows also give about one-thirtieth of the symbols, we asked, after both "
    "ends were known, whether the step or the number of symbols drives this shrinkage. In unsmoothed "
    "symbols of the 15-session panel, the same number of symbols was taken either at a coarser step (5 to "
    "30\\,s) or from a contiguous stretch at the 1-second step; if the step mattered, the stretch would keep "
    "the gain that the coarser step lost. It did not: at the 30-second step, the median paired difference "
    "between the stretch and the coarser step was $-$0.008 and $-$0.005, against a median shrinkage of the "
    "gain of 0.173 and 0.111 at $k=5$ and 15 (Figure~\\ref{fig:step}). The comparison does not separate the "
    "components of the step (window overlap, prediction horizon and time covered), the same number of "
    "symbols did not carry the same independent information, and at $k=15$ the reading changes when one "
    "writer is left out or the stretch is moved. In the same symbols, the per-person \\hmmthree{} beat the "
    "own chain in the median in both cells at grid steps of 15\\,s or longer, and not at shorter steps. The "
    "prespecified rules and sentences, committed before the code and the data, are in \\Sref{15}."
)
body = once(body, "with non-overlapping windows it shrank (\\Sref{13}).\n\n",
            "with non-overlapping windows it shrank (\\Sref{13}). " + SUMMARY_46, "section 4.6 summary")

# Section 4.7: summary in the main text; the prespecified text moves to S16 (verdict item 4).
MOVED_47, body = cut(
    body,
    "\\label{sec:res-source}\n",
    "\n\n% ---------------------------------------------------------------------------\n\\section{Discussion}",
    "section 4.7")
SUMMARY_47 = (
    "Two checks added after seeing results (post hoc) report what the same-structure gain responds to; they "
    "do not test the reading of Section~\\ref{sec:res-chain}. First, a shared \\hmmthree{} whose emissions "
    "were tilted, without refitting, toward the writer's symbol frequencies, a cheap per-person baseline, "
    "gained 0.050 and 0.104 nats per symbol over the shared \\hmmthree{} at $k=5$ and 15, 0.26 and 0.63 "
    "times the per-person gain. "
    "Second, synthetic writers from the generator of the second null were given planted differences of "
    "$3\\times10^{-2}$ nats per symbol that were stable for a writer, persisted over about ten sessions, or "
    "changed with every session (the control). The same-structure gain appeared only with differences that "
    "carry over from earlier sessions, and with stable differences it was still 36 and 61 times the "
    "remainder at $k=5$ and 15, so a large ratio of the gain to the remainder does not show that stable "
    "differences are absent. The generator smooths more strongly than the real "
    "panel and has no topics or devices, so synthetic sizes are read relative to the planted size, and the "
    "real ratio (about 340 and 400) is not compared with the synthetic ones. The prespecified sentences, "
    "reading words and their stability across seeds are in \\Sref{16}."
)
body = once(body, "\\label{sec:res-source}\n",
            "\\label{sec:res-source}\n" + SUMMARY_47, "section 4.7 summary")

# Discussion: scope, and the repetition of Section 4.6 moves to S15 (verdict items 1 and 4).
body = once(body, "In sequence models of keystroke behaviour, the per-person gain that a same-structure comparison shows",
            "On CoAuthor, for overlapping, smoothed rhythm symbols, the per-person gain that a same-structure "
            "comparison shows", "discussion scope")
MOVED_D = ("In unsmoothed symbols, at an equal number of symbols, the median paired difference in the "
           "same-structure gain between the 1-second step and non-overlapping windows was small against their "
           "shrinkage, with the step's components not separated and the same number of symbols not carrying "
           "the same independent information. We had guessed that the step, rather than the number of symbols, "
           "drives this shrinkage; in this comparison, the prediction that a gap remains at an equal number of "
           "symbols was not supported.")
body = once(body, MOVED_D,
            "When the strength of pooling was estimated by empirical Bayes instead of chosen, the per-person "
            "\\hmmthree{} still gained over its shared model and lost to the own chain, and the remainder stayed "
            "below one thirtieth of the gain (Section~\\ref{sec:res-protocol}).", "discussion step")
body = once(body,
            "where a personal model's advantage depends on the baseline \\citep{DeMasi2017,Aalbers2023,Leenaerts2024}.",
            "where a personal model's advantage depends on the baseline \\citep{DeMasi2017,Aalbers2023,Leenaerts2024}. "
            "Multilevel analyses estimate how much person-specific parameters vary "
            "\\citep{Bringmann2013,deHaanRietdijk2017}; here the question was whether they predict a person's "
            "later data better, and the answer depended on the comparison.", "relation lineage")

# Limitations: which multilevel model was and was not fitted, and the grid edge (decision 17).
body = once(body, "Multilevel HMMs and second-order chains were not fitted,",
            "Fully Bayesian multilevel HMMs with normal random effects on a logit scale and second-order "
            "chains were not fitted; the empirical Bayes "
            "check used Dirichlet random effects, and its estimate of $\\tau$ for every AR-HMM lay at the top of "
            "its grid ($10^7$), so the bound may still rise beyond it;", "limits multilevel")

# Conclusion: scope, the ratio, and the synthetic writers (D, E).
body = once(body, "For overlapping keystroke-rhythm symbols, a per-person sequence model's gain",
            "On CoAuthor, for overlapping, smoothed keystroke-rhythm symbols, a per-person sequence model's gain",
            "conclusion scope")
body = once(body,
            "the advantage at five and fifteen training sessions shrinks more than thirtyfold, to about "
            "$5\\times10^{-4}$, or to $3.4\\times10^{-3}$ and $5.2\\times10^{-3}$ when the smoothing is also "
            "chosen on other writers (post hoc). Neither remainder could be attributed to stable differences "
            "between writers, and a ratio of this size also arose in synthetic writers with stable differences.",
            "the advantage at five and fifteen training sessions is about $5\\times10^{-4}$, or "
            "$3.4\\times10^{-3}$ and $5.2\\times10^{-3}$ when the smoothing is also chosen on other writers "
            "(post hoc), in the median more than thirtyfold below the gain, a difference against another shared "
            "model; it is similar when the shrinkage is estimated by empirical Bayes (post hoc). Neither "
            "remainder could be attributed to stable differences between writers, and in synthetic writers with "
            "stable planted differences the gain also exceeded the remainder more than thirtyfold.",
            "conclusion ratio")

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
                 "The supplementary material contains sections S1--S17:", "supp info lead")
# The list of sections is in the supplement's table of contents (shortened for the page limit).
if not supp_info.rstrip().endswith("S16, two post hoc checks: a frequency tilt and synthetic writers."):
    sys.exit(f"{TAG} supp info: unexpected ending")
supp_info = ("The supplementary material contains sections S1--S17, listed in its table of contents: "
             "the literature searches, the panels and data sources, the models, fitting and candidate grids, "
             "the status of the analyses, all checks named in the text, and results by structure, panel and $k$.")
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

# Revision (verdict item 5, R1 7): the data and code statement is on the title page only;
# versions and hashes needed to reproduce are in S3.
statements = (
    "% ---------------------------------------------------------------------------\n"
    "\\section*{Supplementary material}\n" + supp_info + "\n\n"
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

# ---------------------------------------------------------------- supplement revision (decision 18)
# Prespecified main-text sentences moved here without change of words (their British spelling
# is kept: placeholders protect them from the spelling pass below).
FROZEN = {}


def frozen(tex: str) -> str:
    key = f"@@FROZEN{len(FROZEN)}@@"
    FROZEN[key] = for_supplement(tex.strip())
    return key


MOVED_S15 = (
    "\\paragraph{Main-text sentences moved here in the MBR version.} The following prespecified sentences "
    "stood in the main text of earlier versions; they are quoted without change of words, and the main text "
    "now summarizes them (a change of placement made after the result was read, recorded as a deviation; "
    "section numbers refer to the main text). The reservations that the records below place in Section~4.6 "
    "now appear here.\n"
    "In contribution (1) of Section~1:\n\\begin{quote}\\small " + frozen(MOVED_C1) + "\\end{quote}\n"
    "In Section~4.2:\n\\begin{quote}\\small " + frozen(MOVED_42) + "\\end{quote}\n"
    "In Section~4.6, after its first sentence:\n\\begin{quote}\\small "
    + frozen(MOVED_46).replace("\n\n", "\n\n\\noindent ") + "\\end{quote}\n"
    "In the first paragraph of Section~5:\n\\begin{quote}\\small " + frozen(MOVED_D) + "\\end{quote}\n\n"
)
sup = once(sup, "\\paragraph{Records.} One deviation after the result was read:",
           MOVED_S15 + "\\paragraph{Records.} One deviation after the result was read:", "S15 moved sentences")

MOVED_S16 = (
    "\n\n\\paragraph{Main-text sentences moved here in the MBR version.} Section~4.7 of earlier versions of the "
    "main text consisted of the following paragraphs, with the prespecified sentences of these checks; they "
    "are quoted without change of words, and the main text now summarizes them (a change of placement made "
    "after the results were read, recorded as a deviation; section numbers refer to the main text).\n"
    "\\begin{quote}\\small " + frozen(MOVED_47).replace("\n\n", "\n\n\\noindent ") + "\\end{quote}\n"
)
S17 = r"""
\Ssec{17}{Empirical Bayes estimate of the shrinkage (post hoc)}

\paragraph{Status and model.} This check was added after a review of the manuscript, that is, after seeing all other results; its conditions and reading rules were committed before its code and computation. The per-person prior of the main analysis, a Dirichlet distribution on every row with parameters equal to the base smoothing plus $\tau\bar{\mathbf{S}}$ (centred on the shared model without the target writer), is read as a multilevel model with writer-level Dirichlet random effects whose precision is $\tau$. Instead of choosing $\tau$ on other writers' held-out units, $\hat\tau_s=\arg\max_\tau\sum_v F_v(\tau)$ for each structure $s$ and $k$, where $F_v$ is the variational lower bound on the marginal likelihood of writer $v$'s $k$ training units \citep[variational Bayesian EM for HMMs;][chapter~3]{Beal2003}, summed over the 17 writers of the 15-session panel (training units only, the target writer included). For the \arone{} the bound equals the exact Dirichlet--multinomial marginal likelihood \citep{Minka2000}. Grid: $0$ and $10^{j/4}$ for $j=4,\dots,28$ ($10$ to $10^7$); ties go to the larger $\tau$; the grid is not extended when the estimate lies at an edge. Each variational fit starts from the shared model without $v$ and from $v$'s fit at $\tau=0$, keeping the larger bound. The structure $s^*$ is chosen by the bound at $\hat\tau_s$ among the \hmmthree{} and the \arone{} to \arthree{}. The per-person fit at $\hat\tau$ is the MAP-EM of the main analysis with only $\tau$ replaced; evaluation and summaries are unchanged.

\paragraph{Gates.} Before the real data: the bound of the one-state model matched the exact marginal likelihood (largest difference $4.5\times10^{-13}$); for a two-state HMM on short sequences the bound stayed below the exact marginal likelihood obtained by enumerating state paths; with 17 synthetic writers the estimate recovered a planted $\tau$ (1.0 to 1.05 times the planted value); four mutations of the code each turned their named check red. Refitting the main analysis reproduced all 15,365 stored summary values of the 15-session panel (largest difference $3.6\times10^{-15}$). No variational fit failed to converge or decreased its bound.

\paragraph{Results} (15-session panel, 17 writers; medians of per-writer differences, share of writers on the per-person side and, where given, the 95\% bootstrap interval of the median with the values fixed):
\begin{center}\small
\setlength{\tabcolsep}{4pt}
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{5.4cm}ll@{}}
\toprule
 & $k=5$ & $k=15$ \\
\midrule
Estimated $\tau$ (\hmmthree{} / \arone{} / \artwo{} / \arthree{}) & 17.8 / $10^7$ / $10^7$ / $10^7$ & 56.2 / $10^7$ / $10^7$ / $10^7$ \\
Structure selected by the bound & \arthree{} & \arthree{} \\
Per-person \hmmthree{} $-$ shared \hmmthree{} (gain) & +0.186 (0.94) [0.103, 0.320] & +0.165 (1.00) [0.110, 0.301] \\
Per-person \hmmthree{} $-$ own chain & $-$0.476 (0.00) & $-$0.520 (0.00) \\
Per-person \arthree{} $-$ shared \arthree{} (remainder) & \e{+7.0}{-4} (0.94) [\e{5.2}{-4}, \e{9.9}{-4}] & \e{+7.2}{-4} (0.94) [\e{5.3}{-4}, \e{1.0}{-3}] \\
Per-person \arthree{} $-$ own chain & +0.059 (1.00) & +0.020 (1.00) \\
Gain / remainder (ratio of medians) & 267 & 229 \\
Remainder with $\tau$ chosen on other writers & \e{+5.5}{-4} (1.00) & \e{+4.1}{-4} (0.94) \\
Estimated minus chosen $\tau$, remainder (paired) & \e{+2.2}{-4} (0.82) [\e{1.7}{-4}, \e{3.4}{-4}] & \e{+2.4}{-4} (0.65) [\e{-1.7}{-4}, \e{6.0}{-4}] \\
\bottomrule
\end{tabular}
\end{center}
Reading (rules fixed before computation): in both cells, the per-person \hmmthree{} at the estimated $\tau$ beats the shared \hmmthree{}, loses to the own chain for every writer, and leaves a remainder below one thirtieth of the gain. Secondary rows: predictions from the variational posterior mean instead of the MAP fit give a gain of 0.171 and 0.160 and a remainder of \e{6.2}{-4} and \e{6.5}{-4}; estimating $\tau$ without the target writer gives the same value as above for 15 and 16 of 17 writers for the \hmmthree{} and $10^7$ for every writer for the AR-HMMs. Neither changes the reading.

\paragraph{Interpretation.} The estimate for every AR-HMM lies at the top of the grid, so the bound may still increase beyond $10^7$. Within this family of models, the bound places the spread of the writers' transition tables around the shared model near zero; this is not an estimate of how much writers differ. At the estimated $\tau$ the remainder equals that of the reference fit at $\tau=10^7$ and is about the size of the smoothing effect (S6), so it mostly reflects smoothing that uses none of the writer's data. A fully Bayesian multilevel HMM with normal random effects on a logit scale was not fitted.
"""
sup = once(sup, "\\bibliographystyle{plainnat}", MOVED_S16.lstrip("\n") + S17 + "\n\\bibliographystyle{plainnat}",
           "S16 moved and S17")
sup = once(sup, "Readings were committed before computation also for these additions.",
           "Readings were committed before computation also for these additions. An empirical Bayes estimate of "
           "$\\tau$ (S17) was added after a review of the MBR manuscript, with its conditions and reading rules "
           "committed before its code; it is marked post hoc and is not counted among the fifteen later checks "
           "or the seven changes.", "S8 EB")

# ---------------------------------------------------------------- American spelling (decision 15)
# MBR version only; main.tex keeps British spelling. Quotations of prespecified sentences
# (FROZEN) are protected. references.bib is not touched, so cited titles keep their spelling.
SPELLING = [("behavioural", "behavioral"), ("behaviour", "behavior"), ("modelling", "modeling"),
            ("modelled", "modeled"), ("favouring", "favoring"), ("favoured", "favored"),
            ("favours", "favors"), ("favour", "favor"), ("analysed", "analyzed"), ("analyse", "analyze"),
            ("artefact", "artifact"), ("practised", "practiced"), ("centred", "centered"),
            ("towards", "toward")]


def american(text: str) -> str:
    for gb, us in SPELLING:
        text = re.sub(r"\b" + gb + r"\b", us, text)
        text = re.sub(r"\b" + gb.capitalize() + r"\b", us.capitalize(), text)
    return text


def check_american(name: str, text: str) -> None:
    for gb, _ in SPELLING:
        if re.search(r"\b" + gb + r"\b", text, re.I):
            sys.exit(f"{TAG} British spelling left in {name}: {gb}")


doc = american(doc)
FIGURES = american(FIGURES)
TITLEPAGE = american(TITLEPAGE)
sup = american(sup)
for name, text in (("mbr.tex", doc), ("mbr-figures.tex", FIGURES), ("mbr-titlepage.tex", TITLEPAGE),
                   ("mbr-supplement.tex", sup)):
    check_american(name, text)
for key, val in FROZEN.items():
    sup = once(sup, key, val, "restore " + key)
if "@@FROZEN" in sup:
    sys.exit(f"{TAG} placeholder left in the supplement")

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
