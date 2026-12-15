#!/usr/bin/env bash
# Positive controls for tools/check_pins.py: on a copy of the committed files, change one byte of a file that a
# pinned*.py fixes, change a script recorded in a provenance file or in an output of the post hoc computation, delete
# a recorded script, change the frozen conditions or the frozen run.sh, change an early sentence of the released
# conditions, record a main computation under conditions older than the freeze, and keep an unchanged copy of a changed
# script elsewhere; each must make the check exit 1 with the expected FAIL line. The clean copy must exit 0.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"; ROOT="$(cd "$HERE/.." && pwd -P)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
# a plain copy of the release: in a git checkout the committed files, otherwise (an unpacked archive) the files as they
# are, without __pycache__
if git -C "$ROOT" rev-parse --verify -q HEAD >/dev/null 2>&1 && \
   [ "$(cd "$(git -C "$ROOT" rev-parse --show-toplevel)" && pwd -P)" = "$ROOT" ]; then
  git -C "$ROOT" archive --format=tar HEAD | (mkdir -p "$TMP/clean" && tar -x -C "$TMP/clean")
else
  mkdir -p "$TMP/clean"
  (cd "$ROOT" && tar -cf - --exclude=.git --exclude=__pycache__ .) | tar -x -C "$TMP/clean"
fi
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
fresh; flip "$TMP/p/preregistration/run-frozen-2026-11-30.sh"
run "frozen run.sh changed" "$TMP/p" 1 "records preregistration/run-frozen-2026-11-30.sh, which differs at that path"
# a copy of the original next to a changed script must not satisfy the check of exact paths
fresh; cp "$TMP/p/$S1/scripts/summarize.py" "$TMP/p/analysis/summarize.py"; flip "$TMP/p/$S1/scripts/summarize.py"
run "changed script with an unchanged copy elsewhere" "$TMP/p" 1 "records $S1/scripts/summarize.py, which differs at that path"
fresh; flip "$TMP/p/preregistration/conditions-frozen-2026-11-30.md"
run "frozen conditions changed" "$TMP/p" 1 "FAIL the frozen conditions do not have the SHA-256"
fresh; python3 -I -c 'import sys; p=sys.argv[1]; b=open(p,"rb").read(); i=b.index(b"\n")+1; open(p,"wb").write(b[:i]+b"x"+b[i:])' "$TMP/p/$S1/conditions.md"
run "early sentence of the released conditions changed" "$TMP/p" 1 "FAIL the released conditions.md does not begin with the frozen conditions"
fresh; flip "$TMP/p/experiments/20261104-timeseries-tau-extend/scripts/ml.py"
run "file pinned by a reused module changed" "$TMP/p" 1 "FAIL import experiments/20261110-per-person-sensitivity/scripts/pinned.py"
# a computation after the freeze recorded under a version of the conditions before the freeze
fresh; python3 -I -c '
import hashlib, json, sys
root = sys.argv[1]
c = open(root + "/preregistration/conditions-frozen-2026-11-30.md", "rb").read()
early = c[:c.index(b"\n") + 1]
p = root + "/experiments/20261130-per-person-power-stage1/results/p/provenance_run.json"
d = json.load(open(p, encoding="utf-8")); d["conditions"] = hashlib.sha256(early).hexdigest()
json.dump(d, open(p, "w", encoding="utf-8"), indent=1)' "$TMP/p"
run "main computation under conditions before the freeze" "$TMP/p" 1 "provenance_run.json ran under a version of the conditions before the freeze"
exit "$fail"
