# English translation of the frozen conditions (preregistration) of the study

This is a translation of `experiments/20261130-per-person-power-stage1/conditions.md`, which is the authoritative
version and is released unchanged. Where the two differ, the Japanese text governs. GSE is the name of the author's
development repository; ADR numbers, decision numbers and `.steering/` paths refer to its internal records, which
are not part of this release. "Paper 3" is Miura (2026), Per-person sequence models of keystroke behaviour.

# Stage 1 conditions: measuring the detection power of two tests, identification and prediction, on synthetic individual differences (committed before the code and the results, 2026-11-30)

The working record is `.steering/20261130-per-person-power-stage1/` (requirements `requirement.md`, design `design.md` [a hybrid of v1 and v2], decisions 1 to 9 in `decisions.md`). SEED is `SEED` (2026113001).

These conditions fix every value in design.md. Where they differ from design.md, these conditions take precedence (the list of differences and the reasons are in decisions.md, decision 7).

## Question

For each combination of the record length per person (k training sessions) × the size of the planted difference (the oracle gain per symbol, g*) × the kind of difference (keystroke facet, temporal structure), we compute the detection rate and the false-positive rate of the identification test (E1 of the weight-viewing eye v2) and the prediction test (the per-writer gain over a strong shared model selected on other people, from paper 3). We then map the region where the two diverge.

The claim is restricted to "this map" (decision 5). That "the identification and the prediction gain diverge" is itself not claimed as new; [V559][V560][V582][V583] are cited as prior work (that brain-connectivity fingerprints and behavioural prediction depend on different systems [V559, V560], that identification and utility diverge in recommendation [V582], and the general argument that the uniqueness of observations does not indicate per-person structure [V583]). What this study adds is a dose map (record length × size of difference × kind of difference) obtained by planting differences at the level of keystroke key presses, and the carrying of that map over to base R (the one in which actual session labels are mixed).

"Divergence" here is an operational divergence in the detection of the two tests for the same planted difference (which can arise from differences in sensitivity, in the detection rule and in the nominal false-positive level). It neither verifies nor refutes the substantive prior claim that "identification and prediction rest on different systems".

## What is not to be read into the results

- Do not read the synthetic results as an estimate of the size of individual differences among real writers. What can be said is only "the size these two tests can detect, with this base, this way of planting differences and this record form".
- Base R mixes the labels of actual sessions, and the gate (P-RNULL of V1) confirms that it removes true individual differences. Even so, the results on R are conditional on the CoAuthor tasks and on typing on a screen.
- g is the oracle gain of a first-order Markov chain after symbolization (the kit of paper 3), and its scale differs from g of sens (`experiments/20261110-per-person-sensitivity/`) (the difference in the true parameters of an AR(1)-HMM) and from g of D (`experiments/20261112-sensitivity-ten-seeds/`). When values are listed side by side, this must always be stated.
- Do not use the results as grounds for claims in the SSOT of GSE (`docs/research-positioning.md`, ADRs). Placing them beside the ADR-008 expectation of "20 to 100 labels" is for GSE's internal use and is not a claim of the paper (decision 1).
- Do not use O1 data (decision 1, ADR-039 D2 and D3). The upper end of the length, k = 110 (about 20 hours), is a design value and not an O1 measurement.
- Do not build stage 2 (the policy for promotion and stopping) as research.
- Do not overlay threshold tests on the map. Detection rate and false-positive rate are counts over replicate seeds, and the interval is the Clopper–Pearson 95% interval (descriptive).
- Do not name EM states (ADR-046 D1). A CoAuthor session is not a day.
- Base P is a single parametric family only, and robustness to the family is covered by R (no second parametric family is placed). R is not a generator but a mixture of the labels of actual sessions, and the requirement of "at least two kinds of generator" was replaced in decision 6 by "the two bases P and R".
- The key presses of R are CoAuthor editor events (insertion and deletion events of one character), and the pauses may include the time of interaction with the language-model suggestions. An operation that selects a range and deletes it may be one deletion event. The results of R for the pause and correction facets are conditional on that environment.
- The correction facet is asymmetric in sign: c > 0 only adds short typo corrections without a pause (the retyping is alphabetic), and c < 0 removes also the sequences of revision. The DR of the correction facet includes this asymmetry.
- The λ of a level is a value fixed by the median over the 20 calibration writers, and the replicate writers differ from the calibration writers. The actual oracle gain of the replicate writers does not agree with the name of the level (the bootstrap interval of the calibration is listed in D3).
- Symbolization (the kit of paper 3) uses only the times of the key presses and the key categories, and does not carry the time of key holding (dwell is fixed at 100 ms), the times by key pair, or the positions of word and sentence boundaries. This map says nothing about individual differences in those. The pause facet changes only the lengths of the pauses that already exist (D2), so individual differences in the number and the positions of pauses are also outside this map.
- The horizontal-axis g is a quantity of the first-order Markov chain of symbols, and is of the same family as the identification (E1), which counts transitions in a one-state table. That identification reaches more easily at the same g* may be a consequence of the construction, so the map may tilt in favour of identification (the same note as in the conditions of the weight-viewing eye v2).
- Do not place the prediction gain on the real data of paper 3 (about 5×10⁻⁴ nats/symbol) beside the g* levels of this map (the scales differ).
- k < 5 (a new person with few labels) is outside the map.
- The composition of the tasks per writer in R (CoAuthor creative writing and argumentative writing) fluctuates by the chance of mixing the labels. The difference in tasks enters the noise of R and may be one cause of the difference between R and P.

## D0 Handling of data (following D0 of data-privacy and null-from-shared)

- Real data (the public archive of CoAuthor) is read only on the Mac or the HP Z2, and is handled while kept under `~/gse-public-data/`. It is not on the G-GEAR or the Surface (confirmed on the G-GEAR on 2026-11-30).
- The bag of base R (D1), the per-replicate-writer values of R and the per-calibration-writer values of R are placed outside the repo (`$DATA_DIR/stage1/`; `DATA_DIR` defaults to `~/gse-public-data/landscape`). Only the SHA-256 of the bag, the number of sessions in the bag, and the aggregates of the R replicates and calibration are placed in the repo. The aggregates are: for each cell × test, the number, rate and interval of detections; the per-seed values of E1 p of the negative control and the median of the main prediction quantity (per-seed values, not per-writer values); the quantities listed in D8 (range, correlation, overlap, number of non-convergences); the calibration λ, g_cal, the grid values, the bootstrap intervals; the g and the number of people by sign; the effective dispersion; the proportion clamped at the upper and lower bounds; and the standard deviation of the λ guide. Per-writer values are not placed.
- Base P is synthetic only, and per-writer synthetic values may also be placed in results (they are not real data).
- The contents of key presses, symbol sequences, the contents of the bag, the per-writer values of R and the list of held-out writers are not sent to any external LLM (including Codex). What is passed to `/cross-review` is only the code and the diff of these conditions.
- Writer names and IDs (`worker_id`, session IDs) are not put in notes, commits, reports or standard output. Matching of the bag is done by the SHA-256 of the list of IDs.
- The held-out writers (the CoAuthor writers in `~/gse-public-data/landscape/holdout.json`) are not put in the bag or in the calibration in the synthetic stage. If even one is in the bag when it is built, stop. The counting of the number of held-out writers (D9) is done after these conditions are committed.

## D1 Base (writers with zero difference)

### R (actual sessions with mixed labels)

- Bag: the sessions with `in_analysis` = 1 in the hash table of the kit of paper 3 (`papers/per-person-learning/kit/symbols/hashes/coauthor_sha256.csv`) (875 sessions; the held-out writers are not in the table). Using `worker_id` in the metadata, check that no writer of the held-out list is included (stop if any is).
- Each session is read into `(t0, presses)` with `presses_from_file` of the kit's `adapters/coauthor.py`. When building the bag, check that the symbols of the kit's `symbolize(t0, presses)` agree with `sha256_symbols` of the table for all sessions (P-RBAG; stop if even one differs).
- SHA-256 of the bag: sort the session IDs in lexicographic order, and take the SHA-256 of the concatenation of, for each session, the one line `json.dumps([0, presses], separators=(",", ":"))` of `[0, presses]` shifted to t0 = 0 (ending with a newline). Only the value and the count are written in the repo.
- Assignment to synthetic writers (per replicate): first draw the evaluation units of the panel writers (17 writers × H = 5 = 85) from the bag without replacement (`rng.choice(n_bag, 85, replace=False)`, in the order of the 5 of writer 0, the 5 of writer 1, and so on). A session drawn as an evaluation unit is not used for any other unit in that replicate. From the remaining bag, draw for each writer the training units (110 for a panel writer, 5 or 115 for a shared-only writer) without replacement. The sequence of units of a panel writer is the training units (in the order drawn) followed by the evaluation units. Reuse of training units across writers is allowed. The random numbers are [SEED + 1, base, form, seed] of D6. No real writer's label is carried into the assignment to synthetic writers, the replicates or the calibration (the labels are read only for the matching of the bag [D1] and the description of the λ guide [D3]).
- Description of overlap: for each replicate, write in the output the proportion of pairs of synthetic writers that used the same session of the bag, and the maximum number of times one session was used.
- Treatment of t0: shift the times of each session to t0 = 0 (`t − t0`). The symbol sequence does not change by the shift (the kit counts ticks from t0).

### P (parametric, with hidden writing modes)

- At each key press a hidden mode m ∈ {0: flow, 1: hesitation, 2: correction} moves as a first-order Markov chain. The mode of the first key press is 0.
- At each key press, first draw the interval, next draw the category, and last draw the next mode.
  - Interval: with probability p_m a pause d = 2000 + round(exp(ln 2500 + 1.0 · z)); otherwise d = clamp(round(exp(μ_m + σ_m · z)), 1, 1999) (z is standard normal; ms).
  - Category: with probability π_m over (alphabetic, space, punctuation, sentence_punctuation, enter, backspace).
- Values (all decided from synthetic considerations only; no real-data values or real-data aggregates were used):

| | flow | hesitation | correction |
|---|---|---|---|
| π_m | (0.81, 0.15, 0.01, 0.03, 0, 0) | (0.74, 0.15, 0.02, 0.05, 0.02, 0.02) | (0.15, 0.03, 0, 0, 0, 0.82) |
| median interval exp(μ_m) (ms) | 240 | 450 | 200 |
| σ_m | 0.25 | 0.50 | 0.30 |
| pause probability p_m | 0.015 | 0.12 | 0.12 |
| next mode (flow, hesitation, correction) | (0.960, 0.025, 0.015) | (0.120, 0.840, 0.040) | (0.120, 0.050, 0.830) |

- One session: length L seconds (L ~ U{600, …, 700}, integer). Add key presses from t0 = 0 and stop at the first key press whose time exceeds 1000 · L (that key press is not included).
- Symbol gate (P-CENTER, before the main computation): make 200 sessions with seed [SEED + 30], and satisfy all of the following. If not satisfied, stop (when correcting the centre, write it as an addendum to the conditions; before the freeze it may be corrected).
  - For the 5 features of the typing ticks (ticks with f1 > 0 and less than 2 seconds since the preceding key press), the medians of f1, f4 and f5 and the means of f3 and f6 are at least 0.5 times and at most 2 times the kit's reference values β (`beta` in `constants.json`: 150, 0.06, 5.0, 2.0, 0.08). f3 and f6 are proportions whose medians stick to 0, so the mean is used.
  - Symbol distribution: at least 8 symbols have a proportion of 0.001 or more, and the proportion of the most frequent symbol is 0.6 or less.
- All writers are made from the same P (P itself has no difference between writers). Differences are planted only by the transformation of D2.

## D2 How differences are planted (transformation of the sequence of key presses)

### Per-writer direction

- δ_w = (δ_speed, δ_correction, δ_pause) ~ N(0, I) (Σ is the identity matrix). It is drawn once per writer, and the same δ_w is used when the level (λ) and the facet are changed (common random numbers).
- Unit of the input: λ is itself the standard deviation of the log multiplier between writers (Σ = I). The multiplier for each facet is exp(λ · δ). The range of λ is [0, 2] (D3).
- When the facet is a single one (speed, correction, pause), only that component is used and the other facets are not changed. The mixture applies the three at the same time with the same λ, in the order speed → correction → pause.

### The three facets (applied to the sequence of key presses of one session [(t, category)]; t is an integer in ms from t0 = 0)

- The intervals are d_i = t_i − t_{i−1} (from 0 before t_0). Rebuild t' from the transformed intervals.
- Speed (multiplier a = exp(λ · δ_speed)): intervals with d < 2000 become d' = min(round(d · a), 1999), and intervals with d ≥ 2000 are not changed. If a = 1 then d' = d (bit-identical). The cap of 1999 is a design choice so that the speed facet does not newly create pauses (separating speed from pause).
- Pause length (multiplier b = exp(λ · δ_pause)): intervals with d ≥ 2000 become d' = max(round(d · b), 2000), and intervals with d < 2000 are not changed. If b = 1 then d' = d. The number and positions of pauses are not changed (the f5 of symbolization counts the number of pauses, so this facet hardly moves f5. Individual differences in the number of pauses are outside this map; see what is not to be read into the results). Below, "pause" as a facet name means "pause length".
- Correction (log rate c = λ · δ_correction): multiply the frequency of runs of deletions (maximal stretches in which backspace or delete continue) by exp(c).
  - c = 0: do nothing.
  - c < 0: for each run, with probability 1 − exp(c), remove the key presses of that run. If there is a key press after the run, set the interval between the key press before the run (time 0 if there is none) and the key press after the run to the larger of "the interval before the run" and "the interval after the run" (the key presses from the next one on are moved earlier by the corresponding amount). If only one side is a pause, that pause remains. If both sides are pauses, the pauses decrease from two to one. The intervals inside the run (including pauses) disappear together with the removed key presses. If there is no key press after the run, only remove. One random number is drawn per run, in order from the beginning of the sequence.
  - c > 0: candidates are key presses that are neither deletions nor navigation and that have a next key press. r = (number of runs + 0.5) / (number of candidates + 1), q = min(1, r · (exp(c) − 1)). For each candidate (in order from the beginning of the sequence) draw one uniform random number, and with probability q add n backspaces and n alphabetics after that key press (n = `rng.geometric(0.5)`, at least 1, mean 2). All the added intervals are g = the median of the intervals of less than 2 seconds in that session (including the leading interval) (rounded; clamped to 1 to 1999; 1999 if there is no interval of less than 2 seconds). The key presses from the next one on are shifted later by 2 · n · g (the original intervals are kept). Because the added intervals are less than 2 seconds, the number of pauses does not change.
  - Disclosure: q is capped at 1 (with λ = 2 and a large δ_correction, r · (exp(c) − 1) may exceed 1). Because 0.5 is added to r, for a session with 0 runs of deletions the effect is a small addition and not a "multiplication by exp(c)". The runs that are added are short (mean 2), so for symbols of runs of deletions of 14 or more c > 0 hardly acts, whereas c < 0 does (asymmetric in sign). The correction facet also changes the number of symbols and the time of the session by the amount of the added or removed key presses.
  - The random numbers are [SEED + 3, base, form, seed, writer, session index] of D6.
- Check that the sequence after the transformation is in time order and that the times are integers of 0 or more (stop if it breaks).

### Temporal structure (mixture facet only)

- Stable (main): δ_w is used in all sessions.
- Minority: only the writers whose sequence number (panel from 0, shared-only writers continuing) has remainder 0 when divided by 4 have λ, the others 0 (the same rule as the distribution of sens).
- Fluctuating: the direction of session j is δ_{w,j} = √0.5 · δ_w + √0.5 · ε_{w,j}, with ε_{w,j} ~ N(0, I) drawn for each session (the variance is the same as stable).
- Drifting (ρ ∈ {0.5, 0.9}): δ_{w,0} = δ_w, δ_{w,j} = ρ · δ_{w,j−1} + √(1 − ρ²) · ε_{w,j} (the stationary variance is I). The order of sessions is the temporal order within the writer.
- The random numbers of ε are [SEED + 4, base, form, seed, writer] of D6 (3 components per session, in session order).
- The λ of minority, fluctuating and drifting is used as is from the λ of the calibration of the same base, mixture, stable (not re-calibrated; decision 7). The oracle gains of these structures are only measured on the calibration writers and listed (g_cal is obtained by the measurement of D3), and the name of the level on the horizontal axis of the map is called by the g* of stable.

### Volume null (difference 0)

- For each writer, draw once a length multiplier m_w = exp(U(ln 0.5, ln 2)) (the random numbers are [SEED + 5, base, form, seed] of D6).
- P: generate the sessions with length round(L · m_w) seconds (L as in D1).
- R: cut each session of the bag to only the key presses whose time is at most (m_w / 2) · (time of the last key press) (the multiplier is 0.25 to 1, and the width of the ratio between writers is 4 times, the same as P). The sessions of R cannot be lengthened, so they can only be cut, and the geometric mean of the multiplier is 0.5 for R against 1 for P. The records of the volume null of R are shorter overall than the main negative control, so the FA_vol of R may respond to "the difference in volume between writers + the overall shortness". For both bases, the volume null is a control that includes a change of composition (R keeps only the initial part of a session, so the per-writer multiplier is tied to the proportion of progress of the writing; P also fixes the first mode to flow, so the proportion of the initial part changes with the length). The reading is in D8.
- The transformation is not applied (λ = 0).

## D3 The scale of size (the oracle gain per symbol)

- Calibration writers: 20 writers. For each base, δ and the sessions of the base are drawn with [SEED + 20, base] of D6 (P is generated; R from the bag). The same writers are used when the facet and the level are changed.
- For each writer, make an evaluation record (10 hours = add sessions until the symbols reach 36,000 or more) and a long record (100 hours = until the symbols reach 360,000 or more). The number of symbols is counted on the sessions of the base before transformation (λ = 0), and the same set of sessions is used when λ is changed (for R, `n_rows` of the table; for P, count after symbolizing the generated base). In R, shuffle the bag once with the stream [SEED + 20, base], and split the first 300 sessions as the evaluation pool and the remaining 575 sessions as the pool of long records. For each writer, the evaluation record is drawn from the evaluation pool without replacement (sharing between writers is allowed) and the long record is drawn from the long-record pool with replacement. In this way no one's evaluation record enters anyone's long record (neither one's own nor those of the 19 people excluding w). Sampling with replacement is used because the whole bag is about 163 hours (588,227 symbols = 588,227 seconds) and 100 hours cannot be drawn without replacement (decision 7). P is generated in the order evaluation, long.
- The transformation is as in D2 (the random numbers for the correction in the calibration are [SEED + 21, base, writer, session index]). Each session is symbolized with the kit.
- First-order Markov chain: add 0.5 to the counts of symbol pairs N[j, c] (not crossing sessions) and divide by the row (26 symbols).
- g_w(λ) = the difference in log-likelihood per transition on the evaluation record of writer w, "the chain of w's long record − the chain of the combined long records of the 19 people excluding w".
- Scale: g_w^net(λ) = g_w(λ) − g_w(0) (same sessions of the base, same δ, same random numbers). g_cal(λ) = the median of g_w^net(λ) over the 20 people.
  - Reason for taking the difference: even at λ = 0, g_w(0) becomes negative by the penalty for estimating the chain from one's own long record (in the prototype about −2.8e-3 at 20 hours; disclosure below). Taking the difference keeps the λ = 0 part of that penalty out of the horizontal axis of the map. However, λ also changes the number of symbols, the distribution of transitions and the sparseness, so the penalty can change with λ and need not be removed completely by the difference. This scale is "the net gain estimated on finite records (evaluation 10 hours, long 100 hours)" and is not the gain on infinite records. The sampling with replacement of the long records of R does not add 100 hours of independent information (the sensitivity to record length is not examined).
- Calibration (per base × facet × level): levels g* ∈ {1e-3, 3e-3, 1e-2, 3e-2}.
  - First measure g_cal on the grid of λ (8 points: 0.25, 0.5, …, 2) (g_cal is not necessarily monotone, so the endpoints alone are not used for the decision).
  - If no grid point reaches g* and the maximum on the grid is less than 0.9 · g*, that (base, facet, level) is treated as "not reaching g* in the predetermined search (a grid with step 0.25 and the endpoint 2)", and the replicates are not run (reading in D8). This is not a stopping deviation (a treatment decided first in these conditions).
  - If no grid point reaches g* and the maximum on the grid is 0.9 · g* or more, λ = the grid point at which g_cal is maximal.
  - Otherwise, take the first grid point at which g_cal is g* or more as the upper end and the grid point before it (0 if there is none) as the lower end, and apply bisection 20 times (if g_cal(mid) < g*, set the lower end to mid, otherwise set the upper end to mid), λ = (lower + upper) / 2. If |g_cal(λ) / g* − 1| ≤ 0.1 does not hold, stop (write it as a deviation). When g* is crossed many times, this rule picks one near the first crossing. The 8 values of the grid are listed in the output of the calibration.
  - Combinations to calibrate: the mixture of P (4 levels), the mixture of R (4 levels), and speed, correction and pause of R (3 levels each: 3e-3, 1e-2, 3e-2).
- g_cal of minority, fluctuating and drifting: measure with the same calibration writers, changing only the structure, at the λ of the mixture, stable of R (not used for decisions; only listed. It must be attached to every sentence on temporal structure; D8). The evaluation records and long records of fluctuating and drifting are made with the sequences of directions of the respective structures (the sequence of directions is concatenated in the order long record → evaluation). The g_cal of minority is the median over only the writers who have λ (calibration writers whose number has remainder 0 when divided by 4).
- Secondary scale (unit of input): list λ. A facet in which λ is large but g is small is read as "the quantity that passes through this combination of transformation, symbolization and first-order oracle is small" (D8). It is not read as caused by symbolization alone (it may be the choice of transformation or a structure the first-order chain does not capture).
- Quantities to list (not used for decisions): in each combination of the calibration, at the fixed λ, the 2.5% point and the 97.5% point of the median of the bootstrap over the 20 people of g_w^net (1,000 resamples; random numbers [SEED + 23, base, facet, level index]) (an interval conditional on the chosen λ, the bag and the division of the pools). The proportion of the intervals before transformation that are clamped at the speed cap of 1999 and the proportion clamped at the pause floor of 2000, as the mean over writers (the degree to which intervals pile up at the upper and lower bounds; attached to the sentence on the facet). The median and the number of people of g_w^net by the sign of δ of the facet's component (the speed for the mixture) (for the speed facet, the flow intervals of P are near the lower end of the normalization of f1 of symbolization, so a difference in the fast direction may vanish before symbolization).
- Guide for λ (descriptive; not used for decisions; Mac or HP Z2; `scripts/anchor.py`): for each writer in the bag (not held-out; 5 sessions or more), compute the median of the log of the intervals of less than 2 seconds, the log of (number of runs of deletions ÷ number of key presses), and the mean of the log of the intervals of 2 seconds or more, and write only the standard deviations between writers to `results/anchor.json` (writer IDs and per-writer values are not output). The differences actually planted by the transformation are smaller than λ (cap 1999, floor 2000, capping of q, and added key presses increase the denominator), so compare not with λ itself but with the effective dispersion: apply the same 3 quantities to the records of the 20 calibration writers transformed with the λ fixed, and compute the effective dispersion √max(SD_λ² − SD_0², 0) from the standard deviation between writers SD_λ and SD_0 at λ = 0 (an output of the calibration). Marking: a level at which the effective dispersion exceeds the guide is marked "exceeds the dispersion between actual writers". For the mixture facet, the mark is given if any one of the three components exceeds the guide. Base P is also compared with the guide of R (P is synthetic, so the guide is used only as an external scale). The guide includes the fluctuation of sessions within a writer and the composition of tasks per writer, so it comes out larger than the true dispersion between writers (a value near the upper limit), and the mark is biased toward being hard to give. The mark is given by hand after looking at the numbers in summary (D8). The guide is a description of the size of individual differences in real data, but is not used for the claim of the map (it is used only as an external guide to the scale of λ).

## D4 Record form and length

- Main form (form 0): panel 17 writers × 115 sessions, shared-only writers 26 writers × 5 sessions (the form of CoAuthor in paper 3). The sessions of P have the length of D1. The sessions of R have the length of the bag.
- Robustness form (form 1): make the shared-only writers 26 writers × 115 sessions. Base P, mixture, stable only.
- Training length of the panel k ∈ {5, 15, 50, 110}. The evaluation is the last H = 5 sessions. Nested: run the 4 values of k within one replicate (`ks` of `ml.em_writer` and `a_idx` of E1 are both the k units immediately before the evaluation). The robustness form runs only k = 50 (`ks = [50]`).
- Guide to time: one session of P is about 650 seconds, so k = 5, 15, 50, 110 are about 0.9, 2.7, 9, 20 hours. The time of R is obtained per replicate from the median of the number of training symbols (aggregate only).
- Form of a unit: `dict(seqs=[symbol sequence (int64)], pflag=[all True])` (the same as sens. The secondary quantity of the key-press flag of the window is not read).

## D5 The two tests (not changed; loaded without copying; fixed by SHA-256)

At the time of loading, the following SHA-256 are checked, and if even one differs, stop (`scripts/pinned7.py`).

| File | SHA-256 |
|---|---|
| `experiments/20261126-per-person-weight-eye-v2/scripts/eye.py` | 0a966e86dcebebe811cc3442f3b96d5bf72707818f3cba1c17c1676010f1e435 |
| `experiments/20261110-per-person-sensitivity/scripts/pinned.py` (checks the 4 files of tau-extend) | 02317ec7174be93aa60c18a022ba411d5652cc1f97aab7fd1c0408e254ab8006 |
| tau-extend `hmm2.py` | d71f4c206789b2dd33e2acc1569ac69a75006be2d33de227f7f094456a3966bc |
| tau-extend `data.py` | dd93d58b5f942e72a89c77023237eb22f9e6cfa5849aa4e318b74990f6d182e5 |
| tau-extend `ml.py` | 93a3935cef367f1702d2aa4d51715b428945be3dd29a1962aa7aaecaaf64701c |
| tau-extend `hmm_b.py` | f86cca1fd864a29998c94c8ca451f6b5d060113ce4538f10f6d3d6d02fffff8a |
| sens `analysis.py` (`cell`, the 2-stage selection) | ce20b5855bbe89cbe635f6af40e6f5993f9cb0ff3e47d8771ccd7bbfdfb3f4ef |
| sens `run_synth.py` (`run_rep` for matching) | 103ad29bcae6eee2b7c95fa117906a7098399effe494203b00775b7f2d951f5f |
| sens `synth.py` (generation of units for matching) | 41c60dd5ec954f6d1bd526560c318f96847641533e31f3826f099fb443d64ee3 |
| D `ten.py` (`rule`, `detected`) | 0071816b5d12b73e5a6a96641c579a80830116e0a9165bc890a8fe900fea289a |
| D `pinned5.py` (checks the 4 files of sens and the calibration) | 7f8674c4fe13befe825bfbacff1309bd58234f13654f3bc8168e2783ab3b8574 |
| sens `results/calibration.json` (checked by `pinned5`) | d8c8c55f05e03f70e6c44b49789af4b46c95f3d6f99bcd570851a8bb2fe3f18d |
| kit `symbolizer.py` | 41e469077d56cc27400fbdf987b465b9bc98f90ea95163e08b97458e04df5b4b |
| kit `constants.json` | 02026505567ec2f8d310c84f8fa57a1899ceca6b1d1c77fe41ac45cc1e955eed |
| kit `adapters/coauthor.py` | f79c03f9fa138d7bb08ca961d7223c5aee5ab290e21918b3e2568439434c6638 |
| kit `adapters/categories.py` | d41ec7a663b194e90969c1f548f00276043da72efcd55e6f9cbcaaeaf9fa30eb |
| kit `adapters/__init__.py` | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| kit `hashes/coauthor_sha256.csv` (bag of R and P-RBAG) | a4285ba10c5ecd06434bfe904c705cf45186059b8213cc40b889dfbc643c28da |

- Identification (E1): the `p` of `E1` of `eye.eval_cell(UC, P, H, k, 0, perms, key)`. Detection = p ≤ 0.05 (the rule of v2 as it is). `UC = eye.count_writers(writers, 26)`. E2 and E3 are computed but not read (and not written to the output). The permutations are `eye.draw_perms(rng, P)` (2,000).
- Prediction: the procedure of tau-extend. The shared model of all writers (4 structures, 10 starting points, `ml.pool_units`, `ml.pool_starts`, `H.fit`, `H.base_prior`) → the shared model excluding w (`ml.fit_pool_excl`) → the fit of the writer (`ml.em_writer`, `structs = ml.STRUCTS`, 9 values of τ, `do_folds = False`) → the 2-stage selection on other people (the main quantity of `analysis.cell` of sens: the 2-stage [others] own − the shared model excluding w of the same structure; the median of the per-writer values and the proportion on the good side).
- Prediction detection = `ten.detected` of D (median > U, and proportion on the good side ≥ 0.8). U is the maximum of the medians of the 5 negative-control seeds with the largest numbers for the same base, same form and same k (the construction of `ten.rule`. The choice of seeds is in D8).
- `scripts/rep.py` is a thin entry point that calls the contents of `run_rep` of sens (`fit_full`, `fit_excl`, `writer_job`) with the same arguments and the same random numbers, and receives the sequence of units from outside. The true g (`SY.gain`) is not called, and 0.0 is put into the writer's `g` passed to `analysis.cell` (the `g` and `recovery` fields of `cell` are not read). The matching is P-MATCH of V1.

## D6 Replicates, seeds and the flow of random numbers

### Numbers

- Base: R = 0, P = 1. Facet: none = 0, speed = 1, correction = 2, pause = 3, mixture = 4. Structure: stable = 0, minority = 1, fluctuating = 2, drifting 0.5 = 3, drifting 0.9 = 4, volume null = 5. Form: main = 0, robustness = 1. Level index: g* = 0 → 0, 1e-3 → 1, 3e-3 → 2, 1e-2 → 3, 3e-2 → 4.

### Table of replicates (in the order of plan; numbers start from 0 at the top; the numbers are not changed even if rows are cut)

| Group | Base | Facet | Structure | Form | Level | Seeds |
|---|---|---|---|---|---|---|
| main negative control | R | none | stable | main | 0 | 0 to 24 |
| main map | R | mixture | stable | main | 1e-3, 3e-3, 1e-2, 3e-2 | 0 to 19 |
| main negative control | P | none | stable | main | 0 | 0 to 24 |
| main map | P | mixture | stable | main | 1e-3, 3e-3, 1e-2, 3e-2 | 0 to 19 |
| facets | R | speed, correction, pause | stable | main | 3e-3, 1e-2, 3e-2 | 0 to 5 |
| temporal structure | R | mixture | minority, fluctuating, drifting 0.5, drifting 0.9 | main | 1e-2, 3e-2 | 0 to 5 |
| volume null | R, P | none | volume null | main | 0 | 0 to 14 |
| robustness negative control | P | none | stable | robustness | 0 | 0 to 14 |
| robustness | P | mixture | stable | robustness | 1e-2, 3e-2 | 0 to 5 |

- In total 25 + 80 + 25 + 80 + 54 + 48 + 30 + 15 + 12 = 369 runs (levels that are not reached are not run, so the number may decrease). The order within the table is base → facet → structure → level → seed.
- Basis for the number of seeds (Monte Carlo error): the main map has 20 seeds, and the MCSE at DR = 0.8 is about 0.089 (about 0.126 for 10 seeds). In the main negative control, 5 seeds (seeds 20 to 24) are for U and 20 seeds (seeds 0 to 19) are for FA, and the upper limit of the Clopper–Pearson interval for 0/20 is about 0.168 (about 0.308 for 10 seeds). For the facets and the temporal structure (6 seeds), the MCSE at DR = 0.8 is a coarse 0.163, so they are limited to L80 and a description of the ordering (D8). The number of seeds was decided by balancing this error against the budget of D7 (240 hours per base) (the researcher's approval, after attack-me round 1).
- Errors in the decision "DR ≥ 0.8" (values computed in advance by the binomial; not used for decisions): when the true DR is 0.6, 0.7, 0.8, 0.9, the probability of "16 seeds or more" with 20 seeds is about 0.051, 0.238, 0.630, 0.957. For "5 seeds or more" with 6 seeds, about 0.233, 0.420, 0.655, 0.886. The probability that prediction and identification are "≤ 0.5" (10 seeds or fewer with 20 seeds) when the true DR is 0.6, 0.7, 0.8 is about 0.245, 0.048, 0.003.
- When cutting order (4) is applied (main map 10 seeds, main negative control 15 seeds [seeds 10 to 14 for U, and 10 seeds 0 to 9 for FA]): "DR ≥ 0.8" is 8 or more of 10 seeds, with probability about 0.167, 0.383, 0.678, 0.930 when the true DR is 0.6, 0.7, 0.8, 0.9. "≤ 0.5" is 5 or fewer of 10 seeds, with probability about 0.367, 0.150, 0.033 when the true DR is 0.6, 0.7, 0.8. "FA ≤ 0.1" is 1 or fewer of 10 seeds, with probability about 0.914, 0.485 when the true false-positive rate is 0.05, 1/6.
- Fluctuation of U (a disclosure not used for decisions): U is determined by the maximum of 5 seeds, so if the medians of the negative control are exchangeable, the false-positive rate of prediction conditional on U fluctuates over the width of Beta(1, 5) (mean 1/6). The seeds of the main map, FA and FA_vol all share the same U, so if U is high at some (base, k), the DR of prediction at that (base, k) falls together at all levels. Mixing in this fluctuation, the probability of satisfying "FA ≤ 0.1" is about 0.50 with 20 seeds and about 0.57 with 10 seeds. The intervals and MCSE of DR and FA are conditional on U and do not include this shared fluctuation.
- The negative control does not depend on the facet or the structure (λ = 0 applies no transformation), so the groups of facets and temporal structure use the U and the false-positive rate of the main negative control of the same base and the same form.

### Random numbers (all `np.random.default_rng([...])`)

| Use | Key |
|---|---|
| sessions of the base (draw from the bag of R, generation of P) and δ_w | [SEED + 1, base, form, seed] (independent of facet, structure and level. Levels of the same seed share the sessions of the base and δ_w and differ only in the λ of the transformation. The random numbers of the fit contain the replicate number in the key, so they are not shared between levels) |
| transformation of correction | [SEED + 3, base, form, seed, writer, session index] |
| ε of fluctuating and drifting | [SEED + 4, base, form, seed, writer] |
| m_w of the volume null | [SEED + 5, base, form, seed] (the sessions of the base of the volume null are [SEED + 1, base, form, seed + 100]) |
| fit of the shared model of all writers | [SEED + 11, replicate number, structure number (position in `ml.STRUCTS`)] |
| fit of the writer | [SEED + 10, replicate number, position in the panel] |
| permutations of E1 | [SEED, base, facet, structure, form, k, level index, seed] |
| equalization of the amount of E1 (key of `equalize`) | [SEED + 93, base, facet, structure, form, k, level index, seed] |
| calibration writers | [SEED + 20, base]; the correction is [SEED + 21, base, writer, session index]; ε of fluctuating and drifting is [SEED + 22, base, writer]; the bootstrap is [SEED + 23, base, facet, level index] |
| P-CENTER | [SEED + 30] |
| P-RNULL, P-PNULL (gates of E1 only) | seeds 1000 to 1099 (the keys of the sessions of the base are as in the table above) |
| small form of selftest | seeds 9000 to 9099 |

- The order within the draw of the sessions of the same base: (P) from writer 0 in order, for each writer the session length L → each key press. (R) first draw in one call the bag indices of the 85 evaluation units of the panel, and then, from writer 0 in order, for each writer draw the bag indices of the training units (positions within the remaining bag after removing the evaluation units). Both are drawn from the same stream. δ_w is drawn, after the sessions of the base have been drawn for all writers, 3 components at a time from writer 0 in order.
- The order within the draw of the calibration writers: (R) the shuffling of the bag (the division into the evaluation pool and the long-record pool) once → from writer 0 in order, the shuffling of the evaluation pool and the sampling with replacement from the long-record pool → δ of everyone. (P) for each writer generate in the order evaluation → long → δ of everyone.

## D7 Time rule, cutting order and placement

- Placement: the bag of base R, the calibration of R, the replicates of R, P-RBAG and P-RNULL are on the Mac or the HP Z2. The calibration of base P, the replicates of P, selftest and mutation may be on any machine including the G-GEAR. One replicate is run on one machine, and the versions of Python and numpy and the machine are written in provenance (P-XMACH is not made a gate. The same replicate is not compared across machines).
- `JOBS` is up to the number of logical cores of the machine (G-GEAR 16).
- Estimate: after selftest and mutation, measure the time of seed 0 of the main negative control of P (G-GEAR) and seed 0 of the main negative control of R (Mac or HP Z2). For each base compute "the time of one run × the number of runs of that base" (the robustness form is estimated at 1.5 times the time of one run). Only the estimate and the time are looked at, and the values of the replicates are not looked at.
- Budget: if the estimate for a base exceeds 240 hours on the machine that runs it, cut in the following order (write in notes how far it was cut): (1) remove the drifting 0.5 of the temporal structure. (2) Remove 3e-3 of the facets. (3) Remove robustness (form 1). (4) Of seeds 10 to 19 of the main map and seeds 15 to 24 of the main negative control, remove those that have not yet been run (when this is applied at the first estimate, the main map returns to 10 seeds and the main negative control to 15 seeds. U is the 5 seeds with the largest numbers among the remaining negative controls). Seeds 0 to 9 of the main map and seeds 0 to 14 of the main negative control are not cut. If the estimate still exceeds the budget after cutting everything, do not enter the main computation, stop and ask the researcher.
- The budget of 240 hours is not changed by the command line (the code has no argument for it).
- Mid-course estimate: each time one replicate is run, output "the sum of the time run + the estimate of the kept runs not yet run", and while it exceeds 240 hours, apply the next step of the cutting order only to the replicates not yet run (replicates already run are not cut). If the sum of the time run exceeds 240 hours even after applying all the cuts, stop and write `stopped = budget` in plan.json. That plan is not reported as the main analysis (the report can be produced only as a deviation with `--partial`), and is not resumed. To continue, write an addendum to the conditions and run it as a separate version.
- If a replicate fails with an exception, rerun it once with the same key (write the number and the name of the exception in `retried` of plan.json). If it fails again, record it in `failed` and treat it as missing, and continue to run the rest (not rerun even on resumption). The report does not count the missing replicates and writes their numbers in `plans` of summary (the denominator appears in n of each cell). Only when the first run of the estimate (seed 0 of the main negative control) fails twice, stop and ask the researcher.
- Non-convergence of EM is handled as it is in the construction of the prediction test that is loaded fixed (not changed). The number of non-converged starting points of the shared model of all writers (`pool_full_diag`) and the number of non-converged starting points of the fit of the writers (the sum of `diag` of `em_writer`, for each k) are recorded per replicate, and the mean over seeds per cell is included in the listed quantities of summary.
- The report stops if even one replicate of `kept` of plan.json (excluding `failed`) is missing. When it is produced with `--partial`, treat it as a deviation and write the missing numbers in summary.
- Resumption (when plan.json exists): check the hash of the code and the seed of plan.json, and carry over `kept`, `cuts_applied`, `retried`, `failed`, `seconds` and the time of the first run. The times of existing replicates are also counted in the total of the budget. A plan with `stopped = budget` is not resumed.
- The researcher is asked only when the case falls outside the rules of this section (even after cutting everything the first estimate exceeds the budget, the first run of the estimate fails twice, a null gate fails, the calibration does not enter ±10%). The grid, the levels and the form of reading are not changed midway. When stopping because the case is outside the rules, write it in notes as a deviation.
- If a null gate (P-PNULL, P-RNULL) fails, do not enter the main computation for that base, stop, ask the researcher, and write it as a deviation (the handling of R is in the last section of D8).
- The seed, the hash of the code and the rows of existing replicates are checked, and if they differ, stop (the same as sens). The same for the calibration.
- Order of running: P-CENTER, selftest and mutation → calibration → P-PNULL (G-GEAR); P-RBAG, P-RNULL and the λ guide (Mac or HP Z2) → time estimate → main negative control → main map → facets → temporal structure → volume null → robustness.

## D8 Form of reading (decided before the results)

### Quantities (cell = base × facet × structure × form × k × level)

- Identification: the detection of a replicate = E1 p ≤ 0.05. E1 p is (1 + the number of permutation statistics at or above the observed) / 2,001, so the actual threshold is 100/2,001 (about 0.04998), and p never equals exactly 0.05 (the boundary of P-RULE is for confirming the rule).
- Prediction: the detection of a replicate = `ten.detected` (median of the main quantity > U, and proportion on the good side ≥ 0.8). U is the maximum of the medians of the main quantity of the 5 negative-control seeds with the largest numbers for the same base, same form and same k (for the main form seeds 20 to 24; for the case where cutting order (4) was applied and for the robustness form seeds 10 to 14). The seeds of U do not share the sessions of the base with the seeds of the map (main 0 to 19; after cutting 0 to 9; robustness 0 to 5) (the negative control and the map share the base by the same seed number, so that the value of the same base as the seed itself does not enter U).
- The nominal false-positive levels differ between the two tests: identification is nominally 0.05. Prediction, if the medians of the negative control are exchangeable, has an upper bound of 1/6 from the median condition alone (the probability that the sixth exceeds the maximum of five), and falls further under the good-side condition. In the sentence for the main map, both the points and the intervals of FA must be attached, and "the nominal levels differ, so the divergence need not be a difference in sensitivity" must be written.
- Secondary reading with calibration at the same rank (fixed in advance): read identification with the same construction as the median condition of prediction. The secondary detection of identification = the E1 p is smaller than the minimum of the E1 p of the seeds of U for the same base, same form and same k (the upper bound is 1/6 if exchangeable). The good-side condition of prediction is not imposed on identification, so the false-positive levels of the two tests are not equalized (the actual false-positive rate of prediction may fall below 1/6). With this secondary detection, DR, FA, FA_vol, L80 and the region of divergence are computed by the same rules as the main and listed beside the main map. The decision is made on the main map.
- Detection rate DR = the proportion of the seeds of that level that were detected. False-positive rate FA = the proportion detected among the seeds of the negative control that are not seeds of U (for the main form the 20 seeds 0 to 19; after cutting and for the robustness form the 10 seeds 0 to 9) (the same seeds for both tests). The false-positive rate of the volume null, FA_vol = the proportion detected among the 15 seeds of the volume null (the U of prediction and the threshold of the secondary identification are those of the main negative control of the same base). With 15 seeds, "FA_vol ≤ 0.1" is 1 seed or fewer, and the probability of satisfying it when the true rate is 0.05 or 1/6 is about 0.83 or 0.26 (stricter than FA with 20 seeds).
- Interval: attach to DR, FA and FA_vol the Clopper–Pearson 95% interval and the MCSE (√(DR(1 − DR)/n)). When DR is 0 or 1, the MCSE is not output and only the interval is given. The interval and MCSE are conditional on U (the fluctuation of U in D6).
- L80 (per base × facet × structure × form × k × test): the smallest of the levels with DR ≥ 0.8 such that all the larger levels that were run also have DR ≥ 0.8. "None" if there is none (the same construction as L80 of `ten.rule`). Below levels that were not run (levels not reached, levels cut) nothing is known, so if there is a level not run below L80, add "<the level not run> was not run (below it unknown)".
- Quantities to list (not used for decisions; output by `report` into summary): the median of E1 p per level (for an even count, the mean of the middle two); the mean over seeds and the range (minimum and maximum) of the median of the main quantity of prediction; λ, g_cal with its bootstrap interval, and g by sign; the mean over seeds of the median number of training symbols (for each k); the mean over seeds of the correlation between the total number of symbols per writer and each component of δ (the transformations of speed and correction change the number of symbols, in order to read the part of detection that passes through the amount); the mean over seeds of the median of the main quantity of prediction on only the writers with a minority difference; the description of the overlap of R (the mean of the proportion of pairs and the maximum number of uses); the mean over seeds of the number of non-converged starting points of the shared model of all writers and of the fit of the writers (D7); the λ guide and the effective dispersion (D3); the proportion of intervals clamped at the upper and lower bounds (D3); and the distributions of E1 p of the negative control and of the median of the main quantity of prediction.
- The sentence for levels not reached, the rule for the difference at drifting, the sentence for the region of divergence and the mark of the λ guide are written by hand after looking at the numbers in summary (the code only outputs the numbers).

### Region of divergence (main map; base × k × level)

- "Identification only": DR of identification ≥ 0.8 and DR of prediction ≤ 0.5. "Prediction only": the reverse. A cell in which one DR is ≥ 0.8 and the other exceeds 0.5 and is below 0.8 is counted separately as "borderline (leaning to identification / leaning to prediction)" and is not included in the region of divergence (because the difference between the two rates may lie within the fluctuation of seeds; with 20 seeds and a true DR of 0.7, the probability of "≤ 0.5" is about 0.048).
- Only the cells in which FA ≤ 0.1 for the test that detected are counted (the value of the same base and same k). For base P, FA_vol ≤ 0.1 is also required. For base R, FA_vol is not used as a gate and is only listed (the volume null of R is short overall [D2], and the U of prediction is built from the negative control of long records, so the FA_vol of R can act as a gate that lets only prediction fall or pass for a reason other than the difference in amount). When the condition is not satisfied, write "not counted because the false-positive rate of (test) exceeds 0.1". FA ≤ 0.1 means 2 seeds or fewer out of 20, and the probability of satisfying it is about 0.925 if the true false-positive rate is 0.05, about 0.329 if it is 1/6, and about 0.50 when the fluctuation of U is mixed in (D6). This condition tends to drop cells of the test with the higher nominal level (prediction), so read it together with the secondary reading with calibration at the same rank.
- "Both" and "borderline" do not change the way of counting, but when FA (and FA_vol for P) on either side exceeds 0.1, mark that side when writing (to identify a "both" supported by the looser test).
- Sentence: "For base <R/P> at k = <k> (about <time> hours) and g* = <level>, identification detected in <n> of <n_s> seeds (FA <a>/<n_f>) and prediction in <m> of <n_s> seeds (FA <b>/<n_f>) (<identification only / prediction only / both / borderline / neither reaches 0.8>). The median of the main quantity of prediction is <minimum> to <maximum> over the range of seeds. λ = <λ> (<if the guide mark applies, 'exceeds the dispersion between actual writers'>)". <n_s> and <n_f> are the numbers of seeds run (main 20 and 20; after cutting 10 and 10). List whether the region is the same or different for bases R and P, and when it is different write "depends on the base". Add that the difference between R and P may be mixed with the composition of tasks in the bag and the shortness of the volume null of R (D2).
- The region of divergence under the secondary reading with calibration at the same rank is also listed in the same form of sentence. For a cell in which the kind of divergence changes from the main map, attach the actual FA (point and interval) of both, and write "read with calibration at the same rank it becomes <kind>" only when the intervals of the two FA overlap. When they do not overlap, only list them. In both cases, do not write that the difference in nominal levels has been separated out.

### Keystroke facets (R, stable)

- For each facet, output the L80 of the levels reached for each test (6 seeds, so 0.8 means 5 or more of 6 seeds).
- Levels "not reached" (not reached in the search of the grid and the endpoint of D3): write "the difference of <facet> did not reach the oracle gain per symbol g* = <level> on a grid with step 0.25 up to 2 for the standard deviation of the log multiplier between writers (the quantity that passes through this combination of transformation, symbolization and first-order oracle is small)". Read it only as outside the detection of both tests, not as there being no individual difference in that facet of typing, and not as caused by symbolization alone. For the pause facet, add that only the length of pauses is changed (the number of pauses is not changed).
- The comparison between facets is only the ordering of DR at the same g*.

### Temporal structure (R, mixture)

- For each structure × level × k × test, list the number of detections out of 6 seeds and the interval (L80 is not output).
- To each sentence, the g_cal of that structure (D3) must be attached (because even with the same name of level the actual oracle gain differs by structure).
- For a cell in which at drifting the DR of identification is higher than the DR of prediction (a difference of 2 seeds or more out of 6), write "the difference of drifting <ρ> was detected by identification in <n> of 6 seeds and by prediction in <m> of 6 seeds (identification more by 2 seeds or more)". Write the reverse in the same form. If neither, only list. Do not rephrase the difference in the number of detections as a mechanism (such as "picks up temporal proximity").
- Minority: of the 17 panel writers, only the 5 whose sequence number has remainder 0 when divided by 4 (about 29%) have the difference. The detection rule of prediction requires a proportion on the good side ≥ 0.8, so with 5/17 writers having the difference it is not satisfied unless most of the writers without difference fall on the good side. Even if prediction does not detect at minority, do not read it as "prediction does not pick up a minority difference", and write "owing to the construction of this detection rule". List the median of the main quantity of prediction on only the writers with the difference. Identification is listed as "how far it picks up with the permutation over the whole panel".

### Volume null

- The test and k for which FA_vol exceeds 0.1 on base P are described as "picked up by a difference in amount and composition (the proportion of the initial part)", and the cell of that test at that k is not counted in the region of divergence (the rule above). The FA_vol of R is read as "difference in amount + overall shortness + difference in composition" (D2) and only listed, not used as a gate, and not listed as having the same meaning as the FA_vol of P.

### Robustness (P, k = 50)

- List the DR of both tests (1e-2, 3e-2, 6 seeds) and FA (negative control, the 10 seeds 0 to 9; U is seeds 10 to 14) when the shared-only writers have 115 sessions, beside the value of the main form of P at k = 50. L80 is not output.

### When R falls at the gate of the label-mixed null

- Do not run the replicates of R (build the map with P only). Stop, ask the researcher and write it as a deviation (a review of decision 6).

### Range of sentences that may be written

- Only the map (the sentence above), L80 and the region of divergence. Do not write, as a claim of the paper from this map, "the length at which it becomes worth moving up to a per-person model in GSE" (it may be used as an internal design value of GSE).

## D9 How to count the number of held-out writers (decision 2; after these conditions are committed, on the Mac or the HP Z2)

- Input: the list of held-out writers (the `worker_id` column of `coauthor` in `~/gse-public-data/landscape/holdout.json`), the set of names of the `.jsonl` files in the CoAuthor archive (`.zip`) (session IDs), and the metadata (the `session_id` and `worker_id` columns of `metadata.csv`). Nothing other than these is read (the contents of the sessions are not opened).
- Counting: among the sessions in the archive, count by writer those whose `worker_id` is in the held-out list, and output only the number of writers with 20 or more. Also output the total number of held-out writers and the SHA-256 of the list (the same construction as `make_holdout.py` of landscape).
- Not to be output: IDs, the number of sessions per writer, their distribution (including the maximum and the median).
- Output: one line of JSON to standard output and `results/holdout_count.json` in the repo (the same 3 values and the SHA-256 of the counting code).
- Code: `scripts/count_holdout.py` (committed before counting).
- Use: the construction of a confirmation level is decided by an addendum to the conditions after seeing this number.
- Result (2026-11-30, Mac, `results/holdout_count.json`): 18 held-out writers, of whom 4 have 20 sessions or more. The SHA-256 of the list agrees with `holdout_summary.json` of landscape.
- Decision (the researcher, 2026-11-30, after attack-me round 1): stage 1 places no confirmation level on the held-out writers, and the held-out writers are not opened. With 4 people the per-person detection rate cannot be confirmed, and opening them would make them unusable for a later confirmation. Stage 1 is only the synthetic map (bases P and R). Confirmation on the held-out writers is to be considered at another stage with enough people (the "confirmation on the held-out writers" of decision 5 was moved outside stage 1).

## V1 Gates (to be passed before the main computation; synthetic only. Only P-RBAG and P-RNULL use real data)

| Gate | Condition to pass |
|---|---|
| P-HASH | All the SHA-256 of D5 agree (stop at the time of loading) |
| P-CENTER | The symbol gate of D1 |
| P-ID | At λ = 0 (multiplier 1 for speed and pause, rate 0 for correction), the sequences of key presses of 20 sessions of P and of 3 hand-made sequences are bit-identical |
| P-FACE | Speed does not change intervals with d ≥ 2000, and pause does not change intervals with d < 2000. Correction increases the number of deletion key presses at c > 0 and decreases it at c < 0 (20 sessions of P, c = ±1). Correction does not change the number of intervals of 2 seconds or more at c > 0. The sequence after the transformation is in time order and the times are integers of 0 or more |
| P-HAND | On hand-made sequences, the results of speed (a = 2), pause (b = 0.5) and correction (deletion with probability 1, corresponding to c = −∞, on 3 sequences [a sequence whose interval before the run is large, a sequence whose interval after the run is a pause, a sequence in which both sides are pauses], and addition with q = 1 [the added interval is the median of the intervals of less than 2 seconds]) agree with the hand-counted sequences |
| P-NODUP | In a fake bag of R of the main form (200 sessions made with P), with all units of one writer having different bag indices, A (k = 110) and B do not share sessions of the bag |
| P-DIFF | At λ > 0, δ_w of two writers differ |
| P-PLANT0 | At λ = 0, the sequences of key presses after the transformation of all writers are the same as the base |
| P-CRN | For the same seed, level 0 and levels > 0 have the same sessions of the base (generation of P, bag indices of R) |
| P-FEW | At minority, the writers with λ_w > 0 agree with the writers whose sequence number has remainder 0 when divided by 4 |
| P-DRIFT | In the sequence of directions of drifting (1,000 writers × 115 sessions), the adjacent correlation is ρ ± 0.02 and the variance is 1 ± 0.05. For fluctuating, the correlation of the part fixed per writer is 0.5 ± 0.02 |
| P-VOL | In the volume null, the maximum ÷ minimum of the total number of symbols of the panel writers is 2 or more (P). The same for the fake bag of R |
| P-ORACLE | On a hand-made table of counts for 3 people and 3 symbols, g_w agrees with the hand-computed value to within 1e-12 (the chain excluding w) |
| P-CAL | In a small calibration (P, mixture, 8 writers, evaluation 2 hours, long 10 hours, g* = 1e-2), g_cal at the λ of the grid and bisection is within ±10% of g* |
| P-MATCH | Feeding the same units (the small form built with `SY.build` of sens: panel 4 writers × 11 sessions, shared-only 3 × 5, length 150 to 200, k = 1, 5) to `run_rep` of sens and to `rep.py`, the `pool`, `n_eval`, `r1` for each k, `n_train` and `self` of each panel writer are bit-identical |
| P-SPLIT | In the main form, the evaluation units enter neither the training units (`DT.split`), nor the shared model excluding w (exclude of `pool_units`), nor A (`a_idx`) of E1 |
| P-BAGSPLIT | In a fake bag of R (200 sessions made with P), (a) the bag indices of the 85 evaluation units of a replicate of the main form are all different and do not overlap the bag indices of any other unit, and (b) in a small calibration (6 writers, evaluation pool 60), no one's evaluation-record bag indices enter anyone's long record |
| P-RULE | On hand-made summaries of replicates (negative control 15 seeds, 10 levels), U (the 5 seeds with the largest numbers), the secondary threshold, DR, FA, FA_vol, MCSE (not output at the ends), L80, the region of divergence (main and secondary), and the marks of "both" and "borderline" agree with the hand-counted values. The rule that applies the cutting order only to the replicates not yet run (`apply_cuts`) agrees with the hand-counted values. Boundaries (a median exactly at U is not a detection; a good-side proportion of exactly 0.8 is a detection; p of exactly 0.05 is a detection; a DR of the other side of exactly 0.5 is counted as "identification only"; FA of exactly 0.1 is counted). The way of taking the median. The report stops at a missing replicate of kept |
| P-POS | In a small form (P, panel 8 writers × 60 sessions, shared-only 6 × 5, k = 50, mixture, λ = 1), E1 p ≤ 0.05, and the median of the main quantity of prediction > 0 with a good-side proportion ≥ 0.8 |
| P-PNULL | With P, main form, λ = 0, 100 seeds (1000 to 1099), run only E1, and for each k the proportion with p ≤ 0.05 is 0.10 or less and the Kolmogorov–Smirnov p against the uniform distribution of p is 0.01 or more. Limit of detection (binomial; values only for the proportion condition at one k): when the true false-positive rate is 0.05, 0.08, 0.10, 0.15, the probability of passing the proportion condition at that k is about 0.989, 0.82, 0.58, 0.10. A large break (0.15 or more) is caught, but looseness around 0.10 may be missed. The gate is decided by combining the proportions at the 4 values of k and the KS, so the probability that the gate passes when it is correct (true rate 0.05) is, if the 4 values of k are independent, about 0.955 from the proportion condition alone (about 0.989 if they are completely identical), and combining the KS condition (false failure 0.01 per k) it falls by a few more per cent |
| P-RBAG (Mac / HP Z2) | The symbols of the sessions of the bag agree with `sha256_symbols` of the kit's table for all sessions; 0 held-out writers; record the SHA-256 and the count of the bag |
| P-RNULL (Mac / HP Z2) | The same construction as P-PNULL on R (the gate of the label-mixed null). If it fails, as in D8 |

| Mutation | Gate that should turn red |
|---|---|
| x1: sample sessions of the bag with replacement within one writer (A and B may use the same session) | P-NODUP |
| x2: make δ_w a single one for all writers | P-DIFF |
| x3: set the drifting ρ to 0 | P-DRIFT |
| x4: build the oracle chain without excluding w | P-ORACLE |
| x5: set m_w to 1 in the volume null | P-VOL |
| x6: do not exclude w in the shared model excluding w in `rep.py` | P-MATCH |
| x7: set the probability of the added correction to r · exp(c) and add even at c = 0 (the transformation is not the identity) | P-ID |
| x8: mix one evaluation unit into the training (m6 of tau-extend) | P-SPLIT |
| x9: build U of prediction from all 15 negative-control seeds | P-RULE |
| x10: redraw the sessions of the base for levels > 0 by the level index | P-CRN |
| x11: do not remove the evaluation units of R from the pool from which the other units are drawn | P-BAGSPLIT |
| x12: draw the long record of the oracle of R from the whole bag without separating it from the evaluation pool | P-BAGSPLIT |

- The mutations are run with `check_mutations.py`, and it is confirmed that the named gate is red and that the other gates that turn red agree exactly with the list that has been checked (`ALSO`) (so as not to let through a mutation that turns everything red; the practice of null-from-shared). `ALSO` is P-PLANT0 for x7, P-MATCH for x8, and P-NODUP for x11 (the evaluation units may become sessions of the same bag as the training units of the same writer).
- P-PNULL, P-RNULL and P-POS take time, so they are not run in the mutations (only the fast gates of selftest are run). The limit of detection of P-PNULL is written in the table above.
- The JSON of selftest and mutation contains the hash of the code (`run_plan.code_hash`), the git HEAD and the uncommitted changes of the experiment directory. The freeze commit includes the records of all selftests (green) and mutations (`ok` true) rerun with the code to be frozen.

## V2 Provenance

- `provenance.json`: the git HEAD, the uncommitted changes of the experiment directory, the SHA-256 of the scripts and loaded files, the versions of Python and numpy, the machine, JOBS, the time of each replicate, the λ and g_cal of the calibration, and the SHA-256 of the bag (R).
- `run.sh` runs stage by stage: `selftest` (P-CENTER to P-POS and mutation), `calibrate-p`, `pnull`, `plan-p` (replicates of P), `count-holdout`, `rbag`, `anchor` (λ guide), `calibrate-r`, `rnull`, `plan-r` (replicates of R), `report`.
- Output is written with LF. JSON is written to a temporary file and then replaced.

## Values computed before writing the conditions (disclosure, 2026-11-30, G-GEAR, Python 3.11.9, numpy 2.4.6)

Before writing these conditions, the following was measured with a throwaway prototype in the scratchpad (not in the repo), using only synthetic key presses. No real data, no held-out writers and no values of the two tests (E1 p, the main quantity of prediction) were computed.

1. Speed of symbolization: about 35 µs per row for 40 synthetic sessions (25,790 rows), and about 40 µs for 200 sessions (129,315 rows) (single thread).
2. Adjustment of the centre of P (3 times): with the initial values (median flow interval 210 ms etc.), the median of f1 119, the mean of f3 0.048, the median of f4 3.84, the median of f5 3, the mean of f6 0.036, 12 symbols at 0.1% or more. At the second time f1 147, f3 0.086, f4 3.42, f5 2, f6 0.037 (10 symbols). With the values of the table of D1 (third time), for 200 sessions the median of f1 147, the mean of f3 0.091, the median of f4 3.36, the median of f5 2, the mean of f6 0.053, 11 symbols at 0.1% or more, the proportion of the most frequent symbol 0.485. The thresholds of the symbol gate (8 symbols, 0.6, 0.5 to 2 times) were decided after seeing these values. The seeds differ from P-CENTER of D6 (the prototype used seeds 1 and 2).
3. Rough form of the oracle gain (16 writers, long record 20 hours, evaluation 5 hours, the median of g_w before taking the difference): at λ = 0, −0.00284. Mixture at λ = 0.5 and 2: 0.0167 and 0.0408; speed 0.0139 and 0.0160; correction −0.0013 and 0.0068; pause −0.0016 and 0.0059. Seeing this, (a) the scale that subtracts the value at λ = 0 (D3), (b) setting the upper end of λ to 2 and not running levels that are not reached (D3, D8), and (c) the sampling with replacement of the long records of R (D3) were decided. The transformation of the prototype has the same construction as D2, but the keys of the random numbers differ.
4. Time of fitting (values not looked at; 17 × 115 + 26 × 5 sessions of synthetic P; single thread): symbolization of 2,085 sessions took 8 seconds with 16 in parallel, and the shared symbols number 1,295,955. The ar3 of the shared model of all writers (10 starting points) took 1,867 seconds, the ar3 of the shared model excluding w took 8 seconds, and the ar3 of one panel writer (k = 5, 15, 50, 110) took 38 seconds. The estimate from these is about 35 to 40 minutes per replicate (G-GEAR, JOBS 16; determined by the time during which the 4 structures of the shared model of all writers run in parallel). The time rule of D7 is applied not to this estimate but to the measurement of the first run.

## Changes after the conditions (before writing the code, 2026-11-30, results not seen)

- Mutation x7 was reworked. The first sentence (apply rounding and the cap of 1999 even at speed multiplier 1) does not change the sequence at multiplier 1, because `round(d) = d` and `d < 2000`, and so cannot turn the gate red.
- D3: the length of the oracle record is counted by the number of symbols of the sessions of the base before the transformation (because if the set of sessions changes with λ the random numbers would not be common).
- D6: the key [SEED + 22, base, writer] for ε of fluctuating and drifting in the calibration was added (it had been omitted).
- D1: the one line of the SHA-256 of the bag is `[0, presses]` after the shift to t0 = 0 (the t0 before the shift is not carried into the bag). For matching, the SHA-256 of the list of session IDs (in lexicographic order, newline-separated) is also written in `bag_info.json` (the IDs themselves are not written).
- D3: the session index of the random numbers for the correction in the calibration counts the evaluation record from 0, followed by the long record (the sequence of directions remains in the order long record → evaluation record).
- D7: the placement of real data is the same as landscape (the archive and the 2 metadata files in `~/gse-public-data/coauthor/raw/`, and `~/gse-public-data/landscape/holdout.json`). run.sh checks with the same SHA-256 as landscape. The output of R is `~/gse-public-data/landscape/stage1/`.
- V1: the other gates that turn red in the mutations besides the named gate were only P-PLANT0 for x7 (the symbols of the writers at λ = 0 change from the base) and P-MATCH for x8 (the evaluation leaks into the training, and the value changes from `run_rep` of sens, which is not given m6) (`ALSO` of `check_mutations.py`). P-MATCH is fast, so it was put in quick (quick excludes P-CENTER, P-CAL and P-POS).
- Disclosure (values of the gates before the freeze, 2026-11-30, G-GEAR, Python 3.11.9, numpy 2.4.6): all of selftest is green (1,162 seconds). P-CENTER with 200 sessions has the median of f1 146, the mean of f3 0.0938, the median of f4 3.41, the median of f5 2, the mean of f6 0.0670, 14 symbols at 0.1% or more, and the proportion of the most frequent symbol 0.479. P-CAL (8 writers, evaluation 2 hours, long 10 hours) gives g_cal = 0.0102 at λ = 0.156 (g* = 1e-2; 0.0314 at λ = 2). P-POS (panel 8 writers, k = 50, λ = 1) gives E1 p = 0.0005, the median of the main quantity of prediction 0.0363 and a good-side proportion 1.0. These are values looked at only as gates and are not replicates of the main computation. The whole selftest was run with the code before the fix to `summarize.py` (restricting the region of divergence to the main form), and after the fix the quick selftest was rerun with the code (d35d0a36) and was green.

## Changes after attack-me round 1 (before the freeze, 2026-11-30, G-GEAR, replicates of the main computation not run)

The points raised by attack-me (stage prereg, round 1, verdict major; the record is A1 to A20 of `.steering/20261130-per-person-power-stage1/attack-me/prereg-stage1/round-1/verdict.md`) were corrected as in the list approved by the researcher. They are incorporated in the text of the sections above. The main ones:

- D1, D3: the evaluation units of R were removed from the other units of that replicate. The bag of the oracle of R was divided into the evaluation pool (300) and the long-record pool (575) (A1; gate P-BAGSPLIT and mutations x11 and x12 were added).
- D2: in the correction facet at c < 0 the pauses before and after a run are kept, and at c > 0 the added intervals were set to the median of the intervals of less than 2 seconds (A2). The pause facet was renamed "pause length", and the reading was changed to "the quantity that passes through this combination of transformation, symbolization and first-order oracle is small" (A3).
- D6, D7: the seeds of the main map were set to 20 and the main negative control to 25 (the researcher's approval), and the added seeds were put at the end of the cutting order (A5). Added: the budget is not changed by the command line, stopping when exceeded midway, rerunning of failed replicates, the handling of missing replicates in the report, and the handling when P-PNULL fails (A7, A13, A18).
- D8: the difference in nominal false-positive levels was written, and a secondary map with the nominal levels aligned was fixed in advance (A4). The region of divergence was made "one side ≥ 0.8 and the other ≤ 0.5", with "borderline" in between. The MCSE and the probabilities of error in the decision were written (A5). Readings of the minority and of the volume null of R (A6, A8), and the range of the prediction quantity, FA and g_cal were added to the form of sentences (A17). The listed quantities were put into the output of the report, and the way of taking the median was corrected (A11).
- D3: the bootstrap interval, g by sign and the λ guide (A10, A14, R1-5) were added to the listed quantities.
- D9: the result of the number of held-out writers and the decision not to open the held-out writers at stage 1 were written (A9; the researcher's decision).
- What is not to be read into the results, the question: each item of A16. V1: revision of P-FACE, P-HAND, P-RULE and P-POS, the limit of detection of P-PNULL, and the provenance in JSON (A12, A15).

Disclosure (values computed or seen before the freeze that were not in the sections above):

- Count of D9 (Mac): 18 held-out writers, of whom 4 have 20 sessions or more (`results/holdout_count.json`).
- P-RBAG (Mac): bag 875 sessions, symbol mismatches 0, sessions of held-out writers 0, total symbols 588,227 (`results/bag_info.json`).
- The grid of levels {1e-3, 3e-3, 1e-2, 3e-2} and starting the levels of the facets at 3e-3 were decided in design.md before the prototype (disclosure 3 above). What was decided after the prototype is only (a) to (c) of disclosure 3 above.
- Record of mutations: `results/mutations/mutations.json` of commit d35d0a36 had `ok` false. This is the record of a run before adding P-MATCH of x8 to `ALSO`, and the set of reds of each mutation agreed with the present `ALSO`. In the code after round 1, x11 turned P-NODUP red in addition to the named P-BAGSPLIT (as expected), so it was added to `ALSO` with the reason.
- The good-side threshold of P-POS was aligned from 0.75 to 0.8 after seeing the value before the freeze (good-side proportion 1.0). It was a value that passes even after the alignment.
- What was looked at in deciding the number of seeds (20, 25) was only the binomial probabilities and the time estimate (disclosure 4 above), and the values of the replicates were not looked at.
- With the code after round 1, the quick selftest is green (24 seconds, G-GEAR). The full selftest and the mutations will be rerun with the code to be frozen after round 2.

## Changes after attack-me round 2 (before the freeze, 2026-11-30, G-GEAR, replicates of the main computation not run)

The points raised by attack-me (stage prereg, round 2, verdict minor, Codex major; the record is B1 to B15 of `.steering/20261130-per-person-power-stage1/attack-me/prereg-stage1/round-2/verdict.md`) were corrected as in the list approved by the researcher (B16 [a list of cells in which the prediction quantity contains the value of real data] is not adopted; the researcher's decision). They are incorporated in the text of the sections above. The main ones:

- D7: on resumption plan.json is carried over, and the times of existing replicates are also counted in the budget. In the mid-course estimate the cutting order is applied to the replicates not yet run. A plan stopped by the budget is not made the main analysis and is not resumed. A replicate that failed twice continues as missing. The researcher is asked only when the case falls outside the rules (B1, B2).
- D5, D8: U and the secondary threshold are built from the 5 negative-control seeds with the largest numbers and do not share the base with the seeds of the map (B3). The fluctuation of U was disclosed (B4). The secondary map was renamed "secondary reading with calibration at the same rank", and it is not written that the levels were equalized (B5; the "secondary map with the nominal levels aligned" in the section on changes after round 1 was renamed to this). In the region of divergence of R, FA_vol is not used as a gate. The volume null includes a change of composition (B6). The number and probabilities of decisions after cutting were written, and the form of sentence was made "/n" (B7).
- D2: that removing a run with pauses on both sides reduces the pauses by one was written and added to P-HAND (B8).
- D3: the λ guide is compared with the effective dispersion of the records after transformation. The rule of marks (mixture, P) and that the guide is near the upper limit were written. The report puts the guide in summary (B9). The proportion clamped at the upper and lower bounds was put in the output of the calibration (B10). The calibration measures first on a grid with step 0.25 and then applies bisection, and only when neither the grid nor the endpoint reaches is it "not reached" (B11). The scale was called "the net gain estimated on finite records" (B12).
- D7, D8: the number of non-convergences of the shared model of all writers and of the fit of the writers is recorded and listed (B13). The range of values of the limit of P-PNULL, the end of the MCSE, the L80 of levels not run, and the marks of "both" and "borderline" (B14). Corrections of the sentences of what is not to be read into the results, D0 and D1 (B15).

Disclosure: with the code after round 2, the quick selftest is green (24 seconds, G-GEAR), and mutations x1 to x12 were all as the named gate and `ALSO` (the record run in the scratchpad; for the freeze commit it will be rerun into results/). The expected value of the marks of "both" and "borderline" of P-RULE was wrong as first written (no mark); because the FA_vol of prediction is 2/15, which exceeds 0.1, a mark on prediction is correct (a value of a hand-made summary, not a value of the replicates). The probabilities of B4 (about 0.50 and 0.57) and of B7 were computed in advance by the binomial and the beta-binomial.

## Last disclosure before the freeze (2026-11-30, G-GEAR, Python 3.11.9, numpy 2.4.6, code d3163812)

`run.sh selftest` was rerun with the code to be frozen (`results/selftest.json`, `results/mutations/`, `results/provenance_selftest.json`; all record the code hash af95c3c5…, HEAD d3163812 and no uncommitted changes).

- All of selftest is green (1,201 seconds). Mutations x1 to x12 all had the named gate red, and the other reds agreed with `ALSO` (P-PLANT0 for x7, P-MATCH for x8, P-NODUP for x11) (`ok` of `mutations.json` is true).
- P-CENTER has the same values as before (200 sessions; the median of f1 146, the mean of f3 0.0938, the median of f4 3.41, the median of f5 2, the mean of f6 0.0670, 14 symbols at 0.1% or more, the proportion of the most frequent symbol 0.479).
- P-CAL (8 writers, evaluation 2 hours, long 10 hours, g* = 1e-2): g_cal on the grid at λ = 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2 is 0.0130, 0.0223, 0.0313, 0.0304, 0.0288, 0.0314, 0.0297, 0.0300 (not monotone; one of the reasons the grid of D3 was added). λ = 0.141, g_cal = 0.01035, bootstrap interval 0.0082 to 0.0117, proportion of intervals clamped at the upper bound 0.00025, at the lower bound 0.0154.
- P-POS (panel 8 writers, k = 50, λ = 1): E1 p = 0.0005, the median of the main quantity of prediction 0.0370, good-side proportion 1.0.
- These are values of a small form seen only as gates and are not replicates or calibration of the main computation. `results/selftest_quick.json` remains as an old record run with the code before round 1 (not used as a basis for the freeze).

## Addendum 1 to the conditions (version 2): removing the budget cap and the cuts for base R (2026-12-09, HP Z2, decision 23, values of the replicates not seen)

- **What is changed**: only for plan-r of base R, remove the budget of D7 (240 hours) and the cuts and stopping based on it, and run all 210 kept runs (excluding the 12 rows of levels not reached) to the end. The budget is fixed at 10,000 hours (effectively no cap) in `scripts/run_plan_r_v2.py` and is not changed by the command line. It is started with `bash run.sh plan-r-v2`.
- **What is not changed**: the table of replicates, the seeds, the grid, the levels, the calibration, the null gates, the form of reading (D8), the rules of the report, and base P (as in version 1. P finished with 147 runs, 167.8 hours and 0 levels of cuts; decision 13). The set of files covered by the hash of the code, including `run_plan.py` (CORE), is not rewritten (the hash of the code is the same as in version 1, af95c3c5…).
- **Reason**: the estimate of D7 is "the time of seed 0 of the main negative control × the number of runs", and the first run of R took 3,268 seconds. When actually run, replicates at higher levels are heavier (one run at the main-map level 0.03 takes about 9,600 seconds), and this estimate counted the remaining time far too small. Estimating the remainder by the measured time per level, under the rule all 4 levels of cuts would apply, and it would stop with `stopped = budget` when the time run reaches 240 hours, and R could not be reported as the main analysis (D7). Since R is included in the claim as the carrying over to real data (the beginning of the text), missing runs for the sake of the budget are avoided.
- **What was seen when deciding**: only the times of plan.json (seconds per replicate, 112 runs done, 0 levels of cuts, the estimate) and the lines of time of run.log. The values of the replicates (E1 p, prediction quantity), aggregates and the report were not seen.
- **Handover**: stop plan-r of version 1 (started in run 20261203) before any level of cuts is applied (cuts_applied = 0, kept = 210), and resume with version 2 from the same plan.json and the same place for the output of R. The one run that was running when it was stopped is discarded and rerun (the same key, so the same replicate). The 112 runs already done are carried over since the hash of the code, the seed and the rows agree. `budget_hours` of plan.json becomes 10,000, and both runs are listed in `runs`.
- **Report**: the main analysis of R is made with the plan of version 2, and notes write "the budget of R was removed in addendum 1 to the conditions (version 2)" with the reason. It is also disclosed that under the budget rule of version 1 R would have been stopped (the estimate).
