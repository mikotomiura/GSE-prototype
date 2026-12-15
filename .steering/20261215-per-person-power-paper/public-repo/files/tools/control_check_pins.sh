#!/usr/bin/env bash
# Positive controls for tools/check_pins.py: on a copy of the committed files, change one byte of a file that a
# pinned*.py fixes, change a script recorded in a provenance file or in an output of the post hoc computation, delete
# a recorded script, change the frozen conditions, and change an early sentence of the released conditions; each must
# make the check exit 1 with the expected FAIL line, also when the environment variable that would let a pinned module
# only report is set. The clean copy must exit 0.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"; ROOT="$(cd "$HERE/.." && pwd -P)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
git -C "$ROOT" archive --format=tar HEAD | (mkdir -p "$TMP/clean" && tar -x -C "$TMP/clean")
S1=experiments/20261130-per-person-power-stage1
fail=0
run() {  # <label> <dir> <want exit> <pattern or ->
  local out rc
  set +e; out="$(python3 -I -B "$2/tools/check_pins.py" 2>&1)"; rc=$?; set -e
  if [ "$rc" != "$3" ]; then echo "FAIL $1 (exit $rc, expected $3)"; fail=1; return; fi
  if [ "$4" != "-" ] && ! printf '%s\n' "$out" | grep -q -- "$4"; then echo "FAIL $1 (no line matching: $4)"; fail=1; return; fi
  echo "ok   $1 (exit $rc)"
}
flip() { python3 -I -c 'import sys; p=sys.argv[1]; b=open(p,"rb").read(); open(p,"wb").write(b+b"\n# x\n")' "$1"; }
fresh() { rm -rf "$TMP/p"; cp -R "$TMP/clean" "$TMP/p"; }
run "clean copy" "$TMP/clean" 0 "failures 0"
fresh; flip "$TMP/p/experiments/20261112-sensitivity-ten-seeds/scripts/ten.py"
run "pinned file changed" "$TMP/p" 1 "FAIL import $S1/scripts/pinned7.py"
fresh; flip "$TMP/p/$S1/scripts/summarize.py"
run "recorded script changed" "$TMP/p" 1 "FAIL $S1/results/.*provenance.*records"
fresh; flip "$TMP/p/analysis/posthoc/attainable-gain/attain.py"
run "post hoc script changed" "$TMP/p" 1 "FAIL analysis/posthoc/attainable-gain/out_P.json records"
fresh; rm "$TMP/p/$S1/scripts/count_holdout.py"
run "recorded script missing" "$TMP/p" 1 "count_holdout.py: no file of this name in the release"
fresh; flip "$TMP/p/preregistration/conditions-frozen-2026-11-30.md"
run "frozen conditions changed" "$TMP/p" 1 "FAIL the frozen conditions do not have the SHA-256"
fresh; python3 -I -c 'import sys; p=sys.argv[1]; b=open(p,"rb").read(); i=b.index(b"\n")+1; open(p,"wb").write(b[:i]+b"x"+b[i:])' "$TMP/p/$S1/conditions.md"
run "early sentence of the released conditions changed" "$TMP/p" 1 "FAIL the released conditions.md does not begin with the frozen conditions"
fresh; flip "$TMP/p/experiments/20261104-timeseries-tau-extend/scripts/ml.py"
PIN_REPORT_ONLY=1 run "pinned file changed, report-only variable set" "$TMP/p" 1 "FAIL import experiments/20261110-per-person-sensitivity/scripts/pinned.py"
exit "$fail"
