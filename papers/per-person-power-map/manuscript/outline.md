# Outline: detection map for writer identification and per-writer predictive gain

Working title: When does telling writers apart imply that per-writer models predict better? A preregistered simulation of two tests on keystroke records

Status: claims and contributions fixed before drafting (version of 2026-12-15). Target: an original research article in Behavior Research Methods.

## 1. Take-home sentence

Under the detection rules fixed in advance, identifying writers from keystroke records needed much smaller planted differences than showing that per-writer models predict better than a shared model: with about one to three hours of typing per writer, the prediction test did not reach 80% detection at any planted difference studied while the identification test did, and no condition favoured the prediction test.

Basis: main map, k = 5 and 15 (about 0.9 and 2.7 to 2.8 hours). The prediction test detected at most 10 of 20 replicates in every cell at these lengths (both bases). The identification test reached 80% detection at a planted gain of 1e-2 (real-session base, k = 5) or 3e-3 (both bases, k = 15) with false alarms at most 1/20; on the parametric base at k = 5 it also reached 80% but its false-alarm count of 3/20 excludes those cells from the count. Across all 32 cells of the main map, no counted cell was classified as "prediction only" or "borderline".

## 2. Contributions

C1. A detection map of two existing tests across record length, size and kind of difference.
- Type: new.
- Compared with: the dissociation between identifiability and predictive utility has been argued and shown in brain connectivity (Finn and Rosenberg 2021; Mantwill et al. 2022), in a recommender audit with a single-seed implant ladder and no variation in record length (Zheng et al. 2026), and in a general argument without real data that disclaims being a power calculation (Adam 2026). Sample-size planning for person-specific models has compared power analysis with predictive-accuracy analysis, but for within-person parameters of continuous time series rather than for between-person identification versus gain over a shared model (Revol et al. 2024; Zhang et al. 2025; see also Mansueto et al. 2023). Comparisons of person-specific with multilevel models show that which predicts better depends on the number of occasions per person and on how heterogeneous people are, but they measure prediction error, not the power of a test of gain, and they do not measure identification (Liu 2017; Lafit et al. 2022). In keystroke dynamics, identifying a typist needs a few hundred keystrokes (Ayotte et al. 2020; Acien et al. 2022), whereas how much typing a per-person model needs to beat a shared one has not been measured. The present map adds the dose dimensions: per-writer record length (four levels, about 1 to 20 hours), planted difference size (four levels calibrated on an oracle gain in the symbol units), and kind of difference (three keystroke facets and three temporal structures), with both tests applied to the same replicates and differences planted at the level of individual key presses.
- Evidence: main map table (detection counts, false-alarm counts with Clopper-Pearson intervals, L80 per test); planned Table 2 and Figure 2.
- Strength: established within the simulation for both bases; conditional on the detection rules, because the nominal false-positive levels of the two tests differ (identification 0.05; prediction at most 1/6 from the median condition alone, observed 0/20 in every negative control). A secondary reading with the identification test calibrated on the same rank rule gave the same divergence type in 31 of 32 cells, which does not equalise the levels.

C2. Carrying the map onto real sessions with shuffled writer labels.
- Type: new (extension of C1 to a non-parametric base).
- Compared with: parametric or symbol-level synthetic checks used in earlier evaluations of per-person models, which do not retain the timing and editing structure of real keystroke sessions.
- Evidence: base R (sessions from a public collaborative-writing dataset, writer labels shuffled, null gate passed); 13 of 16 cells had the same divergence type as the parametric base, the three differing cells are listed.
- Strength: conditional (one dataset and task environment; the identification false-alarm rate rose to 4/20 at the longest records and those cells are not counted).

C3. What the symbolization lets either test see.
- Type: new, descriptive.
- Compared with: no direct comparator found; earlier work evaluated the tests on symbol-level differences only.
- Evidence: facet table and temporal-structure table (6 replicates per cell). Differences in correction frequency and in pause length up to a between-writer log-ratio standard deviation of 2 did not reach the largest planted size after symbolization, so they lie outside both tests at that size. A slowly drifting difference (autocorrelation 0.9) was detected more often by identification than by prediction in 7 cells and the reverse in none.
- Strength: established for this symbolization and these transforms; whether other encodings would pass more of the difference is a possibility not tested.

Accompanying resource (one paragraph, not a contribution): the preregistration, frozen code with hashes, replicate-level aggregates and the full cell tables.

## 3. Strongest claim, to be phrased identically in abstract, introduction, discussion opening and conclusion

"Under fixed detection rules, a test that tells writers apart reached 80% detection at smaller planted differences and shorter records than a test of per-writer predictive gain, and no condition favoured the prediction test."

## 4. Not claimed (stated once, in the limitations section)

- The map does not estimate how large real between-writer differences are; synthetic results are not read as effect sizes of real writers, and the gain reported for real data in earlier work is on a different scale.
- The divergence is operational: it may reflect the difference in nominal false-positive levels and the fact that the size axis is a first-order chain quantity of the same family as the identification statistic, and it neither confirms nor refutes the substantive claim that identity and prediction rest on different systems.
- No record length is recommended for any deployed system.

## 5. Section plan and word budget

Body counted from the first word of the Introduction to the last word of the Conclusion, captions included, table and figure contents excluded. Target 7,000 to 9,000 words (no limit in the journal guidelines; recent original articles in the journal have a median of about 9,200 words). Abstract at most 250 words.

| Section | Reader's question | Main content | Budget (words) | Supplement |
|---|---|---|---|---|
| 1 Introduction | Why does telling people apart not settle whether per-person models are worth it, and what is missing? | Problem, three lines of prior work, the gap, the question, the strongest claim, contributions | 1,400 | S1 search record |
| 2 Method | How were the two tests compared? | Status of the analyses (defined once), bases, planted differences, size axis, the two tests, design, detection rules | 2,800 | S2 generator and transforms, S3 calibration, S4 gates and mutation tests, S5 deviations and run records |
| 3 Results | Where do the tests diverge? | Negative controls, main map (Table 2, Figure 1), real-session base, facets, temporal structure, secondary reading and checks | 2,100 | S6 full cell tables, S7 volume null, S8 robustness, S9 listed quantities |
| 4 Discussion | What does the map change, and what does it not show? | Take-home sentence and who it concerns, established versus possible, three recommendations, limitations in one place | 1,500 | |
| 5 Conclusion | | Strongest claim restated | 200 | |

Main text keeps: Table 1 (design), Table 2 (main map: detections, false alarms, L80, divergence type), Table 3 (facets and temporal structures, compressed), Figure 1 (detection rate against planted size, by record length, both tests and bases).

## 6. Mapping of citations to the internal bibliography (kept here only until the bibliography file exists)

Removed before any public release; the mapping lives in the work log.
