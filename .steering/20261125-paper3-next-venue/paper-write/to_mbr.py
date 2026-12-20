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
# Round 3 (decision 22, verdict item 2, R1 M-1): the gain is "not recovered", not "vanishes"
# (the stronger comparison also returned little of stable planted differences). The title page
# and the supplement take the title from here.
# Round 4 (decision 24, R1 3; researcher's choice of wording A): the loss to each person's own chain
# enters the title, before the gain that is not recovered (the order of contribution (1)).
# Round 5 (decision 26, verdict item 1; R1 M1, R2 1, R3 1, Codex 1; researcher's choice A): the model
# that loses is named (the chosen per-person AR-HMM beats the own chain), and "recovered" (in MBR, the
# recovery of planted effects) leaves the title.
# Submission (decision 28; researcher's choice): the portal limits the title to 20 words (the round-5
# title has 28), so the title is the one of the public repository and its archive (14 words).
title = once(title, "most of the gain over a shared model vanishes against stronger comparisons",
             "what remains of the gain against stronger comparisons", "title")

# ---------------------------------------------------------------- words
# Revision after attack-me revision-mbr round 1 (decision 18): the abstract restores the
# overlapping 30-second windows, the grids widened after seeing results, "not ruled out",
# and states that the ratio compares medians of differences against two shared models.
ABSTRACT = (
    # (control characters are checked after the abstract: a "\t" in a non-raw string once
    # turned "\times" into a tab)
    # Revision after round 2 (decision 20, verdict items 2 and 9): scope of the datasets and of
    # the symbols, when the own-chain check works, the ratio at equal smoothing (an order of
    # magnitude), the null of the detection limit, and the planted size of the synthetic ratio.
    # Revision after round 3 (decision 22, verdict items 1 and 2): the prespecified remainder
    # (about 5e-4) comes back and the symmetric values follow as post hoc; "remainder" is defined;
    # "base smoothing" (the term of the paper); the detection limit is tied to the fixed-smoothing
    # remainder and the symmetric one is said to be unchecked; the synthetic ratio is stated as
    # logic without numbers (the real and synthetic ratios are not compared).
    "Per-person models are often justified by beating a shared model; in two public keystroke "
    "datasets, this depended on the comparison. "
    "Typing was coded per second as 26 smoothed rhythm symbols over overlapping "
    "30-second windows. On later co-writing sessions, "
    "a per-writer three-state hidden Markov model beat a same-structure shared model by "
    "up to 0.19 nats per symbol, yet lost to every writer's own first-order chain. "
    # Round 4 (decision 24, verdict item 2; audit 2-6, 2-8): the two remainders are named, not
    # numbered; units; the ratio is one of medians; "not checked against synthetic writers";
    # "stayed large" goes (the smallest synthetic ratio with stable differences was 6.1, S16).
    "Against a stronger shared model chosen on others, "
    "what remained (the remainder) at five and fifteen sessions was about "
    "$5\\times10^{-4}$ nats per symbol at fixed smoothing, and $3.4\\times10^{-3}$ and "
    "$5.2\\times10^{-3}$ with smoothing also chosen on others (the symmetric remainder, post "
    # Round 5 (decision 26, verdict items 4 and 5; R3 3, audit B-1 (d), B-6): "could be attributed",
    # the ratio is named, and the closing sentence credits gains, not per-person modeling.
    "hoc), medians over an order of magnitude below the median gain. Neither could be attributed to "
    "stable writer differences: at fixed smoothing a synthetic null did not rule out differences up "
    "to $3\\times10^{-2}$; the symmetric one was not checked against synthetic writers. With stable "
    "differences planted, synthetic gain-to-remainder ratios still exceeded five, so ratios cannot show "
    "their absence. In programming data, the shared model itself was chosen. "
    "Analyses were exploratory, with grids widened post hoc. Before "
    "crediting per-person gains, studies should compare with the person's own "
    "first-order chain and a stronger shared model chosen on others."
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
    # Round 5 (decision 26; E5-1; researcher's choice): the question for MBR readers (Molenaar 2004)
    # now opens the introduction, so this paragraph starts with the pooling methods.
    "Methods that pool information across individuals are often "
    "compared by how well they recover planted subgroups in Monte Carlo simulations "
    "\\citep{ParkFisher2024,ParkChow2024}. We argue the decision instead from the prediction "
    "of each person's later data, as in comparisons of no, complete and partial pooling by "
    "cross-validated prediction (Section~\\ref{sec:related}), and show that its outcome "
    "depends on what the per-person model is compared with. We do not propose a new "
    # Revision after round 2 (decision 20, verdict item 1): not a mechanism shown, but a
    # possible account that the design does not separate; synthetic writers do more than state
    # the detection limit (Sections 4.5 and 4.7).
    "estimator. The contribution is to the evaluation: a case in which a large per-person gain "
    # Round 4 (decision 24, E m3, audit 2-2): two sentences; two possible sources, not shown ones.
    "over a same-structure shared model does not survive a stronger comparison, and a cheap "
    "check that flags it. A comparison within a structure that misses the dependence between "
    # Round 5 (decision 26, verdict items 3 and 13; R3 2, Codex 5, audit C-2): differences carried
    # over include stable ones, and the two descriptions overlap; "recover" leaves (verdict item 1).
    "consecutive symbols can show differences between persons that carry over from earlier units, "
    "stable or not, and differences in symbol frequencies as a large gain. A stronger comparison "
    "need not keep such a gain as a difference, and this design does not tell whether persisting "
    "differences show in symbol frequencies, in transitions or in both. The checks we report state what the "
    "remainder can and cannot be attributed to and what the protocol can detect. "
    "The same reasoning may apply, as a hypothesis not tested "
    "here, wherever consecutive observations are strongly dependent and per-person and shared "
    "models are compared within one structure.\n\n"
)
body = once(body, INTRO_ANCHOR, INTRO_ANCHOR + INTRO_ADD, "intro paragraph")

# ---------------------------------------------------------------- notation
# MBR: matrices in bold uppercase.
# Round 4 (decision 24, verdict item 16): the entries B_{z_t y_t} and A^{(z_t)}_{...} are scalars and
# stay non-bold (decision 22 recorded this wrongly for the main text); only the matrix is bold.
body = once(body, "transition matrix $\\Pi$, an HMM emits $y_t$ with probability $B_{z_t y_t}$ and an AR-HMM with probability $A^{(z_t)}_{y_{t-1} y_t}$",
            "transition matrix $\\boldsymbol{\\Pi}$, an HMM emits $y_t$ with probability $B_{z_t y_t}$ and an AR-HMM with probability $A^{(z_t)}_{y_{t-1} y_t}$",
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


def span(text: str, start: str, end: str, new: str, tag: str) -> str:
    """Replace text from start (included) to end (excluded); both anchors must occur once."""
    if text.count(start) != 1 or text.count(end) != 1:
        sys.exit(f"{TAG} {tag}: anchors not found once")
    i = text.find(start)
    j = text.find(end)
    if j <= i:
        sys.exit(f"{TAG} {tag}: anchors out of order")
    return text[:i] + new + text[j:]


# Contribution (1): scope as on CoAuthor and the symbols (round 1); after round 2 (decision 20,
# verdict items 2 and 5) only the finding and its scope remain, the ratio is an order of magnitude
# (also at equal smoothing), and the sentences on Sections 4.6 and 4.7 and the advice beyond the
# scope leave contribution (1). The prespecified step sentence is quoted in S15.
MOVED_C1 = ("In an added comparison in unsmoothed symbols, conditioned on the known ends and with the step's "
            "components not separated, the prediction that a difference in the same-structure gain between "
            "steps remains at an equal number of symbols was not supported; the same number of symbols did "
            "not carry the same independent information (Section~\\ref{sec:res-step}).")
if body.count(MOVED_C1) != 1:
    sys.exit(f"{TAG} contribution 1 step sentence not found once")
body = span(body, "(1) A finding: for sequence models of keystroke behaviour,", "\n(2) A cheap check:",
            # Round 3 (decision 22, verdict item 2, R1 M-1, Codex 1): the order of the evidence is the
            # loss to the own chain (a check of the HMM's competitiveness in prediction), then the
            # gain not recovered by the stronger comparison; the ratio is descriptive.
            "(1) A finding: on CoAuthor, for overlapping, smoothed rhythm symbols, a per-person \\hmmthree{} "
            "with a large gain over a same-structure shared model loses to the writer's own first-order "
            # Round 5 (decision 26, verdict items 1 and 4; R1 M1, E5-3, audit B-1 (c)): no "recover",
            # the conclusion in the words of take-home 1, and the definition of the ratio is in 3.4.
            "Markov chain for every writer, so the gain is not a reason to choose that model, and a stronger "
            "shared model chosen on other people leaves a median remainder more than an order of magnitude "
            "smaller, so the gain does not show an advantage beyond that model "
            "(Sections~\\ref{sec:res-hmm} to~\\ref{sec:res-smooth}; the candidate grids were widened after "
            # Round 4 (decision 24, verdict item 3; R1 1, R3 1, audit 2-7): the synthetic clause goes
            # (it generalized one generator, lost the control, and contradicted S16's status).
            "seeing results). The ratio is descriptive (Section~\\ref{sec:res-source} for what it does not show).",
            "contribution 1")
# Contribution (2): the own chain also needs the person's training data (R3 m3).
body = once(body, "Designers can fit it next to any per-person sequence model before deciding to collect per-person data;",
            "Designers can fit it from the same training data next to any per-person sequence model, before "
            "investing in per-person models;", "contribution 2")
# Round 3 (decision 22, E m2): the exceptions of contribution (2) go to Sections 4.2 and 4.6.
body = once(body, "as here, whereas with non-overlapping windows or, in unsmoothed symbols, steps of 15\\,s or longer "
                  "the per-person \\hmmthree{} beat the chain (\\Sref{13}, Section~\\ref{sec:res-step}).",
            "as here, but not with coarser steps (Sections~\\ref{sec:res-chain} and~\\ref{sec:res-step}).",
            "contribution 2 scope")
# Contribution (3) and the limitations: the detection limit is that of the second null (R1 9).
# Round 3 (decision 22, verdict item 7, audit 2-D): "neither remainder could be", not "they show
# that the remainder cannot be"; the detection limit is that of the fixed base smoothing.
# Round 4 (decision 24, verdict items 4 and 10; R2 m-1, R3 4): which check bears on which remainder,
# and the value 3e-2 stays in the abstract, Section 4.5 and the limitations.
body = once(body, "namely a split of the writers between choice and report, smoothing chosen on other writers, a swap "
                  "of the writer's data and synthetic writers with planted differences",
            # Round 5 (decision 26, verdict items 10 and 13; R1 m2, E5-6, Codex 2): the split checks the
            # optimism of the choice, not attribution; two sentences; the detection limit as observed.
            "namely synthetic writers with planted differences for the remainder at the fixed base smoothing and "
            "a swap of the writer's data for the \\emph{symmetric remainder}, with the smoothing chosen on other "
            "writers; a split of the writers between choice and report checks the optimism of the choice",
            "contribution 3 checks")
body = once(body, "Here they show that the remainder cannot be attributed to stable differences between writers and "
                  "that planted differences up to $3\\times10^{-2}$ were not reliably detected;",
            "Here neither remainder could be attributed to stable differences between writers. No planted level "
            "tested in the second null at the fixed base smoothing met the criterion for reliable detection "
            "(Section~\\ref{sec:res-sens});", "contribution 3 second null")
body = once(body, "even when, as here, it lies far above the remainder.",
            "even when, as here, it was not reached within the levels tested.", "contribution 3 limit reached")
body = once(body, "planted differences up to $3\\times10^{-2}$ were not reliably detected at the fixed base smoothing,",
            "planted differences up to $3\\times10^{-2}$ were not reliably detected in the second null at the "
            "fixed base smoothing,", "limits second null")
# Introduction, summary of results: the ratio is one of medians against two shared models (E).
body = once(body, "applied to both models (post hoc): more than thirtyfold below the gain.",
            # Round 3 (decision 22, E m1, E M4): two sentences; the caveat of the different shared
            # models stays in Sections 4.4 and 5; the same multiplier, not "equal smoothing".
            # Round 4 (decision 24, verdict item 1, audit 1-1): the ratio is descriptive (one phrase).
            # Round 5 (decision 26, verdict item 4; E5-3, R1 m3): "the same multiplier" stays in 4.4 and the
            # conclusion, and the definition of the ratio in 3.4; here one descriptive phrase.
            "applied to both models (post hoc). The median remainders are more than an order of magnitude "
            "below the median gain, a descriptive ratio (Section~\\ref{sec:eval}).",
            "intro ratio")
# Round 3 (decision 22, verdict items 2 and 7): "not recovered" as in the title; the weak comparison
# is a possibility, not a rule (audit 2-A). Round 4 (decision 24, verdict item 1, R1 3, audit 1-1):
# the paragraph opens with the loss to the own chain, in the order of contribution (1).
# Round 5 (decision 26, verdict item 1): as the title, the three-state HMM named and no "recovered".
body = once(body, "Most of the gain vanishes.",
            "A per-person three-state hidden Markov model (HMM) loses to each writer's own Markov chain, and a "
            "stronger shared model leaves a far smaller per-person advantage.", "intro vanishes")
# Round 5 (decision 26, verdict item 3; audit C-1): no third source (repair of a too-simple structure
# alone); the possible sources are differences between persons that the weak comparison shows as a gain.
body = once(body, "or because fitting to the person repairs a structure that is too simple for the data, and not "
                  "because people differ in a way the model captures.",
            "or because a structure too simple for the data shows differences between persons as larger than "
            "they are.", "intro repair")
# Round 5 (decision 26; E5-1; researcher's choice): the first paragraph opens with the question of MBR
# readers; adaptive systems become one application.
body = span(body, "Adaptive systems that read behaviour logs,", "\n\nA per-person model can look strong",
            "Whether to model each person separately is a recurring question for intensive longitudinal data, "
            "because structure found across people need not hold within a person \\citep{Molenaar2004}; it "
            "also arises in adaptive systems that read behaviour logs, such as writing assistants and "
            "personalized keyboards. It is often settled by how much a per-person model beats a model shared "
            "across people in predicting the person's later data. This paper asks what such a gain shows when "
            "the comparison is made stronger, for sequence models of keystroke behaviour, and gives a cheap "
            "check that tells a researcher when a gain over a same-structure shared model is not a reason to "
            "choose the per-person model.", "intro first paragraph")
body = once(body, "is weak whenever that structure misses the dependence between consecutive symbols.",
            "can be weak when that structure misses the dependence between consecutive symbols.",
            "intro weak")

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
            # Round 3 (decision 22, verdict items 4 and 5): tau is a pseudo-sample size spread over
            # the rows by their shares of S-bar (the rows of S-bar do not sum to 1), not "the
            # precision"; the empirical Bayes check is one sentence here and is reported in S17.
            "\\citep{Altman2007,AartsHaslbeck2025}. Here $\\tau$, a pseudo-sample size that the Dirichlet "
            "prior spreads over the rows in proportion to their shares of $\\bar{\\mathbf{S}}$ (\\Sref{17}), "
            # Round 4 (decision 24, verdict item 8; R2 m-6, E M1): the empirical Bayes check is stated
            # here only; the sentence of Section 4.3 and the long clause of the limitations go.
            # Round 5 (decision 26, verdict item 8; R2 4a): no result in the methods; the estimates (for
            # the HMM and the AR-HMMs) are in S17.
            "is chosen on other writers' predictions. A post hoc conditional empirical Bayes estimate of "
            "$\\tau$ from a variational bound is confounded with the base smoothing, which a larger $\\tau$ "
            "also removes; it is not an estimate of how much writers differ and is not used as support "
            "(\\Sref{17}).", "methods multilevel")
# Round 5 (decision 26, verdict item 13; Codex 4): the MAP objective is that of the chunked training
# sequences (S4).
body = once(body, "to a MAP estimate, which combines the counts in the data with prior counts",
            "to a MAP estimate for the training sequences cut into chunks (\\Sref{4}), which combines the "
            "counts in the data with prior counts", "methods chunked MAP")
# Status of the analyses (decision 20, verdict item 6): two or three sentences in the main text;
# the ledger, the counting rule and the reasons for not counting the comparison of steps and the
# redesign of the ranking check are in S8.
body = span(body, "The study consists of four analyses designed one after another and fifteen later checks",
            "\n\n\\subsection{Checks of the choice and of the fixed base smoothing}",
            "The study consists of four analyses designed one after another and later checks, listed in "
            "\\Sref{8}; the conditions of each (rows, grids, readings) were committed to a version-controlled "
            "repository before its code or, for reanalyses of stored values, before its computation. Of the "
            "changes made after seeing results, the extensions of the $\\tau$ grid and of the structure "
            "families bear on the main result (Section~\\ref{sec:limits}); analyses added after seeing "
            "results are marked \\emph{post hoc} where they are reported, values that the conditions did not "
            "ask for \\emph{not prespecified}, and the ledger of changes with its counting rule is in "
            "\\Sref{8}. All analyses are descriptive: apart from the permutation $p$-values of the exploratory "
            "ranking check (\\Sref{14}), we use no significance tests and no meaningful-difference threshold "
            "(the detection threshold of Section~\\ref{sec:sens-method} is not one).",
            "status paragraph")

# Results 4.3: the prespecified sentence of the empirical Bayes check (conditions D5, filled in
# notes.md), followed by its relation to the smoothing effect.
# (Round 4, decision 24, verdict item 8: the empirical Bayes sentence of Section 4.3 left; it is in
# Section 3.3 only.)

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
    "ends were known (post hoc), whether the step or the number of symbols drives this drop of the gain. In unsmoothed "
    "symbols of the 15-session panel, the same number of symbols was taken either at a coarser step (5 to "
    "30\\,s) or from a contiguous stretch at the 1-second step; if the step mattered, the stretch would keep "
    "the gain that the coarser step lost. In the median it did not: at the 30-second step, the median "
    "paired difference between the stretch and the coarser step was $-$0.008 and $-$0.005 (bootstrap "
    "intervals $[-0.052, 0.063]$ and $[-0.152, 0.189]$), against a median drop of the gain of 0.173 "
    "and 0.111 at $k=5$ and 15 (Figure~\\ref{fig:step}). The comparison does not separate the "
    "components of the step (window overlap, prediction horizon and time covered), the same number of "
    "symbols did not carry the same independent information, and at $k=15$ the interval is wider than the "
    "drop and the reading changes when one writer is left out or the stretch is moved. In the same "
    "symbols, the per-person \\hmmthree{} beat the own chain in the median in both cells at grid steps of "
    "15\\,s or longer, in one cell at 10\\,s, and in neither at shorter steps. The "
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
    "times the per-person gain (bootstrap intervals of this ratio include zero; 65\\% and 59\\% of writers "
    "favored the tilt), and a zero-order per-person model of symbol frequencies gained 0.217 and 0.223 over "
    "its shared counterpart, more than the per-person \\hmmthree{}. "
    "Second, synthetic writers from the generator of the second null were given planted differences of "
    "$3\\times10^{-2}$ nats per symbol that were stable for a writer, persisted over about ten sessions, or "
    "changed with every session (the control). The same-structure gain appeared only with differences that "
    # Round 3 (decision 22, verdict items 6 and 8; Codex 2, R2 m2): the 1% is a difference against
    # the control (S16, column ar3), not the remainder itself; the seed reservation belongs to the
    # reading word U, not to the ratio.
    # Round 4 (decision 24, verdict item 7; R1 5, R2 m-5, R3 7): the 1% holds at 3e-2 and the fixed
    # base smoothing of the fits; at 1e-2 the column gives 0.3 and 1.8% (S16, column ar3, stable).
    # Round 5 (decision 26, verdict item 6; R2 5, E5-4, R1 n3, audit B-3, Codex 3): three sentences,
    # no internal term, the 1% is a median over seeds, a comparison of sizes and not a decomposition,
    # and the generator's smoothing effect (not its smoothing) is larger than the real one.
    "carry over from earlier sessions (without planted differences it was about $6\\times10^{-5}$). "
    "A per-person \\arthree{}, the generator's structure, fitted at the fixed base smoothing, gained over "
    "the control only about 1\\% of a stable planted difference of $3\\times10^{-2}$ (median over seeds; "
    "0.3 and 1.8\\% of one of $10^{-2}$). With stable differences the gain was still 36 and 61 times the "
    "remainder at $k=5$ and 15 (6 and 17 times with differences of $10^{-2}$), so a large ratio of the gain "
    "to the remainder does not show that stable differences are absent; how the gain responded to stable "
    "differences was not stable across seeds at $k=5$ for $3\\times10^{-2}$ and at both $k$ for $10^{-2}$. "
    "These checks compare sizes; they do not decompose the per-person gain. Under the evaluation protocol "
    "the generator gave a smoothing effect about 2.4 times the real one and has no topics or devices, so "
    "synthetic sizes are read relative to the planted size, and the "
    "real ratio (about 340 and 400) is not compared with the synthetic ones. The prespecified sentences, "
    "readings and their stability across seeds are in \\Sref{16}."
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
# After round 2 (decision 20, verdict items 2, 3 and 7): the empirical Bayes check is not used as
# support, the ratio is an order of magnitude, "models" rather than "data", and the writer split
# covers the fixed base smoothing only.
body = once(body, " " + MOVED_D, "", "discussion step")
body = once(body, "more than thirtyfold less remains at five and fifteen training sessions (differences against two "
                  "different shared models;",
            "in the median more than an order of magnitude less remains at five and fifteen training sessions, "
            "also at equal smoothing (differences against two different shared models;", "discussion ratio")
body = once(body, "before investing in per-person data.", "before investing in per-person models.",
            "discussion models")
body = once(body, "the remainder is far below the gain at both smoothings and survives a split of the writers between "
                  "choice and report;",
            # Round 5 (decision 26, verdict item 9; R3 4): the same multiplier was refitted at k = 5 and 15 only.
            "the remainder is far below the gain at both smoothings (with the same multiplier, at five and "
            "fifteen training sessions) and, at the fixed base smoothing, survives a "
            "split of the writers between choice and report;", "discussion split")
body = once(body,
            "where a personal model's advantage depends on the baseline \\citep{DeMasi2017,Aalbers2023,Leenaerts2024}.",
            "where a personal model's advantage depends on the baseline \\citep{DeMasi2017,Aalbers2023,Leenaerts2024}. "
            "Multilevel analyses estimate how much person-specific parameters vary "
            "\\citep{Bringmann2013,deHaanRietdijk2017}; here the question was whether they predict a person's "
            "later data better, and the answer depended on the comparison.", "relation lineage")

# Limitations: which multilevel model was and was not fitted, and the grid edge (decision 17).
body = once(body, "Multilevel HMMs and second-order chains were not fitted,",
            # Round 4 (decision 24, verdict item 8): the limits of the empirical Bayes check (Dirichlet
            # random effects, fixed base smoothing only, grid edge, confounding) are stated in S17.
            # Round 5 (decision 26, verdict item 8; E5-3): the empirical Bayes check is named once here.
            "Fully Bayesian multilevel HMMs with normal random effects on a logit scale and second-order "
            "chains were not fitted;",
            "limits multilevel")
body = once(body, "and the checks of Section~\\ref{sec:res-source} came after seeing results.",
            "and the checks of Section~\\ref{sec:res-source} came after seeing results, as did the empirical "
            "Bayes check, whose limits are stated in \\Sref{17}, and the refit of the gain with the same "
            "smoothing multiplier (Sections~\\ref{sec:models} and~\\ref{sec:res-smooth}).", "limits post hoc")
# Round 4 (decision 24, verdict item 4; R2 m-1, R3 4): the symmetric refit was not split between writers.
body = once(body, "and the symmetric refit was checked neither against synthetic writers nor against closeness in time "
                  "or the amount of data.",
            "and the symmetric refit was checked neither against synthetic writers, nor with a split of the "
            "writers between choice and report, nor against closeness in time or the amount of data.",
            "limits symmetric split")
# Round 4 (decision 24, verdict item 4; audit 3-2): treating the symmetric refit as the comparison that
# bears on the decision was decided after seeing results, and its detection limit is unknown.
body = once(body, "The comparison that bears on the decision is the symmetric refit, because the smoothing, like "
                  "structure and shrinkage, is chosen on other writers and applied to both models.",
            "The comparison that bears on the decision is the symmetric refit, because the smoothing, like "
            "structure and shrinkage, is chosen on other writers and applied to both models; this role was "
            "assigned after seeing results (\\Sref{8}, change (c)), and what the symmetric refit can detect is "
            "not known (Section~\\ref{sec:limits}).", "discussion symmetric status")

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
            # Round 3 (decision 22, verdict items 1 and 9): no synthetic number and no "also"; the caveat
            # of the different shared models is in Sections 4.4 and 5.
            # Round 5 (decision 26, verdict item 4; R3 7): medians on both sides.
            "(post hoc). The median remainders are more than an order of magnitude below the median gain, "
            "also when the gain is refitted with the same smoothing multiplier. Whether either remainder "
            "reflects stable differences between writers stays open, and a large ratio does not show their "
            "absence.",
            "conclusion ratio")
# Round 5 (decision 26, verdict item 4; audit B-1 (a)): the conclusion in the words of take-home 1.
body = once(body, "On CoAuthor, for overlapping, smoothed keystroke-rhythm symbols, a per-person sequence model's gain "
                  "over a shared model of the same weak structure, up to 0.19 nats per symbol in CoAuthor, says little.",
            "On CoAuthor, for overlapping, smoothed keystroke-rhythm symbols, a per-person three-state HMM's gain "
            "over a shared model of the same structure, up to 0.19 nats per symbol, is not a reason to choose "
            "that model and does not show an advantage beyond a stronger shared model.",
            "conclusion CoAuthor twice")

# ---------------------------------------------------------------- revision (decision 20)
# attack-me revision-mbr round 2, verdict section 3, items 1-10 (the edits above that carry a
# decision 20 comment, and the ones below), and the gain at equal smoothing (decision 19 (2);
# experiments/20261217-paper3-ratio-same-smoothing, the sentence prespecified in its conditions D5
# with the numbers of notes.md).
body = once(body, "(other $k$ in \\Sref{9}).\n\n",
            "(other $k$ in \\Sref{9}).\n\n"
            "In a post hoc check, we refitted the per-person and shared \\hmmthree{} with the base smoothing "
            "chosen for the symmetric refit ($\\alpha=0.03$ on both sides, $\\tau$ chosen on other writers as in "
            "the main analysis). The gain was $+0.181$ and $+0.171$ at $k=5$ and 15, 53.7 and 33.0 "
            # Round 3 (decision 22, verdict item 3): the same multiplier, not the same smoothing (its
            # total weight differs between structures, and nine writers moved to tau = 100); the
            # intervals fix the choices and the reading of k = 15 follows a rule (S9).
            # Round 4 (decision 24, verdict item 6; R1 2, R2 n-2, R3 6, E m1; placement chosen by the
            # main agent): the intervals, the reading rule, the disclosure on alpha = 1 and the chosen tau
            # move to S9; the main text keeps the two ratios and "more than an order of magnitude".
            # Round 5 (decision 26, verdict items 4 and 9; E5-3, R3 4): the definition of the ratio is in
            # 3.4; the multiplier was chosen for the AR-HMM, not for the HMM, and alpha = 1 gives the same order.
            "times the symmetric remainder. With the same smoothing multiplier on both sides, the gain thus "
            "exceeded the remainder by more than an order of magnitude. The multiplier was chosen for the "
            "\\arthree{}, not for the \\hmmthree{}; the gain at the fixed base smoothing gives ratios of the "
            "same order to the symmetric remainder (55.6 and 31.9). The intervals of these ratios, how they were read, and the shrinkage chosen for "
            "the \\hmmthree{} at this multiplier are in \\Sref{9}.\n\n",
            "results same smoothing")
# Section 4.2: the shrinkage-only paragraph becomes a note of the main table (E-R2-12; page limit).
body = once(body, "In the shrinkage-only row of Table~\\ref{tab:main}, a chain shrunk toward the shared chain beats the "
                  "own chain by $+0.043$ at $k=5$ (17 of 17 writers) and $+0.007$ at $k=15$ (13 of 17; no synthetic "
                  "null was run for this row).\n\n", "", "section 4.2 shrinkage-only paragraph")
body = once(body, "Weight: the writer's overall share $N/(N+\\tau)$ at the median number of training symbols.}",
            "Weight: the writer's overall share $N/(N+\\tau)$ at the median number of training symbols. In the "
            "shrinkage-only rows (\\arone{} vs.\\ own chain), a chain shrunk toward the shared chain beats the own "
            "chain; no synthetic null was run for these rows.}", "main table caption shrinkage-only")
# Terms: the reading words of Section 4.6 left the main text in round 1 (E-R2-7).
body = once(body, "Word / type & Reading that prespecified rules give to the medians of a cell / to the words of "
                  "the two cells (Section~\\ref{sec:res-step}) \\\\\n", "", "terms word row")
# Figure 4 caption: the median (R3 4).
body = once(body, "the stretch at the 1-second step did not keep the gain that the coarser step lost;",
            "the stretch at the 1-second step did not keep, in the median, the gain that the coarser step lost;",
            "figure step caption")
# Discussion: the exploratory ranking check (with its permutation p-values) moves to S14 without
# change of words; one sentence stays (E-R2-3, E-R2-9; page limit). A change of placement after the
# result was read, recorded as a deviation (decision 20).
MOVED_RANK, body = cut(body, "not because of this ratio alone. ",
                       " Neither the ranking nor the predictive results are used to deny or support the other.",
                       "discussion ranking")
body = once(body, "not because of this ratio alone.  Neither the ranking nor the predictive results are used to deny "
                  "or support the other.",
            "not because of this ratio alone. An exploratory ranking check, which asks a different question (a "
            "ranking of writers, not a predictive gain), is reported in \\Sref{14} and is not used to deny or "
            "support the predictive results.", "discussion ranking pointer")
MOVED_RANK = MOVED_RANK + " Neither the ranking nor the predictive results are used to deny or support the other."
if not MOVED_RANK.startswith("An exploratory check, not used for confirmatory claims"):
    sys.exit(f"{TAG} discussion ranking: unexpected text")
if "mechanism" in body:
    sys.exit(f"{TAG} 'mechanism' left in the main text (verdict item 1)")
if re.search(r"thirtyfold (?:below|less|the median remainder|larger than the median)", body):
    sys.exit(f"{TAG} a thirtyfold claim on the real ratio is left (verdict item 2)")

# ---------------------------------------------------------------- revision (decision 22)
# attack-me revision-mbr round 3, verdict section 3, items 1-11, and the researcher's choices of
# verdict section 7 (the edits above that carry a decision 22 comment, and the ones below).
# Discussion, first paragraph (items 2 and 3, Codex 1, E n2): the own chain checks whether the
# HMM's structure competes in prediction; the stronger comparison does not recover the gain; the
# recommendation that repeated recommendation (1) is left to the recommendations.
body = span(body, "On CoAuthor, for overlapping, smoothed rhythm symbols, the per-person gain that a same-structure",
            "\n\n\\paragraph{What was established and what was not.}",
            # Round 4 (decision 24, verdict item 1; Codex 1): the own chain is itself a per-person
            # sequence model, so the claim is limited to this HMM and to an improvement beyond a stronger
            # shared model; the two comparisons check different things.
            "On CoAuthor, for overlapping, smoothed rhythm symbols, the per-person gain that a same-structure "
            "comparison shows is not a reason to choose this three-state HMM, and it does not show a per-person "
            "improvement beyond a stronger shared model chosen on other people. The writer's own first-order "
            "chain, itself a per-person sequence model, checks whether the HMM's structure competes in "
            "prediction, and the per-person \\hmmthree{} loses to it for every writer. The stronger shared "
            "structure, with structure and shrinkage chosen on other people, checks what the per-person fit "
            # Round 5 (decision 26, verdict items 1 and 4; R1 M1, E5-3): no "recover"; the definition of the
            # ratio is in 3.4 and "the same multiplier" in 4.4 and the conclusion.
            "adds beyond it, and it leaves a median remainder more than an order of magnitude below the median "
            "gain at five and fifteen training sessions (Sections~\\ref{sec:res-hmm} to~\\ref{sec:res-smooth}).",
            "discussion first paragraph")
# What was established (E M4 (d); audit 1-A, 1-B): the synthetic ratio without its numbers, and what
# the design does not separate.
body = once(body, "The ratio of the gain to the remainder does not settle it either: in synthetic writers with stable "
                  "planted differences the gain was still 36 and 61 times the remainder (Section~\\ref{sec:res-source}).",
            # Round 4 (decision 24, verdict items 10 and 11; audit 2-2, E M1): the two sources are
            # possible ones; "the ratio does not show absence" stays in the abstract, Section 4.7, the
            # limitations and the conclusion.
            # Round 5 (decision 26, verdict items 3 and 13; R3 2, Codex 5): the two descriptions overlap.
            "Nor does this design tell whether differences that carry over from earlier sessions, stable or "
            "not, show in symbol frequencies, in transitions or in both (Section~\\ref{sec:intro}).",
            "discussion synthetic ratio")
# Round 4 (decision 24, verdict item 1; audit 3-1; researcher's choice: reworded in the MBR version only,
# as in decision 22): a sentence fixed by the gain-source conditions in main.tex, recorded as a deviation.
body = once(body, "The gain is not read as evidence for per-person modelling of sequence structure mainly because the "
                  "per-person \\hmmthree{} loses to the own chain, not because of this ratio alone.",
            "The gain is not read as a reason to choose the per-person \\hmmthree{} because it loses to the own "
            # Round 5 (decision 26, verdict item 1): no "recover".
            "chain, and not as an improvement beyond the stronger shared model because far less remains against "
            "it; the ratio of the gain to the remainder describes this and is not a further reason.",
            "discussion frozen reason")
# Relation to earlier findings (E M5; researcher's choice): what the result may imply for multilevel
# models, as a hypothesis.
body = once(body, "and the answer depended on the comparison.",
            # Round 4 (decision 24, verdict item 5; R1 4, R2 m-2, R3 2, audit 2-1): the account follows
            # the two possible sources of the introduction and the synthetic result without planted
            # differences; the comparison is on each person's later data.
            # Round 5 (decision 26, verdict item 3; R1 m1, R2 3, R3 2, audit C-2): the comparison is with
            # the actual size of the differences, stable ones included (S16: stable differences gave a
            # same-structure gain of 2.5 to 4 times the planted size).
            "and the answer depended on the comparison. As a hypothesis not tested here, the same appearance "
            "may arise in multilevel HMMs: if the shared structure misses the dependence between consecutive "
            "observations, differences between persons, stable or not, may make person-specific parameters "
            "look more different than the differences are. In our synthetic writers the same-structure gain "
            "was almost zero without planted differences and, against the control, 2.5 and 4 times a stable "
            "planted difference of $3\\times10^{-2}$ (Section~\\ref{sec:res-source}, \\Sref{16}), so the appearance would need such differences, not the misfit "
            "alone; such models could also be compared with each person's first-order chain on the person's "
            "later data.",
            "relation multilevel")
# Recommendations (1) and (3) (R2 M3; item 6).
# Round 4 (decision 24, verdict item 7): the 1% stays in Section 4.7; recommendation (3) refers there.
body = once(body, "in one generator, a per-person fit of the generator's own structure recovered about 1\\% of a stable "
                  "planted difference, Section~\\ref{sec:res-source};",
            # Round 5 (decision 26, verdict item 11; R2 4b): the detection limit is in 4.5.
            "Sections~\\ref{sec:res-sens} and~\\ref{sec:res-source}, for one generator;",
            "recommendation 3 reference")
body = once(body, "(in unsmoothed symbols, which of the two wins depends on the step; Section~\\ref{sec:res-step});",
            "(in unsmoothed symbols, which of the two wins depends on the step; Section~\\ref{sec:res-step}); "
            "beating the own chain does not replace the comparison with a stronger shared model;",
            "recommendation 1 one-sided")
# Intervals (item 9, E M4 (f)): their status is stated once, in Section 3.4.
body = once(body, "95\\% bootstrap interval of the median in brackets, conditional on the fits and the choice).",
            "95\\% bootstrap interval of the median in brackets, Section~\\ref{sec:eval}).", "main table intervals")
body = once(body, "the 95\\% bootstrap interval of the median (\\Sref{9}); intervals are conditional on the fits and the "
                  "choice.}",
            "the 95\\% bootstrap interval of the median (\\Sref{9}; intervals as in Section~\\ref{sec:eval}).}",
            "smoothing table intervals")
# Terms (item 10, E M2): "drop of the gain" instead of "shrinkage of the gain" (tau is the shrinkage).
body = once(body, "Shrinkage of the gain & In the comparison of steps", "Drop of the gain & In the comparison of steps",
            "terms drop")
body = once(body, "Section~\\ref{sec:res-step} asks whether this shrinkage reflects the step or the number of symbols.",
            "Section~\\ref{sec:res-step} asks whether this drop of the gain reflects the step or the number of "
            "symbols.", "section 4.2 drop")
body = once(body, "\\legend{shrinkage of the gain from the 1-second step,", "\\legend{drop of the gain from the 1-second step,",
            "figure step legend")
body = once(body, "the paired shrinkage of the gain from the 1-second step", "the paired drop of the gain from the 1-second step",
            "figure step caption drop")
# Headings of Sections 4.5 and 4.6 (E m4): shorter, without the double negation.
body = once(body, "Synthetic writers without per-person differences leave a remainder of similar size relative to their "
                  "smoothing effect}",
            "Synthetic writers: what the protocol detects}", "heading 4.5")
body = once(body, "A comparison of steps did not support that the step, rather than the number of symbols, drives the "
                  "gain's shrinkage}",
            "Is the drop of the gain due to the step or to the number of symbols? (post hoc)}", "heading 4.6")
for old in ("equal smoothing", "Shrinkage of the gain", "shrinkage of the gain", "vanishes against",
            "recovered about 1\\%", "Here they show"):
    if old in body:
        sys.exit(f"{TAG} round 3 wording left in the main text: {old}")

# ---------------------------------------------------------------- revision (decision 24)
# attack-me revision-mbr round 4, verdict section 3, items 1-18, and the researcher's choices of
# verdict section 7 (the edits above that carry a decision 24 comment, and the ones below).
# The two remainders are named (verdict items 2 and 4).
# Round 5 (decision 26, verdict items 2 and 4; R1 n1, R2 2, E5-8, E5-3): a whole sentence; the table
# says that the symmetric refit fixes the structure; the ratio is defined here once.
body = once(body, "and we also call remainder the same difference in the symmetric refit (Section~\\ref{sec:checks-method}), "
                  "which keeps that structure and chooses only $\\tau$.",
            "and we call the same difference in the symmetric refit (Section~\\ref{sec:checks-method}), which keeps "
            "that structure and chooses only $\\tau$, the \\emph{symmetric remainder}. A ratio of the gain to a "
            "remainder is a ratio of their medians, that is, of medians of differences against two different "
            "shared models, and is descriptive.", "eval symmetric remainder")
body = once(body, "Remainder & Per-person minus same-structure shared model, structure and $\\tau$ chosen jointly on other "
                  "writers (also in the symmetric refit) \\\\",
            "Remainder & Per-person minus same-structure shared model, structure and $\\tau$ chosen jointly on other "
            "writers at the fixed base smoothing; in the symmetric refit (symmetric remainder), structure fixed at "
            "the \\arthree{} and $\\tau$ chosen as in the joint choice \\\\",
            "terms remainder")
# Section 3.3 (verdict item 13, Codex 2): why the median of differences from the own chain.
body = once(body, "per-person minus same-structure shared difference (\\Sref{4}, \\Sref{6}).",
            "per-person minus same-structure shared difference (\\Sref{4}, \\Sref{6}). The median of differences "
            "from each writer's own chain favors the candidate that improves most on a typical writer's own "
            "baseline; it is a rule for a decision for the panel, not the best rule for every deployment.",
            "choice median reason")
# Section 4.5 (verdict item 12, Codex 4): 0.03 is the smoothing of the generator's fit.
body = once(body, "The second null (post hoc), with the base smoothing multiplied by 0.03,",
            "The second null (post hoc), whose generating model was fitted with the base smoothing multiplied "
            "by 0.03 (the protocol's fits keep the fixed base smoothing),", "4.5 generator smoothing")
# Figure 3 and Table 3 captions (verdict item 9; R3 3, E m4, audit 2-3): the ratio at k = 1 is about
# 25 (figdata/fig2_p15.csv), and the two differences are against different shared models.
body = once(body, "and against the stronger \\arthree{} the margin over the shared model shrinks by over two orders of "
                  "magnitude at the fixed base smoothing.",
            # Round 5 (decision 26, verdict item 7; R2 7, R3 5): the orders of magnitude are for the AR3 line.
            "and the stronger \\arthree{} gains far less over its own shared model, by more than one order of "
            "magnitude at $k=1$ and more than two at larger $k$ for the \\arthree{} line (differences against "
            "different shared models).",
            "figure k caption")
body = once(body, "Against a stronger structure with shrinkage chosen on other writers, per-person minus the "
                  "same-structure shared model falls from a gain of about $0.2$ to a remainder far below it",
            "Per-person minus the same-structure shared model is a gain of about $0.2$ with the \\hmmthree{} and, "
            "with a stronger structure and shrinkage chosen on other writers, a remainder far below it "
            "(differences against different shared models)", "main table caption")
# Heading of Section 4.7 (E n1).
body = once(body, "Two post hoc checks: a large ratio of the gain to the remainder also arose with stable differences "
                  "between synthetic writers}",
            "What the same-structure gain responds to (post hoc)}", "heading 4.7")
if "for the first," in ABSTRACT or "the second" in ABSTRACT:
    sys.exit(f"{TAG} numbered remainders left in the abstract")
for old in ("the second was unchecked", "returned little", "as sources of the gain",
            "stayed large", "not because of this ratio alone", "by a rule fixed before computation",
            "\\mathbf{B}_{z_t", "\\mathbf{A}^{(z_t)}", "over two orders of magnitude at the fixed",
            "falls from a gain"):
    if old in body or old in ABSTRACT:
        sys.exit(f"{TAG} round 4 wording left in the main text: {old}")
if body.count("empirical Bayes") > 3:
    sys.exit(f"{TAG} empirical Bayes named more than in Section 3.3 and the limitations")

# ---------------------------------------------------------------- revision (decision 26)
# attack-me revision-mbr round 5, verdict section 3, items 1-13, and the researcher's choices of
# verdict section 7 (the edits above that carry a decision 26 comment, and the ones below).
# Terms (E5-9): what the step is.
body = once(body, "minus the gain at step $s$ (not $\\tau$)",
            "minus the gain at step $s$ (a step in seconds, not the shrinkage $\\tau$)", "terms drop step")
for old in ("the per-person model loses", "is not recovered", "does not recover", "Neither was attributable",
            "crediting per-person modeling", "crediting per-person modelling", "says little", "reading word",
            "smooths more strongly", "symmetric remainder};", "lay above the planted sizes",
            "look more different than stable", "repairs a structure", "In the median these remainders"):
    if old in body or old in ABSTRACT:
        sys.exit(f"{TAG} round 5 wording left in the main text: {old}")
if body.count("differences against two different shared models") > 1:
    sys.exit(f"{TAG} the ratio is defined more than once (Section 3.4)")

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
             "the status of the analyses, all checks named in the text, and results by structure, panel and $k$. "
             # Round 2 (decision 20, verdict item 10, E-R2-11): where the code is, keeping the review blind.
             "Both datasets are public; the analysis code, with the commands that reproduce every table and "
             "figure, is in a public repository linked on the title page, and an anonymized copy of it is "
             "supplied for review.")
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
# Submission prep (decision 27): the title page cites the archived release that holds the code of
# all later checks (version 1.2.0); main.tex keeps the earlier archive.
code_title = once(code, "zenodo.24817852}.", "zenodo.25333608}.", "title page archive DOI")
ai = once(ai, "the author checked every cited statement against its source and every reported "
              "value against the analysis records,",
          "every cited statement was checked against its source and every reported value "
          "against the analysis records,", "blind ai")
# Submission (decision 28): the Taylor & Francis AI policy asks for the full name and version of each
# tool, how it was used and why (model names as recorded in the commits and the review scripts).
ai = once(ai, "the editing of the text; every cited statement",
          "the editing of the text. The tools were Claude Opus 5.5 (Anthropic), used through Claude Code, "
          "and, for independent review of code changes, GPT-6-astra (OpenAI), used through Codex CLI; they "
          "were used to make the searches, the coding and the editing faster. Every cited statement",
          "ai tools named")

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
% Double spacing as the editorial office asked (2026-12-19): the man mode of apa7 sets
% \linespread{1.655} (28 lines a page), which reads as less than double; use 2.0.
\makeatletter\def\@@spacing{2}\makeatother
\linespread{2}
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
    "\\makeatletter\\def\\@@spacing{2}\\makeatother\n\\linespread{2}\n"
    "\\title{" + title + "}\n\\shorttitle{Per-person sequence models}\n"
    "\\authorsnames{Mikoto Miura}\n\\authorsaffiliations{Independent Researcher, Hiroshima, Japan}\n"
    "\\authornote{Correspondence concerning this article should be addressed to Mikoto Miura, "
    "Email: \\texttt{mmiura.network@gmail.com}.\n\n"
    "\\textbf{Funding details.} No funding was received for the work reported in this article.\n\n"
    "\\textbf{Disclosure statement.} The author reports there are no competing interests to declare.\n\n"
    "\\textbf{Data availability statement.} " + data + " " + code_title + "}\n"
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
# (Round 3, decision 22, item 11 G: the entry B_{j y_t} is a scalar and stays non-bold.)
sup = once(sup, "every entry of $\\pi$ and $\\Pi$ and 0.5 for every entry of $B$, $H$ and $A^{(j)}$",
           "every entry of $\\pi$ and $\\boldsymbol{\\Pi}$ and 0.5 for every entry of $\\mathbf{B}$, $\\mathbf{H}$ and $\\mathbf{A}^{(j)}$",
           "supp bold S4 c")
# Round 3 (decision 22, item 11 G): the other matrices and vectors of S4, S6, S9 and S14.
sup = once(sup, "the entries of $\\pi$ and $\\Pi$ together sum to 1", "the entries of $\\pi$ and $\\boldsymbol{\\Pi}$ together sum to 1",
           "supp bold S4 d")
sup = once(sup, "$\\pi B$ (HMM) or $\\pi H$ (AR-HMM)", "$\\pi\\mathbf{B}$ (HMM) or $\\pi\\mathbf{H}$ (AR-HMM)", "supp bold S4 e")
sup = once(sup, "$c_r=\\text{base}_r+\\tau\\bar S_r$, where $\\bar S$ is", "$c_r=\\text{base}_r+\\tau\\bar S_r$, where $\\bar{\\mathbf{S}}$ is",
           "supp bold S4 bar S")
if sup.count("$\\bar S$") != 3:
    sys.exit(f"{TAG} expected 3 more occurrences of $\\bar S$ in the supplement")
sup = sup.replace("$\\bar S$", "$\\bar{\\mathbf{S}}$")
_c0 = "\\paragraph{Tables and closeness.}"
_c1 = "\\paragraph{"
_ci = sup.find(_c0)
if _ci < 0 or sup.count(_c0) != 1:
    sys.exit(f"{TAG} S14 tables paragraph not found once")
_cj = sup.find(_c1, _ci + len(_c0))
_close = sup[_ci:_cj]
for _old, _new in (("tables $N^A_v$ and $N^B_v$", "tables $\\mathbf{N}^A_v$ and $\\mathbf{N}^B_v$"),
                   ("The shared table $S$ is", "The shared table $\\mathbf{S}$ is"),
                   ("$p^A_w=(N^A_w+26S)/(\\text{row sum}+26)$", "$\\mathbf{P}^A_w=(\\mathbf{N}^A_w+26\\mathbf{S})/(\\text{row sum}+26)$"),
                   ("the mean of $\\log p^A_w$ over", "the mean of the logarithms of the entries of $\\mathbf{P}^A_w$ over")):
    _close = once(_close, _old, _new, "S14 bold " + _old[:20])
if re.search(r"p\^A_|N\^[AB]_[vw](?!\})", _close.replace("\\mathbf{N}^", "").replace("\\mathbf{P}^", "")):
    sys.exit(f"{TAG} S14: non-bold table left")
sup = sup[:_ci] + _close + sup[_cj:]
sup = sup.replace("Online Resource~1, S", "S")

# ---------------------------------------------------------------- supplement revision (decision 20)
# Table numbers of the MBR main text (Codex 8): data, terms, main results, smoothing.
sup = once(sup, "Table~2 of the paper and of the symmetric refit in Table~3 equal",
           "Table~3 of the paper and of the symmetric refit in Table~4 equal", "supp table numbers S7 text")
sup = once(sup, "for the cells of Table~2 of the paper", "for the cells of Table~3 of the paper",
           "supp table numbers S7 caption")
sup = once(sup, "(Table~3 of the paper)", "(Table~4 of the paper)", "supp table numbers S9")
# Bold matrices in S16 (J).
_t0 = "\\paragraph{Frequency tilt: construction.}"
_t1 = "\\paragraph{Frequency tilt: checks and results.}"
_tilt = between(sup, _t0, _t1, "S16 tilt paragraph")
# Round 3 (decision 22, item 11 G): matrices and vectors bold, entries B_k(s) and v(s) non-bold.
_new = _tilt
# Round 4 (decision 24, verdict item 16 F): the transitions are Pi (as in S4) and the state index is j
# (k is the number of training units).
# Round 5 (decision 26, verdict item 12; R2 6): the entries of B are written B_{js}, as in S4.
for _old, _rep in (("transitions $A$ and emissions $B_k$", "transitions $\\boldsymbol{\\Pi}$ and emissions $\\mathbf{B}$ "
                                                            "(entry $B_{js}$ for state $j$ and symbol $s$)"),
                   ("with $q=", "with $\\mathbf{q}="), ("\\pi A^t", "\\pi\\boldsymbol{\\Pi}^t"),
                   ("keeps $\\pi$ and $A$ and", "keeps $\\pi$ and $\\boldsymbol{\\Pi}$ and"),
                   ("\\bar m(s)=\\sum_k q_k B_k(s)", "\\bar m(s)=\\sum_j q_j B_{js}"),
                   ("B'_k(s)\\propto B_k(s)v(s)", "B'_{js}\\propto B_{js}v(s)"),
                   ("with one weight $v$ per symbol", "with one weight $v(s)$ per symbol")):
    _new = once(_new, _old, _rep, "S16 bold " + _old[:20])
sup = once(sup, _t0 + _tilt + _t1, _t0 + _new + _t1, "S16 bold matrices")
# S15: one heading for the records (R2 8), and the reading rules with the type table (Codex 4),
# translated from the committed conditions (experiments/20261127-window-overlap-dose, D5).
sup = once(sup, "so that it refers to the boundary step). \\paragraph{Records.} Two deviations before",
           "so that it refers to the boundary step). Two deviations before", "S15 records heading")
S15_RULES = (
    "\\paragraph{Reading rules and type table} (translated from the committed conditions). In each cell, "
    "with $m$ writers having all values, the first matching word is taken: (1) $m<12$: fewer than 12 writers "
    "with all values; (2) $\\mathrm{shrink}_G(30)\\le0$: no shrinkage between the 1-second and 30-second "
    "steps; (3) $\\varphi(30)>1.5$: the ratio exceeded 1.5; (4) $\\varphi(30)\\ge\\tfrac12$ and "
    "$\\mathrm{stay}_G(s)>0$ at three or more of the four steps: the gap stayed at an equal number of "
    "symbols; (5) $|\\varphi(30)|<\\tfrac14$: the gap shrank about as much at an equal number of symbols; "
    "(6) $\\varphi(30)\\le-\\tfrac14$: the gap shrank more at an equal number of symbols; (7) otherwise: no "
    "pattern by the prespecified cut points. The word of the two cells is their common word; if either "
    "cell has fewer than 12 writers it is that word, and otherwise the two cells disagreed. The type follows "
    "from the construction check and the word of the two cells:\n"
    "\\begin{center}\\small\n\\begin{tabular}{@{}lll@{}}\n\\toprule\n"
    "Construction check & Word of the two cells & Type \\\\\n\\midrule\n"
    "passed & the gap stayed at an equal number of symbols & 1 \\\\\n"
    "passed & the gap shrank about as much at an equal number of symbols & 2 \\\\\n"
    "passed & the gap shrank more at an equal number of symbols & 3 \\\\\n"
    "passed & any other word & none \\\\\n"
    "failed & any word & none (check failed) \\\\\n"
    "\\bottomrule\n\\end{tabular}\n\\end{center}\n"
    "Types 2 and 3 do not support the prediction that a gap remains at an equal number of symbols; type 1 "
    "has that form. In the leave-one-writer-out check, a word counts as stable when it recurs in at least "
    "$\\lceil 12m/17\\rceil$ of the $m$ medians (12 of 17).\n\n"
)
sup = once(sup, "\\paragraph{Construction quantities} (medians; $k$ does not enter):",
           S15_RULES + "\\paragraph{Construction quantities} (medians; $k$ does not enter):", "S15 rules")
# S8: the ledger with the empirical Bayes check and the gain at equal smoothing, and the counting
# rule (R3 5, E-R2-6). The main text now refers here instead of counting.
sup = once(sup, "The fifteen later checks, counted as listed:", "The seventeen later checks, counted as listed:",
           "S8 later checks")
sup = once(sup, "two checks counted as one later check (S16).\n\\end{enumerate}",
           # Round 4 (decision 24, verdict item 14 G): the list is one sentence.
           "two checks counted as one later check (S16);\n"
           "\\item the empirical Bayes estimate of $\\tau$ (S17);\n"
           "\\item the gain at the same smoothing multiplier, with intervals of its ratio to the remainder (S9).\n"
           "\\end{enumerate}", "S8 items 16 17")
sup = once(sup, "Seven changes were made after seeing results:", "Nine changes were made after seeing results:",
           "S8 nine changes")
sup = once(sup, "(g) The checks of S16 were added after a review of the revised manuscript. Changes (c) to (g) are "
                "marked post hoc in the paper;",
           # Round 3 (decision 22, R1 n-3): neutral words instead of "after a review of ...".
           "(g) The checks of S16 were added after all other results had been seen; (h) the empirical Bayes "
           "estimate of $\\tau$ (S17) and (i) the gain at the same smoothing multiplier (S9) were added after "
           "that, each with its conditions committed before its code. Changes (c) to "
           "(i) are marked post hoc in the paper;", "S8 changes h i")
# Round 3 (decision 22, Codex 5, item 11 H): the opening covers what was committed beforehand; decisions
# made after seeing results are listed where they occurred; the list is punctuated as one sentence.
sup = once(sup, "For every analysis and check, the conditions (rows, grids, readings, and how each outcome would change "
                "the text) were committed to a version-controlled repository before its code or, for reanalyses of "
                "stored values, before its computation.",
           "For every analysis and check, the conditions (rows, grids and readings) were committed to a "
           "version-controlled repository before its code or, for reanalyses of stored values, before its "
           "computation. Decisions made after seeing results (the changes below, the application of the "
           "predictions in S16, and the changes of placement in S14 to S16) are listed where they occurred.",
           "S8 opening")
sup = once(sup, "its reading committed before the data were read; S14).\n",
           "its reading committed before the data were read; S14);\n", "S8 item 13")
sup = once(sup, "after the ends were known; S15).\n", "after the ends were known; S15);\n", "S8 item 14")
sup = once(sup, "\\item Sizes of the same-structure gain:", "\\item sizes of the same-structure gain:", "S8 item 15")
# S9: the gain at equal smoothing (decision 19 (2); notes.md of the experiment).
S9_SAME = (
    # Round 3 (decision 22, verdict item 3, R3 5, Codex 4, R1 n-3): the same multiplier; neutral words;
    # the lower ends are read by the rule only; the point ratios at alpha = 1 were knowable beforehand.
    "\\paragraph{Gain at the same smoothing multiplier} (post hoc; added after all other results had been "
    "seen, with its conditions, including the reading rule, committed before its code). The per-person and "
    "shared \\hmmthree{} were refitted with $\\alpha=0.03$ on both sides, the multiplier chosen for the "
    "symmetric refit, with $\\tau$ chosen on other writers by the fixed-structure objective as in the main "
    "analysis (15-session panel, 17 writers). Gates: refitting at $\\alpha=1$ reproduced the stored gains, "
    "own-chain differences and chosen $\\tau$ (22 quantities, largest difference 0.0), and refitting the "
    "\\arthree{} at $\\alpha=0.03$ reproduced the symmetric refit (34 quantities, largest difference 0.0). "
    "Ratios are ratios of medians of per-writer differences against two different shared models; intervals "
    "resample writers jointly 2,000 times with the fits and choices fixed, so they omit the uncertainty of "
    "the choices (no resample gave a non-positive denominator).\n"
    "\\begin{center}\\small\n\\setlength{\\tabcolsep}{4pt}\n"
    "\\begin{tabular}{@{}>{\\raggedright\\arraybackslash}p{6.4cm}ll@{}}\n\\toprule\n"
    " & $k=5$ & $k=15$ \\\\\n\\midrule\n"
    "Gain at $\\alpha=0.03$ (share) & +0.181 (0.82) & +0.171 (0.94) \\\\\n"
    "Per-person \\hmmthree{} at $\\alpha=0.03$ $-$ own chain & $-$0.531 (0.00) & $-$0.519 (0.00) \\\\\n"
    "Chosen $\\tau$ for the \\hmmthree{} (writers) & 100: 9, 0: 8 & 100: 9, 0: 8 \\\\\n"
    "Gain at $\\alpha=0.03$ / symmetric remainder & 53.7 [30.9, 74.0] & 33.0 [12.2, 50.0] \\\\\n"
    "Same, remainder with $\\tau$ by the fixed-structure objective & 53.7 [30.0, 74.0] & 23.9 [14.7, 40.5] \\\\\n"
    "Gain at $\\alpha=1$ / symmetric remainder & 55.6 [29.8, 70.6] & 31.9 [12.1, 57.1] \\\\\n"
    "\\bottomrule\n\\end{tabular}\n\\end{center}\n"
    "Reading (rule fixed before computation): at $k=5$ the lower end of the interval exceeds 30; at $k=15$ "
    "it exceeds 10 but not 30, so the main text says ``more than an order of magnitude''. The lower ends are "
    "read by this rule only: the intervals fix the fits and choices and give no inferential guarantee. The "
    "point ratios at $\\alpha=1$ (55.6 and 31.9) follow from stored values and could have been known before "
    "the rule was fixed; only the gain at $\\alpha=0.03$ was computed afterwards. At $\\alpha=1$ the "
    "chosen $\\tau$ for the \\hmmthree{} was 0 for every writer; at $\\alpha=0.03$, 9 of 17 writers were "
    "given $\\tau=100$, as if the smaller pseudo-counts were made up by shrinkage toward the shared model. "
    "The two remainders of the denominator differ only at $k=15$ (\\e{5.17}{-3} and \\e{7.14}{-3}).\n\n"
)
sup = once(sup, "\\paragraph{Controls of the symmetric refit}",
           S9_SAME + "\\paragraph{Controls of the symmetric refit}", "S9 equal smoothing")
# Round 3 (decision 22, R1 n-3): neutral words in S16.
sup = once(sup, "Both checks were added after a review of the revised manuscript, that is, after seeing all other results",
           "Both checks were added after all other results had been seen", "S16 status neutral")
# Round 3 (decision 22, Codex 6): the calibration medians (40 calibration writers, all within 10%;
# experiments/20261110-per-person-sensitivity/results/calibration.json) and the medians realized
# among the panels' synthetic writers are different quantities.
sup = once(sup, "is within 10\\% of the level $g$ ($\\lambda=0.022$, 0.043, 0.090 and 0.191 for $10^{-3}$, "
                "$3\\times10^{-3}$, $10^{-2}$, $3\\times10^{-2}$; realized medians",
           "is within 10\\% of the level $g$ ($\\lambda=0.022$, 0.043, 0.090 and 0.191 for $10^{-3}$, "
           "$3\\times10^{-3}$, $10^{-2}$, $3\\times10^{-2}$; calibration medians \\e{1.00}{-3}, \\e{3.03}{-3}, "
           "\\e{9.97}{-3}, \\e{3.00}{-2}; medians realized among the panels' synthetic writers, which are drawn "
           "separately and have shorter records,", "S10 calibration and realization")
# Round 4 (decision 24, verdict items 16 and 17; Codex 3): the tables of the first null are matrices
# (bold); how the common tables are built (experiments/20261110-per-person-sensitivity/conditions.md);
# lambda and the calibration of the second null (experiments/20261113-null-from-shared/results/
# calibration.json); the medians realized among its panels' synthetic writers were not computed.
sup = once(sup, "A writer's symbol-to-symbol tables are $C_w=(1-\\lambda)C_0+\\lambda D_w$ with $D_w\\sim\\text{Dirichlet}(2C_0)$;",
           "The common symbol-to-symbol tables $\\mathbf{C}_0$ give each row, for state $j$ and previous symbol "
           "$s$, the weight $\\rho_j$ (0.6, 0.8 and 0.9 for the three states) on repeating $s$ and spread the rest "
           "by a draw from a flat Dirichlet distribution. A writer's tables are "
           "$\\mathbf{C}_w=(1-\\lambda)\\mathbf{C}_0+\\lambda\\mathbf{D}_w$, with each row of $\\mathbf{D}_w$ "
           "drawn from a Dirichlet distribution with parameters twice the row of $\\mathbf{C}_0$;",
           "S10 first null tables")
sup = once(sup, "with $\\lambda$ recalibrated for this generator.",
           "with $\\lambda$ recalibrated for this generator on 40 calibration writers ($\\lambda=0.086$, 0.179, "
           "0.387 and 0.795 for $10^{-3}$, $3\\times10^{-3}$, $10^{-2}$, $3\\times10^{-2}$; calibration medians "
           "\\e{9.85}{-4}, \\e{3.06}{-3}, \\e{1.00}{-2}, \\e{3.00}{-2}); the medians realized among the panels' "
           "synthetic writers were not computed for this generator.", "S10 second null calibration")
# Round 5 (decision 26, verdict item 13; Codex 4): the objective of the chunked fit, as implemented
# (experiments/20261104-timeseries-tau-extend/scripts/hmm2.py: make_rows and the E step).
sup = once(sup, "Sequences are cut into chunks of 900 symbols for fitting (the state distribution restarts from $\\pi$ at a "
                "cut; the AR-HMM keeps the true previous symbol); scoring is not chunked.",
           "Sequences are cut into chunks of 900 symbols for fitting (the state distribution restarts from $\\pi$ at a "
           "cut; the AR-HMM keeps the true previous symbol); scoring is not chunked. The MAP objective is therefore "
           "that of the chunks: the expected counts of $\\pi$ include the first symbol of every chunk, a chunk that "
           "does not start a sequence is scored by the AR-HMM's transition table of its true previous symbol, and "
           "$\\mathbf{H}$ is estimated from true sequence starts only.", "S4 chunked objective")
# Round 5 (decision 26, verdict item 12; R3 6, R2 6, R3 8): the difference D is a set of matrices
# (bold, as D_w in S10); entries of B are B_{js} as in S4; the status sentence of S16.
if sup.count("$D$") != 4:
    sys.exit(f"{TAG} expected 4 occurrences of $D$ in S16")
sup = sup.replace("$D$", "$\\mathbf{D}$")
sup = once(sup, "they are neither evidence for nor against contribution (1).",
           "they limit how contribution (1) is read but are neither evidence for nor against it.", "S16 status")
# Round 4 (decision 24, verdict item 18; Codex 5): the raw-data check did not read the writers set
# aside (.steering/20261111-gse-paper3-round3-computations/decisions.md, open item 5).
sup = once(sup, "A check on the raw data (CoAuthor: 1,157 sessions,",
           "A check on the raw data, which like the analysis did not read the writers set aside (S2) "
           "(CoAuthor: 1,157 sessions,", "S3 set-aside writers")
# Round 4 (decision 24, verdict item 15; R1 6): no words that read as a history of earlier versions or
# reviews.
sup = once(sup, "Rescaling (decided after review, not prespecified):",
           "Rescaling (decided after all other results had been seen, not prespecified):", "S16 rescaling words")
# Round 4 (decision 24, verdict item 7): the spread over seeds of the ar3 column is not in the stored
# summary (only its median over seeds); no new computation.
sup = once(sup, "The ar3 column is the same paired difference for per-person minus shared \\arthree{} (the generator's structure);",
           "The ar3 column is the same paired difference for per-person minus shared \\arthree{} (the generator's "
           "structure, fitted at the fixed base smoothing); its spread over seeds is not shown, because only its "
           "median over seeds was stored;", "S16 ar3 spread")

# ---------------------------------------------------------------- supplement revision (decision 18)
# Prespecified main-text sentences moved here without change of words (their British spelling
# is kept: placeholders protect them from the spelling pass below).
FROZEN = {}


def frozen(tex: str) -> str:
    key = f"@@FROZEN{len(FROZEN)}@@"
    FROZEN[key] = for_supplement(tex.strip())
    return key


MOVED_S15 = (
    # Round 4 (decision 24, verdict item 15; R1 6): no words that read as a history of earlier versions.
    "\\paragraph{Prespecified sentences relocated from the main text.} The following prespecified sentences "
    "were written for the main text; they are quoted without change of words, and the main text summarizes "
    "them with their main reservations (a change of placement made after the result was read, recorded as a "
    "deviation; section numbers refer to the main text). Where the records below refer to these sentences in "
    "the main text, they refer to the sentences quoted here. "
    # Round 3 (decision 22, item 10): the quotations keep the earlier term.
    "The quoted sentences call the drop of the gain its ``shrinkage''.\n"
    "In contribution (1) of Section~1:\n\\begin{quote}\\small " + frozen(MOVED_C1) + "\\end{quote}\n"
    "In Section~4.2:\n\\begin{quote}\\small " + frozen(MOVED_42) + "\\end{quote}\n"
    "In Section~4.6, after its first sentence:\n\\begin{quote}\\small "
    + frozen(MOVED_46).replace("\n\n", "\n\n\\noindent ") + "\\end{quote}\n"
    "In the first paragraph of Section~5:\n\\begin{quote}\\small " + frozen(MOVED_D) + "\\end{quote}\n\n"
)
sup = once(sup, "\\paragraph{Records.} One deviation after the result was read:",
           MOVED_S15 + "\\paragraph{Records.} One deviation after the result was read:", "S15 moved sentences")

MOVED_S14 = (
    "\\paragraph{Sentences relocated from the main text.} The following sentences were written for the "
    "Discussion of the main text (paragraph ``What was established and what was not''); "
    # Round 3 (decision 22, R3 8): the main text refers to S14 in more than one place.
    # Round 5 (decision 26, verdict item 12; R1 n2): no "now".
    "they are quoted without change of words, and the main text refers here instead (a change "
    "of placement made after the result was read, recorded as a deviation; section numbers refer to the "
    "main text).\n\\begin{quote}\\small " + frozen(MOVED_RANK) + "\\end{quote}\n\n"
)
sup = once(sup, "\\Ssec{15}{Comparison of steps in unsmoothed symbols}",
           MOVED_S14 + "\\Ssec{15}{Comparison of steps in unsmoothed symbols}", "S14 moved sentences")

MOVED_S16 = (
    # Round 5 (decision 26, verdict item 12; R1 n2): no "was written as".
    "\n\n\\paragraph{Prespecified sentences relocated from the main text.} The following paragraphs, with the "
    "prespecified sentences of these checks, were prespecified for Section~4.7 of the main text; they are quoted "
    "without change of words, and the main text summarizes them (a change of placement made "
    "after the results were read, recorded as a deviation; section numbers refer to the main text).\n"
    "\\begin{quote}\\small " + frozen(MOVED_47).replace("\n\n", "\n\n\\noindent ") + "\\end{quote}\n"
)
S17 = r"""
\Ssec{17}{Empirical Bayes estimate of the shrinkage (post hoc)}

\paragraph{Status and model.} This check was added after all other results had been seen; its conditions and reading rules were committed before its code and computation. The per-person prior of the main analysis is read as writer-level Dirichlet random effects. For a row $r$ (the vector $\boldsymbol{\pi}$ or one row of $\boldsymbol{\Pi}$, $\mathbf{B}$, $\mathbf{H}$ or $\mathbf{A}^{(j)}$) with $J_r$ entries, the Dirichlet parameters are $a_{rj}=1+b_{rj}+\tau\bar S_{rj}$, where $b_{rj}$ is the base smoothing and $\bar S_{rj}$ the entry of $\bar{\mathbf{S}}$ from the shared model without the target writer. The mode of this Dirichlet distribution is proportional to $b_{rj}+\tau\bar S_{rj}$, the prior counts that the M step of S4 adds to the expected counts, and its mean is proportional to $a_{rj}$; for finite $\tau$ the two differ, and neither is the shared model's row. The row's precision is $a_{r+}=J_r+\sum_j b_{rj}+\tau\sum_j\bar S_{rj}$. The entries of $\bar{\mathbf{S}}$ sum to 1 within each parameter group, not within each row (S4), so $\tau$ is a total pseudo-sample size that the prior spreads over the rows in proportion to their shares $\sum_j\bar S_{rj}$. Because each writer's prior is built from a different shared model, fitted without that writer and treated as fixed, the summed bound below is a conditional objective, not the marginal likelihood of a single hierarchical model. Instead of choosing $\tau$ on other writers' held-out units, $\hat\tau_s=\arg\max_\tau\sum_v F_v(\tau)$ for each structure $s$ and $k$, where $F_v$ is the variational lower bound on the marginal likelihood of writer $v$'s $k$ training units \citep[variational Bayesian EM for HMMs;][chapter~3]{Beal2003}, summed over the 17 writers of the 15-session panel (training units only, the target writer included). For the \arone{} the bound equals the exact Dirichlet--multinomial marginal likelihood \citep{Minka2000}. Grid: $0$ and $10^{i/4}$ for $i=4,\dots,28$ ($10$ to $10^7$); ties go to the larger $\tau$; the grid is not extended when the estimate lies at an edge. Each variational fit starts from the shared model without $v$ and from $v$'s fit at $\tau=0$, keeping the larger bound. The structure $s^*$ is chosen by the bound at $\hat\tau_s$ among the \hmmthree{} and the \arone{} to \arthree{}. The per-person fit at $\hat\tau$ is the MAP-EM of the main analysis with only $\tau$ replaced; evaluation and summaries are unchanged.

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
Reading (rules fixed before computation, to see whether the readings of the main analysis recur at the estimated $\tau$, not to support them): in both cells, the per-person \hmmthree{} at the estimated $\tau$ beats the shared \hmmthree{}, loses to the own chain for every writer, and leaves a remainder below one thirtieth of the gain; the ratio in this rule is read, as in the main text (Section~3.4), as a description only. Secondary rows: predictions from the variational posterior mean instead of the MAP fit give a gain of 0.171 and 0.160 and a remainder of \e{6.2}{-4} and \e{6.5}{-4}; estimating $\tau$ without the target writer gives the same value as above for 15 and 16 of 17 writers for the \hmmthree{} and $10^7$ for every writer for the AR-HMMs. These secondary rows were not part of the reading rules. As stated in Section~3.3 of the main text, the check is not used as support for the main result.

\paragraph{Interpretation.} The estimate for every AR-HMM lies at the top of the grid, so the bound may still increase beyond $10^7$. A larger $\tau$ also moves the prior toward the normalized $\bar{\mathbf{S}}$ without the base smoothing (Section~3.3 of the main text), so the bound can rise with $\tau$ through the smoothing alone; the check was run only at $\alpha=1$, and the estimate is not an estimate of how much writers differ. Comparing structures by their bounds also compares how tight the variational approximation is for each structure, which was not measured. At the estimated $\tau$ the remainder equals that of the reference fit at $\tau=10^7$ and is about the size of the smoothing effect (S6), which is consistent with an account by smoothing that uses none of the writer's data, although its components were not separated. The confounding of $\tau$ with the base smoothing comes from building the prior from $\bar{\mathbf{S}}$ without the base smoothing; a prior built from the smoothed shared model would separate them, and for the \arone{}, whose bound is exact, this would be cheap, but it was not done. An estimate at the top of the grid for the \arone{} is therefore not evidence that writers' one-state transition tables do not differ. A fully Bayesian multilevel HMM with normal random effects on a logit scale was not fitted.
"""
# Round 5 (decision 26, verdict item 12; R2 6): in S17 the row is l (r is an entry in S4) and the entry
# of a row is i (j indexes the states in A^{(j)}).
_s0 = S17.index("\\paragraph{Status and model.}")
_s1 = S17.index("\\paragraph{Gates.}")
_para = S17[_s0:_s1]
for _old, _new, _n in (("_{rj}", "_{\\ell i}", 11), ("\\sum_j", "\\sum_i", 3), ("row $r$", "row $\\ell$", 1),
                       ("$J_r$", "$J_\\ell$", 1), ("a_{r+}=J_r", "a_{\\ell+}=J_\\ell", 1)):
    if _para.count(_old) != _n:
        sys.exit(f"{TAG} S17 index {_old}: expected {_n}, found {_para.count(_old)}")
    _para = _para.replace(_old, _new)
S17 = S17[:_s0] + _para + S17[_s1:]
sup = once(sup, "\\bibliographystyle{plainnat}", MOVED_S16.lstrip("\n") + S17 + "\n\\bibliographystyle{plainnat}",
           "S16 moved and S17")
sup = once(sup, "Readings were committed before computation also for these additions.",
           # Round 4 (decision 24, verdict item 14; R3 5): the comparison of steps is the one exception to
           # "marked post hoc = a change", stated inside the rule.
           "Readings were committed before computation also for these additions. Counting rule: the changes are "
           "the two extensions (a) and (b) and the additions marked post hoc, with one exception: the "
           "comparison of steps (14) is marked post hoc in the paper because it was conceived after the two "
           "ends were known, but it is not counted as a change, because its conditions were committed before "
           "its code and data. The ranking check (13) is counted as a later check but not as a change, because "
           "it was redesigned after its first version stopped at synthetic gates, before any real data were "
           "read. "
           # Round 3 (decision 22, Codex 5, R1 m-6).
           "The nine changes are a count under this rule, not a count of every decision made after seeing "
           "results.", "S8 counting rule")

# Round 3 (decision 22, item 11 G): the initial distribution is a vector (bold, lowercase). Quoted
# prespecified sentences are still placeholders here and are not touched.
_npi = len(re.findall(r"(?<!\{)\\pi(?![a-zA-Z])", sup))
# (Round 5, decision 26: 13 with the sentence on the chunked objective in S4.)
if _npi != 13:
    sys.exit(f"{TAG} expected 13 non-bold \\pi in the supplement, found {_npi}")
sup = re.sub(r"(?<!\{)\\pi(?![a-zA-Z])", lambda _m: "\\boldsymbol{\\pi}", sup)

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
# Submission prep (decision 27): the journal asks for American spelling throughout, so the quoted
# prespecified sentences take American spelling too; their words are unchanged, and the
# supplement says so where each quotation is introduced (three places).
for key, val in FROZEN.items():
    sup = once(sup, key, american(val), "restore " + key)
if "@@FROZEN" in sup:
    sys.exit(f"{TAG} placeholder left in the supplement")
_nq = sup.count("quoted without change of words")
if _nq != 3:
    sys.exit(f"{TAG} expected 3 introductions of quoted sentences, found {_nq}")
sup = sup.replace("quoted without change of words", "quoted without change of words (in American spelling)")
check_american("mbr-supplement.tex (with quotations)", sup)

# ---------------------------------------------------------------- checks
BAD_ALL = ("mikotomiura", "github.com", "10.5281/zenodo", "exp/gse", "gse-per-person",
           "Online Resource", "ESM", "User Modeling", "GSE")
for name, text in (("mbr.tex", doc), ("mbr-figures.tex", FIGURES), ("mbr-supplement.tex", sup)):
    low = text.lower()
    for bad in BAD_ALL + ("Miura", "Hiroshima", "mmiura", "the author ", "The author "):
        if bad.lower() in low:
            sys.exit(f"{TAG} identity or old venue left in {name}: {bad}")
# Round 4 (decision 24, verdict item 15): no history of versions or reviews in the files.
for name, text in (("mbr.tex", doc), ("mbr-supplement.tex", sup)):
    for bad in ("MBR version", "earlier version", r"after (?:a )?review\b"):
        if re.search(bad, text):
            sys.exit(f"{TAG} version history left in {name}: {bad}")
if "\\citep{Molenaar2004}" not in doc:
    sys.exit(f"{TAG} intro paragraph missing")

for name, text in (("mbr.tex", doc), ("mbr-titlepage.tex", TITLEPAGE), ("mbr-figures.tex", FIGURES), ("mbr-supplement.tex", sup)):
    # Control characters anywhere (a "\t" or "\b" in a non-raw string once broke the abstract).
    if re.search(r"[\x00-\x08\x0b-\x1f]", text):
        sys.exit(f"{TAG} control character in {name}")
for name, text in (("mbr.tex", doc), ("mbr-titlepage.tex", TITLEPAGE), ("mbr-figures.tex", FIGURES), ("mbr-supplement.tex", sup)):
    (MS / name).write_text(text, encoding="utf-8", newline="\n")
print(f"{TAG} wrote mbr.tex, mbr-titlepage.tex, mbr-figures.tex, mbr-supplement.tex; abstract {n_abs} words")
