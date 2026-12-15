# Preregistration

The question, the generators, the two tests, the number of replicates, the detection rules and the readings of the
study were written in Japanese in `experiments/20261130-per-person-power-stage1/conditions.md`, committed to the
author's version-controlled development repository before any replicate of the main computation was run, and frozen.
The conditions were only ever extended at the end of the file; no earlier sentence was changed.

| Version | Commit (development repository) | Commit time | SHA-256 of the file | In this release |
|---|---|---|---|---|
| Frozen conditions | `0ed30750eb27e056c94d47d4731754687ec036b5` | 2026-11-30 13:41:19 +0900 | `9ec43d1a6585e1b84e6be9ea3bbd0dc8f2a03a0e6fea831ac644c9bdf8bc85cb` | `conditions-frozen-2026-11-30.md` (unchanged bytes) |
| Addendum 1 (version 2): the computing budget of base R | `3d8030a4726ae0e0a949c2e19dadfbebfdd8646d` | 2026-12-09 15:31:05 +0900 | `3b5ad610973f8051ef55ccbd0518af5d14440806d1cb54258a084fc9ff1d797c` | `experiments/20261130-per-person-power-stage1/conditions.md` (unchanged bytes) |

Addendum 1 was written before the main computation of base R was completed and before any of its replicate values
was read; it removed the budget cap and the cuts for base R so that the base could be completed (the deviation
reported in Supplement S5 of the manuscript). The self-test and the mutation tests ran before the freeze under the
version just before the freezing commit, which lacks only the last disclosure section; the freezing commit appended
that section.

The frozen code was committed with the conditions. Addendum 1 also added the stage `plan-r-v2` to `run.sh`; the
stages run before it (the self-test, base P, and the calibration and null gate of base R) recorded the frozen `run.sh`,
which is released unchanged as `run-frozen-2026-11-30.sh` (commit `0ed30750`). No script that existed under
`scripts/` at the freeze changed afterwards; two runners of base R were added, `run_plan_r_v2.py` with addendum 1 and
`run_plan_r_v2_tail.py` on 11 December 2026 (a second runner that works through the same plan from its end), and both
call the frozen code.

`conditions.en.md` is an English translation of the released version. The Japanese text is authoritative; where the
two differ, the Japanese text governs.

## How to check

`tools/check_pins.py` (run by `tools/verify.sh`) checks that `conditions-frozen-2026-11-30.md` has the SHA-256 above,
that it is a byte prefix of the released `conditions.md`, and that every SHA-256 of the conditions recorded in the
provenance files of the computations (`experiments/20261130-per-person-power-stage1/results/**/provenance*.json`) is
that of the released file or of one of its earlier versions. A commit time in git is set by the committer and is not
an independent timestamp; the order of the records is supported by the provenance files, which record, for each
stage, the commit, the SHA-256 of the conditions and of the code, and the run identifier.
