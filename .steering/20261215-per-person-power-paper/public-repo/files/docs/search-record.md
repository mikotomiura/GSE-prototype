# Search record

This file is the full record of the literature searches summarized in Supplement S1 of the manuscript. It lists every
query that was run, the source, the date, the count that the source reported and how many titles and abstracts were
read. Queries are given verbatim. Counts are those the source reported on the search date; they are not deduplicated
across queries.

The searches looked for studies that would remove the claim of the paper: a study that compares, on the same
simulated replicates, the detection rate and false-alarm rate of an identification test and of a test of per-person
predictive gain across record length and the size and kind of the difference. Three narrower questions were searched
for:

- (a) studies that measured both the identification of individuals and the predictive gain of per-person models on
  the same records, and studies that made the difference between the two their subject;
- (b) studies that compared power analysis and predictive accuracy analysis, or the record length each needs, for
  person-specific models, and studies that compared person-specific and pooled (multilevel) models in prediction as a
  function of record length;
- (c) studies that measured how much record keystroke identification needs, or how much record per-person keystroke
  models need to beat a shared model.

Scopus, Web of Science, the ACM Digital Library and IEEE Xplore were not searched (they require a subscription).
"Not found" below means not found within these searches.

The searches were run with the help of language-model assistants working for the author. The recorded searches
(Q1 to Q19, G1 to G5 and round 3) were run through the APIs by script, or in a browser for Google Scholar, and
their counts were taken from the sources. The searches of sets A, B and C were run by separate assistant agents,
whose records are reported as they recorded them. Every abstract cited in the manuscript was retrieved again
verbatim from the OpenAlex, Semantic Scholar or arXiv API.

## Round 1 (2026-11-30): question (a)

Sources: the OpenAlex works API (`filter=title_and_abstract.search:<query>`, `per-page=50`, count from `meta.count`)
and the arXiv API (`search_query=<query>`, count from `opensearch:totalResults`).

Titles were screened as follows. Among the first 50 results of each query (in relevance order), the results whose
title or abstract held both an identification term (identif, authenticat, verif, de-anonym, fingerprint, attribution,
linkab, biometric) and a personalization term (personali[sz], user-specific, person-specific, idiographic,
user-dependent, subject-dependent, individualized model, per-user) were selected by script, and their titles were
read. Where the API held no abstract, the terms were matched on the title alone. In Q4 to Q8, results whose title
held a medical term (cancer, disease, clinical, patient, gene and similar) were excluded without reading.

| # | Source | Query (verbatim) | Count | Titles read / abstracts read |
|---|---|---|---|---|
| Q1 | OpenAlex | `(keystroke OR "typing behavior" OR "typing behaviour" OR "text entry" OR "touch typing") AND (personalized OR personalization OR "user-specific" OR "user-dependent") AND (identification OR authentication OR verification OR identifiability)` | 80 | 39 / 1 |
| Q2 | OpenAlex | `(keystroke OR typing) AND ("user-specific model" OR "user-dependent model" OR "personalized model") AND ("user-independent" OR generic OR population OR global)` | 141 | 10 / 0 |
| Q3 | OpenAlex | `("language model" OR "next word" OR "word prediction" OR keyboard) AND (personalized OR personalization) AND ("author identification" OR "authorship attribution" OR "user identification" OR identifiability)` | 61 | 48 / 2 |
| Q4 | OpenAlex | `(recommender OR recommendation OR "user modeling") AND (personalization OR personalized) AND ("re-identification" OR "de-anonymization" OR "user identification" OR identifiability)` | 239 | 41 / 1 |
| Q5 | OpenAlex | `(gait OR "activity recognition" OR accelerometer) AND (personalized OR "user-dependent" OR "user-specific" OR "subject-dependent") AND (identification OR authentication OR verification OR biometric)` | 522 | 44 / 0 |
| Q6 | OpenAlex | `(idiographic OR "person-specific") AND (nomothetic OR pooled OR multilevel) AND (prediction OR predictive OR forecasting) AND ("experience sampling" OR "ecological momentary" OR "intensive longitudinal")` | 71 | 21 / 1 |
| Q7 | OpenAlex | `(fingerprinting OR identifiability OR "individual identification") AND ("individualized prediction" OR "individual-level prediction" OR "person-specific model" OR "personalized model") AND (behavior OR behaviour OR behavioral)` | 10 | 6 / 1 |
| Q8 | OpenAlex | `(identifiability OR identification) AND (personalization OR personalized) AND ("same data" OR dissociation OR trade-off OR discrepancy) AND (behavioral OR behavioural OR sensor OR keystroke)` | 115 | 43 / 0 |
| Q9 | arXiv | `abs:keystroke AND (abs:personalized OR abs:personalization OR abs:"user-specific") AND (abs:identification OR abs:authentication OR abs:verification)` | 15 | 3 / 0 |
| Q10 | arXiv | `abs:personalized AND abs:"language model" AND (abs:"author identification" OR abs:"authorship" OR abs:identifiability)` | 856 | 20 / 3 |
| Q11 | arXiv | `(abs:recommender OR abs:recommendation) AND abs:personalization AND (abs:"re-identification" OR abs:"de-anonymization" OR abs:identifiability)` | 561 | 42 / 0 |
| Q12 | arXiv | `(abs:gait OR abs:"activity recognition") AND (abs:personalized OR abs:"user-dependent" OR abs:"subject-dependent") AND (abs:identification OR abs:authentication OR abs:biometric)` | 121 | 2 / 0 |
| Q13 | arXiv | `abs:idiographic AND (abs:nomothetic OR abs:pooled OR abs:multilevel) AND (abs:prediction OR abs:forecasting)` | 4 | 1 / 0 |
| Q14 | arXiv | `abs:identifiability AND abs:personalization AND (abs:behavioral OR abs:sensor OR abs:keystroke OR abs:user)` | 2,161 | 21 / 0 |

Notes:

- Q1 was first run with `typing` as a single term, which returned 7,662 results (it matched the chemical sense of
  "typing"); the query was narrowed to the one above, and the first query is not in the table.
- On this date the arXiv API matched terms broadly by stem, so its counts did not reflect the Boolean restriction (for
  example, `abs:identifiability AND abs:personalization` returned 5,374 results, of which 1 of the first 20 held both
  words in its abstract). The arXiv counts are given as reported and should not be read as the size of a restricted
  set.
- Found: Zheng (2026), from Q4, and Adam (2026), from Q7, both read in full text. A third study (sequential smartphone
  behaviour, person-specific and global models) was read in abstract only.
- In Q5, the abstract of Casale, Pujol and Radeva (2011) was not available from the API.

## Round 2 (2026-12-15): questions (b) and (c)

### Recorded searches (OpenAlex, title and abstract, relevance order)

| # | Source | Query (verbatim) | Count | Titles read / abstracts read / full texts read |
|---|---|---|---|---|
| Q15 | OpenAlex | `("statistical power" OR "sample size" OR "number of observations" OR "time points") AND (idiographic OR "person-specific" OR "individual-level" OR "N=1") AND (model OR network OR "vector autoregressive")` | 3,121 | 12 / 10 / 1 |
| Q16 | OpenAlex | `("statistical power" OR "power analysis" OR "simulation study") AND (personalized OR personalization OR "per-user" OR "user-specific") AND ("pooled model" OR "population model" OR "global model" OR "generic model")` | 7 | 7 / 0 / 0 |
| Q17 | OpenAlex | `("statistical power" OR "power analysis" OR "detection rate") AND (keystroke OR "typing" OR "keystroke dynamics") AND ("individual differences" OR "inter-individual" OR "between-person")` | 131 | 8 / 8 / 0 |
| Q18 | OpenAlex | `("predictive accuracy" OR "out-of-sample prediction" OR "forecast accuracy") AND ("person-specific" OR idiographic OR "individual-level") AND ("sample size" OR "time points" OR "number of observations" OR "time series length")` | not recorded (25 shown) | 25 / 2 / 0 |
| Q19 | OpenAlex | `("sample size planning" OR "power analysis") AND ("intensive longitudinal" OR "experience sampling" OR "ecological momentary") AND ("person-specific" OR idiographic OR "individual differences")` | 2 | 2 / 1 / 0 |

### Searches by assistant agents (A, B, C)

Three further sets of searches were run in parallel by language-model assistant agents, one for each angle: A,
power analysis and predictive accuracy for person-specific models; B, keystroke and behavioural records; C, studies
that could remove the claim (machine-learning personalization, connectome fingerprinting, experience sampling). The
queries and counts below are those the agents recorded. The agents' readings were not used as evidence: every
abstract cited in the manuscript was retrieved again verbatim from the OpenAlex, Semantic Scholar or arXiv API.

Set A (all OpenAlex; "titles read" is bounded by the number of results returned):

| # | Query (verbatim filter) | Count | Titles read | Abstracts read |
|---|---|---|---|---|
| A0 | `doi:` lookup of four known studies (Liu 2017, W2589321882; Mansueto et al. 2023, W4225594736; Zhang et al. 2025, W4416527165; Revol et al. 2024, W4396733461) | 4 | 4 | 4 |
| A1 | `cites:W4396733461\|W4416527165` (works citing Revol et al. 2024 or Zhang et al. 2025) | 23 | 11 | 0 |
| A2 | `cites:W2589321882` (works citing Liu 2017) | 55 | 18 | 0 |
| A3 | `cites:W4396733461\|W4416527165\|W2589321882\|W4225594736,title_and_abstract.search:prediction OR forecasting OR out-of-sample OR cross-validation` | 34 | 34 | 8 |
| A4 | `cites:W4225594736\|W2589321882,title_and_abstract.search:prediction OR forecasting OR predictive` | 45 | 45 | 0 (overlap with A3 already read) |
| A5 | `cites:W4396733461\|W4416527165,title_and_abstract.search:power OR sample size OR time points` | 10 | 10 | 1 |
| A6 | `cites:W3210745541\|W2799454215,title_and_abstract.search:person-specific OR idiographic OR individual` (works citing Lafit et al. 2022 or Bulteel et al. 2018) | 41 | 25 | 3 |
| A7 | `title_and_abstract.search:person-specific AND (sample size OR number of time points OR time series length) AND (predictive accuracy OR out-of-sample OR prediction error)` | 2,656 | 30 | 0 |
| A8 | `title_and_abstract.search:idiographic AND (individual differences) AND (power) AND (prediction)` | 3 | 3 | 0 |
| A9 | `title_and_abstract.search:person-specific AND multilevel AND predictive AND (time points) AND vector autoregressive` | 2 | 2 | 0 |
| A10 | `title_and_abstract.search:idiographic AND nomothetic AND prediction AND (amount of data) AND (time series)` | 0 | 0 | 0 |
| A11 | `title_and_abstract.search:(individual differences in dynamics) AND (power) AND (multilevel) AND (time points) AND (number of persons)` | 4 | 4 | 0 |
| A12 | `title_and_abstract.search:personalized AND (generic model) AND (mood OR affect) AND (prediction) AND (days of data)` | 2 | 2 | 0 |
| A13 | `title_and_abstract.search:dynamic structural equation modeling AND number of time points AND number of subjects AND simulation` | 19 | 15 | 1 |
| A14 | `title_and_abstract.search:personalized machine learning AND (per-user data) AND (impersonal OR general model) AND (digital phenotyping OR mobile sensing) AND (mood OR stress)` | 2 | 2 | 0 |
| A15 | `title_and_abstract.search:individual differences AND (random effects) AND (power) AND (intensive longitudinal) AND (time points per person)` | 7 | 7 | 0 |
| A16 | The reference list of Revol et al. (2024) (`referenced_works`, then `filter=openalex:`) | 74 | about 60 | 2 |

In A1 and A2 the remaining titles (12 and 37) were not read because the output was truncated. The reference list of
Zhang et al. (2025) (109 works) could not be retrieved (HTTP 400). OpenAlex does not accept `*`, so A3 to A16 use
unstemmed words.

Set B:

| # | Source | Query (verbatim) | Count | Titles read | Abstracts read |
|---|---|---|---|---|---|
| B1 | OpenAlex | `title_and_abstract.search:keystroke dynamics free text number of keystrokes` | 28 | 20 | 0 |
| B2 | OpenAlex | `doi:10.1016/j.ijhcs.2017.03.001\|10.1007/s00779-011-0415-z` (bibliographic lookup) | 2 | 2 | 0 (no abstract in the API) |
| B3 | Semantic Scholar | `/paper/DOI:10.1016/j.ijhcs.2017.03.001?fields=title,abstract,year` | 1 | 1 | 1 |
| B4 | Semantic Scholar | `/paper/DOI:10.1007/s00779-011-0415-z?fields=title,abstract,year` | 1 | 1 | 0 (no abstract) |
| B5 | OpenAlex | `title_and_abstract.search:(personalized OR user-specific OR "user-dependent") AND (keystroke OR typing OR smartphone OR touch) AND ("amount of training" OR "training data" OR "learning curve")` | not recorded (first part of the output read) | 9 | 0 |
| B6 | OpenAlex | `title_and_abstract.search:(keystroke OR typing OR "smartphone typing") AND (personalized OR "person-specific" OR "within-subject") AND (generalized OR "between-subject" OR "population" OR "generic")` | not recorded (first part of the output read) | 14 | 0 |

Set C (OpenAlex queries use `title_and_abstract.search`; arXiv queries use the export API):

| # | Source | Query (verbatim) | Count | Titles read | Abstracts read |
|---|---|---|---|---|---|
| C1 | OpenAlex | `connectome AND fingerprinting AND (scan duration OR scan length OR amount of data) AND prediction` | 4 | 4 | 0 |
| C2 | OpenAlex | `functional connectivity fingerprinting scan duration` | 14 | about 7 | 0 |
| C3 | OpenAlex | `individual differences prediction scan time reliability fMRI sample size brain-wide association` | 3 | 3 | 0 |
| C4 | OpenAlex | `cites:W3172352075` (works citing Finn and Rosenberg 2021) | 90 | about 80 | about 8 |
| C5 | OpenAlex | `scan time fMRI prediction accuracy individual differences` | 24 | 12 | 0 |
| C6 | OpenAlex | `longer fMRI scans improve behavioral prediction` | 17 | 12 | 0 |
| C7 | OpenAlex | `scan duration identification accuracy functional connectivity` | 15 | 12 | 0 |
| C8 | OpenAlex | `fingerprinting behavioral prediction amount of data` | 27 | 12 | 0 |
| C9 | OpenAlex | five title lookups (Ooi et al., Marek et al., Gordon et al. and two others) | 2 / 27 / 26 / 0 / 0 | 6 each | 6 each |
| C10 | OpenAlex | `cites:W4412479018` (works citing Ooi et al. 2025) | 128 | 40 | 0 |
| C11 | OpenAlex | `personalization gain` | 26,695 | 8 | 8 |
| C12 | OpenAlex | `does personalization help per-user data` | 176 | 8 | 8 |
| C13 | OpenAlex | `idiographic prediction sample size` | 4 | 4 | 4 |
| C14 | OpenAlex | `person-specific versus pooled prediction accuracy ecological momentary assessment` | 1 | 1 | 1 |
| C15 | OpenAlex | `keystroke dynamics identification and prediction per-user data amount` | 0 | 0 | 0 |
| C16 | OpenAlex | `personalized federated learning local data size benefit` | 17 | 8 | 0 |
| C17 | OpenAlex | `individual differences reliability and prediction simulation number of timepoints per person` | 0 | 0 | 0 |
| C18 | arXiv | `abs:"personalization gain"` | 33 | 10 | 10 |
| C19 | arXiv | `abs:"benefit of personalization" AND abs:"data"` | 17 | 10 | 10 |
| C20 | arXiv | eight further queries of quoted phrases joined by AND (not recorded individually) | 0 each | 0 | 0 |
| C21 | Semantic Scholar | two queries | not retrieved (HTTP 429) | 0 | 0 |
| C22 | Google Scholar | one query | not retrieved (human verification page) | 0 | 0 |

### Recorded searches (Google Scholar, in a browser, relevance order)

| # | Query (verbatim) | Count | Titles read | Abstracts read |
|---|---|---|---|---|
| G1 | `"power analysis" "predictive accuracy" person-specific pooled model identification` | about 44 | 10 | 0 |
| G2 | `keystroke "per-user" OR "user-specific" model "amount of data" identification personalization gain` | about 2,760 | 10 | 0 |
| G3 | `"identifiability" "personalization" simulation "statistical power" "false positive" individual differences` | about 37 | 10 | 0 |
| G4 | `fingerprinting "behavioral prediction" "scan duration" identification accuracy simulation` | about 49 | 10 | 0 |
| G5 | `"person-specific" "pooled" "number of time points" "statistical power" "predictive accuracy" simulation` | 4 | 4 | 0 |

The reproducibility package of Adam (2026) (`The_Individuality_Gap_Reproducibility_17aug.zip`, Zenodo; the MD5 matched
the value given by Zenodo) was also read: its simulations compute expected gains and uniqueness rates for a normal
model with person means, contain no hypothesis test, permutation or p value, and vary the series length only without a
difference between people.

## Round 3 (2026-12-16 and 2026-12-19): update of Q1 to Q19 and G1 to G5

Before submission, every recorded query of rounds 1 and 2 (Q1 to Q19 and G1 to G5) was run again, restricted to works added since the
first search (2026-11-30). OpenAlex queries added `from_publication_date:2026-11-30` to the filter; arXiv queries added
`AND submittedDate:[202611300000 TO 202612312359]`; Google Scholar queries were sorted by date (articles added in the
last year, all types), and the results added on or after 2026-11-30 were counted. All titles of these new results were
read, and abstracts were read where the title could bear on question (a), (b) or (c). Q1, Q2, Q9 to Q14 and G1 to G5
were run on 2026-12-16; OpenAlex Q3 to Q8 and Q15 to Q19 were run on 2026-12-19, after the daily request limit of the
free OpenAlex service had been reached on 2026-12-16.

| # | Source | Count on the day of the run (all dates) | New since 2026-11-30 | Titles read / abstracts read |
|---|---|---|---|---|
| Q1 | OpenAlex | 82 | 0 | 0 / 0 |
| Q2 | OpenAlex | 141 | 0 | 0 / 0 |
| Q3 | OpenAlex | 66 | 1 | 1 / 0 |
| Q4 | OpenAlex | 240 | 1 | 1 / 0 |
| Q5 | OpenAlex | 530 | 4 | 4 / 0 |
| Q6 | OpenAlex | 69 | 3 | 3 / 2 |
| Q7 | OpenAlex | 12 | 0 | 0 / 0 |
| Q8 | OpenAlex | 115 | 0 | 0 / 0 |
| Q9 | arXiv | 15 | 0 | 0 / 0 |
| Q10 | arXiv | 875 | 12 | 12 / 3 |
| Q11 | arXiv | 565 | 4 | 4 / 1 |
| Q12 | arXiv | 122 | 0 | 0 / 0 |
| Q13 | arXiv | 4 | 0 | 0 / 0 |
| Q14 | arXiv | 2,197 | 28 | 28 / 5 |
| Q15 | OpenAlex | 3,136 | 78 | 78 / 4 |
| Q16 | OpenAlex | 7 | 0 | 0 / 0 |
| Q17 | OpenAlex | 130 | 1 | 1 / 0 |
| Q18 | OpenAlex | 34 | 0 | 0 / 0 |
| Q19 | OpenAlex | 2 | 0 | 0 / 0 |
| G1 | Google Scholar | about 44 | 0 | 0 / 0 |
| G2 | Google Scholar | about 2,760 | 1 | 1 / 0 |
| G3 | Google Scholar | about 37 | 1 | 1 / 0 |
| G4 | Google Scholar | about 49 | 0 | 0 / 0 |
| G5 | Google Scholar | 4 | 0 | 0 / 0 |

The new arXiv results of Q10, Q11 and Q14 overlap (33 distinct records in all). Five abstracts were read (arXiv
2612.00115, 2612.03187, 2612.04306, 2612.06753 and 2612.21787). The closest, arXiv 2612.00115, reports that individual
calibration ratings improve the prediction of an individual's fear ratings, with gains from 5 to 10 ratings; it
measures neither the identification of individuals nor the detection rate of a test. The two new Google Scholar
results were outside the topic by their titles.

The new OpenAlex results of Q3 and Q4 are the same record (a study of biases in musical taste profiles written by
language models). Q15 returned 78 new records, mostly from statistics, medicine and mathematics; one of them, a reliability
audit for small-sample predictive systems (Expert Systems with Applications), has no abstract in OpenAlex and was judged
outside the topic by its title. Six abstracts were read: two for Q6 (doi:10.1016/j.jad.2026.122799, a multilevel
analysis of suicidal ideation in ecological momentary assessment data; doi:10.1002/alz71967_009347, day-to-day memory
fluctuations in mild cognitive impairment) and four for Q15 (doi:10.64898/2026.11.28.769900, functional connectome
fingerprinting across six years of adolescence; doi:10.64898/2026.11.27.769739, the number of epigenetic age tests needed
to separate an intervention effect from noise in cohorts and individuals; doi:10.15126/thesis.902352, sleep dynamics
from activity tracking; doi:10.5281/zenodo.25016533, population identifiability in tomography). The closest,
the connectome study, measures the identification of individuals across visits but neither the predictive gain of
per-person models nor the detection rate of a test. No new result bears on the claim.
