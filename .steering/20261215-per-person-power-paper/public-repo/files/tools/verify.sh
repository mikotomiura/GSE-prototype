#!/usr/bin/env bash
# Run every check of the release.
# Usage: tools/verify.sh [DATA_DIR]
#   DATA_DIR (held by the author, or by a reader who downloaded the public data to the layout in the README) adds the
#   per-record hash check of the kit against the CoAuthor archive and, if the holdout list is there, the search for it.
# Needs: python3 with NumPy and SciPy, git. Exit code 0 only if every check passes.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"; cd "$ROOT"
export PYTHONDONTWRITEBYTECODE=1
KIT=papers/per-person-learning/kit/symbols
S1=experiments/20261130-per-person-power-stage1
GAIN=analysis/posthoc/attainable-gain
fail=0
step() { echo "== $1"; shift; if "$@"; then :; else echo "FAILED: $*"; fail=1; fi; }
regen() {  # the conformance inputs are the synthetic cases of seed 20261107
  local t rc; t="$(mktemp -d)"
  python3 -I -B "$KIT/conformance/generate_inputs.py" 20261107 300 "$t/inputs.json" >/dev/null
  python3 -I -B -c 'import gzip,json,sys; a=json.load(open(sys.argv[1])); b=json.load(gzip.open(sys.argv[2],"rt"))
sys.exit(0 if a == b else "conformance inputs differ from the seed")' "$t/inputs.json" "$KIT/conformance/data/inputs.json.gz"
  rc=$?; rm -rf "$t"; return $rc
}
tables() {  # the supplement's generated tables are rebuilt from the released aggregates and compared byte for byte
  local t rc=0; t="$(mktemp -d)"
  python3 -I -B analysis/posthoc/tables/make_tables.py "$S1/results/summary.json" "$t/s-tables.tex"
  python3 -I -B analysis/posthoc/tables/posthoc.py "$S1/results" "$t/s-posthoc.tex" >/dev/null
  python3 -I -B "$GAIN/classify.py" "$S1/results/summary.json" "$t/s-attain.tex" "$GAIN/out_P.json" "$GAIN/out_R.json" \
    > "$t/classify-out.txt"
  for f in s-tables.tex s-posthoc.tex s-attain.tex; do
    cmp -s "$t/$f" "paper/generated/$f" || { echo "paper/generated/$f differs from the rebuilt table"; rc=1; }
  done
  cmp -s "$t/classify-out.txt" "$GAIN/classify-out.txt" || { echo "$GAIN/classify-out.txt differs from the rebuilt output"; rc=1; }
  rm -rf "$t"; return $rc
}
step "kit: self-test and conformance (300 synthetic cases)" python3 -I -B "$KIT/selftest.py"
step "kit: conformance inputs regenerated from the seed" regen
step "SHA-256 records and the preregistration close inside the release" python3 -I -B tools/check_pins.py
step "SHA-256 records, positive controls" bash tools/control_check_pins.sh
step "supplement tables and post hoc classification rebuilt from the aggregates" tables
if [ -n "${1:-}" ]; then
  step "kit: per-record hashes, CoAuthor" python3 -I -B "$KIT/hashes/hashes.py" check coauthor "$1/coauthor/raw/coauthor.zip" "$KIT/hashes/coauthor_sha256.csv"
fi
priv=(); [ -n "${1:-}" ] && [ -f "$1/landscape/holdout.json" ] && priv=(--private "$1")
[ "${#priv[@]}" -gt 0 ] || echo "note: holdout list not given; the release check runs without it (author only)"
step "release check" python3 -I -B tools/check_release.py "${priv[@]+"${priv[@]}"}"
step "release check, positive controls" bash tools/control_check_release.sh ${priv[1]:+"${priv[1]}"}
if [ "$fail" -eq 0 ]; then echo "all checks passed"; else echo "some checks failed"; fi
exit "$fail"
