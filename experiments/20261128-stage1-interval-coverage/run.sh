#!/usr/bin/env bash
# 1 コマンドで再現する: bash run.sh
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
PY="${PYTHON:-$HOME/gse-venvs/handmark-desk/bin/python}"
"$PY" -I scripts/coverage.py --selftest
"$PY" -I scripts/coverage.py "$(cat SEED)" results 300 8 > results/run.log
