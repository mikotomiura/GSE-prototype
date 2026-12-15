# Outline: record needed by an identification test and a test of per-writer predictive gain

Working title: How much record does each of two tests need? Telling writers apart and detecting per-writer predictive gain in a preregistered simulation of keystroke records

Status: claims and contributions fixed before drafting (version of 2026-12-15), revised after the first internal review (same day): the claim is narrowed to the power of the two tests under their rules, and post hoc readings of the frozen aggregates are added. Target: an original research article in Behavior Research Methods.

## 1. Take-home sentence

At the record lengths where the identification test detected planted differences between writers, the prediction test under its fixed rule mostly did not detect them, and in no cell with a planted difference did it detect more often than identification. Each level carried a positive oracle gain on 100-hour records, but post hoc a shrunk per-writer first-order chain fitted to the training records had a gain to attain in only 9 of the 27 cells the prediction test did not detect (18 had none, including 9 of the 15 counted identification-only cells), and at k <= 15 only at the largest size.

Basis: main map, k = 5 and 15 (about 0.9 and 2.7 to 2.8 hours). The prediction test detected at most 10 of 20 replicates in every cell at these lengths (both bases). The identification test reached 80% detection at a planted gain of 1e-2 (real-session base, k = 5) or 3e-3 (both bases, k = 15) with false alarms at most 1/20. At k = 50 and 110 the prediction test reached 80% only at 3e-2 and, on the parametric base at k = 50, at 1e-2; the identification test reached it at 1e-3 or 3e-3. Every level of the main map carries a positive oracle gain by calibration (median over calibration writers, on 100-hour records); post hoc, the gain attainable at each record length was computed on the calibration writers (first-order chain only, plan committed before the run, Section 3.4 and Supplement S10). Post hoc, reading identification at p <= .005 did not change the ordering. Post hoc: at short records the procedure chose the shared model (tau = infinity) for most writers below the largest level; without the share condition the prediction test reached 80% at k <= 15 only at 3e-2 with k = 15, and it never detected more replicates than identification.

## 2. Contributions

C1. A detection map of two tests from an earlier evaluation across record length, size and kind of difference.
- Type: new.
- Compared with: the dissociation between identifiability and predictive utility has been shown in brain connectivity (Finn and Rosenberg 2021; Mantwill et al. 2022) and in the evaluation of personal models from mobile sensing (Saeb et al. 2017, with Little et al. 2017; DeMasi et al. 2017), and argued in two preprints (Zheng et al. 2026; Adam 2026). Sample-size planning for person-specific models has compared power analysis with predictive-accuracy analysis, but for within-person parameters rather than for between-person identification versus gain over a shared model (Revol et al. 2024; Zhang et al. 2025; see also Mansueto et al. 2023). Comparisons of person-specific with multilevel models measure prediction error, not the power of a test of gain, and do not measure identification (Liu 2017; Lafit et al. 2022). In keystroke dynamics, identifying a typist needs a few hundred keystrokes (Ayotte et al. 2020; Acien et al. 2022), whereas how much typing a per-person model needs to beat a shared one has not been measured. The earlier evaluation from which both tests come checked the prediction side on differences planted in the symbol sequence; the present map plants differences in key presses, applies both tests to the same replicates, crosses per-writer record length (four levels, about 1 to 20 hours), planted difference size (four levels calibrated on an oracle gain in the symbol units) and kind of difference (three keystroke facets and four temporal structures), and adds a real-session base.
- Evidence: Table 2 and Figure 1 (detection counts, false-alarm counts with Clopper-Pearson intervals, L80 per test, divergence type with post hoc boundary marks); Section 3.3 and Supplement S10 (post hoc readings).
- Strength: established within the simulation for both bases as a statement about the power of these two tests under their rules; conditional on the rules, because the nominal false-positive levels differ and the size axis is of the same family as the identification statistic. The secondary reading gave the same type in 31 of 32 cells, and the post hoc reading without the share condition reversed no cell; neither equalises the levels.

C2. The ordering of the two tests is the same on a parametric generator and on real sessions with shuffled writer labels.
- Type: new (extension of C1 to a non-parametric base).
- Compared with: parametric or symbol-level synthetic checks in earlier evaluations, which do not retain the timing and editing structure of real keystroke sessions.
- Evidence: Section 3.2; 13 of 16 pairs of cells had the same divergence type, the three differing pairs are listed.
- Strength: conditional (one dataset and task environment; the identification false-alarm rate rose to 4/20 at the longest records and those cells are not counted; the base R volume null was shorter than its negative controls).

C3. Planted facets that, with this transform and a first-order oracle, did not reach the largest size, and the response of each test to drifting differences.
- Type: new, descriptive.
- Compared with: no direct comparator found; earlier work evaluated the tests on symbol-level differences only.
- Evidence: Table 3 (6 replicates per cell). Differences in correction frequency and in pause length up to a between-writer log-ratio standard deviation of 2 did not reach the largest planted size, for this transform, symbolization and first-order oracle together. A difference drifting with autocorrelation 0.9 was detected more often by identification than by prediction in 7 of 8 cells and the reverse in none, although its oracle gain was close to zero.
- Strength: established for this transform, symbolization and oracle; where the loss arises is not located.

Accompanying resource (one paragraph, not a contribution): the preregistration, frozen code with hashes, replicate-level aggregates and the full cell tables.

## 3. Strongest claim

Identical in the abstract and the introduction:

"With one to three hours of typing per writer, the identification test reached 80% detection at the larger planted differences, whereas the prediction test, under its fixed rule, did not reliably detect them; at every record length, wherever the prediction test reached 80%, so did the identification test."

The attainable-gain result follows in the next sentence, worded differently in the abstract (counts of cells) and the introduction (largest size only at one to three hours).

Paraphrased more briefly at the opening of the discussion and in the conclusion (requested by all reviewers in the first internal review).

## 4. Not claimed (stated once, in the limitations section)

- The map does not estimate how large real between-writer differences are; synthetic results are not read as effect sizes of real writers, and the gain reported for real data in earlier work is on a different scale. No record length is recommended for any deployed system.
- The divergence is a property of two tests and their rules: it may reflect the difference in nominal false-positive levels and the size axis of the same family as the identification statistic, and it neither confirms nor refutes the substantive claim that identification and prediction rest on different features of behaviour.
- Other tests of predictive gain and other symbolizations were not run.

## 5. Section plan and word budget

Body counted from the first word of the Introduction to the last word of the Conclusion, captions included, table and figure contents excluded. Target 7,000 to 9,000 words (no limit in the journal guidelines; recent original articles in the journal have a median of about 9,200 words). Kept below the target on purpose (about 5,900 words after the second internal review, about 6,600 after the third with the post hoc attainable-gain section): nothing is added to reach it; the evidence needed to evaluate the claim is in the main text and the details are in the supplement. Abstract at most 250 words.

| Section | Reader's question | Main content | Budget (words) | Supplement |
|---|---|---|---|---|
| 1 Introduction | Why does telling people apart not settle whether per-person models are worth it, and what is missing? | Problem, prior work (dissociation, evaluation practice, sample-size planning), the earlier evaluation and how this study differs, the question, the strongest claim, contributions | 1,400 | S1 search record |
| 2 Method | How were the two tests compared? | Status of the analyses (defined once, including post hoc), bases, planted differences, size axis with the unit per hour, the two tests, design, detection rules | 2,800 | S2 symbolization, tests, generator and transforms; S3 calibration; S4 gates and mutation tests; S5 deviation and run records; S11 ADEMP and random numbers |
| 3 Results | Where do the tests diverge, and what is set beside the prediction test's non-detections (the choice of the shared model, the attainable gain)? | Negative controls, main map with both bases and the secondary reading (Table 2, Figure 1), post hoc readings, facets and temporal structures, volume null and robustness | 2,100 | S6 full cell tables, S7 volume null, S8 robustness, S9 listed quantities, S10 post hoc readings |
| 4 Discussion | What does the map change, and what does it not show? | Take-home paraphrase and who it concerns, measured versus possible, relation to earlier work, three reporting and planning practices, limitations in one place | 1,500 | |
| 5 Conclusion | | Strongest claim paraphrased | 200 | |

Main text keeps: Table 1 (design), Table 2 (main map: detections, false alarms, L80, divergence type, boundary marks), Table 3 (facets and temporal structures, compressed), Figure 1 (detection rate against planted size, by record length, both tests and bases).

## 6. Mapping of citations to the internal bibliography (kept here only until the bibliography file exists)

Removed before any public release; the mapping lives in the work log.
