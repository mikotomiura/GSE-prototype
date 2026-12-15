<p align="center"><b>English</b> | <a href="README.ja.md">日本語</a></p>

# How much record does each of two tests need?

Code, preregistration and aggregate results of a preregistered simulation study that compares two tests of
differences between writers on keystroke records, on the same simulated panels:

- an **identification test**, which asks whether a writer's earlier and later records are closer to each other than
  to other writers' records (a permutation test on shrunk transition tables of keystroke symbols), and
- a **prediction test**, which asks whether a per-writer sequence model beats a shared model on the writer's later
  record (the per-writer gain over a strong shared model chosen on other writers, under a fixed detection rule).

Differences between writers were planted in the key presses of synthetic sessions (base P, a parametric generator) and
of real sessions with shuffled writer labels (base R, from the public CoAuthor dataset), varying the record length per
writer (5, 15, 50 and 110 sessions, about 1 to 20 hours), the size of the planted difference and, on base R, its kind
(three keystroke facets and four temporal structures). The repository accompanies the manuscript *How much record does
each of two tests need? Telling writers apart and detecting per-writer predictive gain in a preregistered simulation
of keystroke records* (Mikoto Miura), whose sources are in `paper/`.

The study does not estimate real differences between writers: it maps where each test, under its rule, detects a
planted difference of a given size. The data of the CoAuthor dataset and any value of an individual real writer are
not included.

## Contents

| Path | What it holds |
|---|---|
| `preregistration/` | The frozen conditions (Japanese, unchanged bytes), an English translation, and how to check them against the provenance records ([README](preregistration/README.md)) |
| `experiments/20261130-per-person-power-stage1/` | The frozen code (`scripts/`, `run.sh`, `SEED`), the conditions as extended by addendum 1 (`conditions.md`), the run record (`notes.md`, Japanese) and the results (`results/`): replicate-level aggregates of base P and base R, calibrations, gates, mutation tests and provenance |
| `experiments/20261104-timeseries-tau-extend/`, `20261110-per-person-sensitivity/`, `20261112-sensitivity-ten-seeds/`, `20261126-per-person-weight-eye-v2/` | The code of the two tests and of the generator from earlier studies, loaded unchanged by `scripts/pinned7.py`, which stops if the SHA-256 of any loaded file differs from the value fixed in the conditions |
| `papers/per-person-learning/kit/symbols/` | The symbolization kit that turns key presses into one symbol per second (kept at the path that `pinned7.py` fixes) |
| `analysis/posthoc/attainable-gain/` | The post hoc computation of the gain that a shrunk per-writer chain could attain at each record length: the plan committed before it was run (`plan.md`, Japanese), the code, the outputs for both bases and the classification of the cells |
| `analysis/posthoc/tables/` | The scripts that write the supplement's tables from the frozen aggregates, and the post hoc readings and boundary marks |
| `paper/` | The LaTeX sources of the manuscript and its supplement ([BUILD.md](paper/BUILD.md)) |
| `docs/search-record.md` | The full record of the literature searches summarized in Supplement S1 (every query, source, date, count and the numbers of titles and abstracts read) |
| `tools/` | The checks of this release (`verify.sh` runs them all) |
| `source-commits.tsv`, `source.tsv` | For each file, the commits of the author's development repository in which it was first and last committed |

The code and the records were written in Japanese and are released unchanged, because each computation fixes the
SHA-256 of the files it reads and records them in its provenance; the English documents are this README, the
translation of the conditions and the manuscript.

## Checking the release

```
bash tools/verify.sh
```

needs Python 3 with NumPy and SciPy, and git. It runs the self-test and the conformance check of the kit, checks that
every SHA-256 recorded by the computations and by the pinned modules matches a released file, checks the
preregistration against the provenance records, rebuilds the supplement's tables and the post hoc classification from
the released aggregates and compares them byte for byte, checks that the release holds no raw data, identifiers of
real writers, secrets or local paths, and runs positive controls for the checks. With the path of a directory that
holds the CoAuthor archive (layout below), it also checks the per-record hashes of the kit against the data.

## Running the study

The computations ran with Python 3.11.9 and NumPy 2.4.6 (base P, on 16 processes) and NumPy 2.4.4 (base R, on 32
processes) on Windows; the provenance files record the machine, the versions and the commit of each stage. `run.sh`
records the git commit of the repository, so run it inside a git checkout (for the archive, `git init`, add and commit
the files first).

```
bash experiments/20261130-per-person-power-stage1/run.sh selftest      # gates and mutation tests (synthetic only)
bash experiments/20261130-per-person-power-stage1/run.sh calibrate-p   # base P: calibration of the size axis
bash experiments/20261130-per-person-power-stage1/run.sh pnull         # base P: null gate of the identification test
bash experiments/20261130-per-person-power-stage1/run.sh plan-p        # base P: all replicates
```

Base P is built from the parametric generator and the seed alone, so it can be rebuilt exactly. Base R reads the
CoAuthor archive and its metadata (Lee, Liang and Yang, 2022), which are public and are not redistributed here;
`run.sh` expects them under `$DATA_DIR/coauthor/raw/` (`coauthor.zip`, `metadata_creative.csv`,
`metadata_argumentative.csv`) and checks their SHA-256 before use. Base R also needs the list of writers held out for
later studies, which is not released; without it the pool of sessions of base R cannot be rebuilt exactly. The
outputs of base R are written outside the repository, and only their aggregates were copied into `results/`.

## Changes made for this release

All files are copied byte for byte from the author's development repository, except two:

- `analysis/posthoc/attainable-gain/out_R.json`: the session counts of each of the 20 real calibration writers of
  base R (`n_long_sessions`, `n_eval_sessions`) are replaced by their number, median and total. No other value is
  changed, and `classify.py` does not read them.
- `experiments/20261130-per-person-power-stage1/notes.md`: one local folder path on a computing machine, which
  contained a user name, is replaced by `<local folder>`.

The post hoc scripts and the manuscript sources were moved to the paths above; `attain.py` reads the frozen scripts
from three directories above itself, so it sits three levels deep.

## Citation and licence

Please cite the manuscript and this archive (`CITATION.cff`). The code is licensed under the MIT License or the Apache
License 2.0, at your option; the records, results and documents are licensed under CC BY 4.0 (`LICENSE-docs` lists
which file falls under which). The code of the two tests and the symbolization kit were first released with
Miura (2026), *Per-person sequence models of keystroke behaviour: Code and aggregated results*,
https://doi.org/10.5281/zenodo.24817852.
