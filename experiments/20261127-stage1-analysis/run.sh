#!/usr/bin/env bash
# 段 1 の確認の解析（事前登録 docs/preregistration-stage1.md・conditions.md）。
#
#   bash run.sh selftest                 合成の記録の自己検査と変異（既定）
#   CONFIG=... STAGE=a OUT=... bash run.sh stage
#   CONFIG=... STAGE=b OUT=... STAGE_A=... bash run.sh stage
#   CONFIG=... STAGE=c OUT=... STAGE_A=... STAGE_B=... bash run.sh stage
#                                        S1-G1 の 3 段。b と c は前の段の結果がコミット済みでないと止まる
set -euo pipefail
EXP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SC="$EXP_DIR/scripts"
PY="${PYTHON:-$HOME/gse-venvs/handmark-desk/bin/python}"
MODE="${1:-selftest}"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
"$PY" -I -c 'import numpy, sys; sys.exit(0 if numpy.__version__ == "2.5.2" else 1)' \
  || { echo "numpy 2.5.2 の venv が要る: PYTHON=$PY" >&2; exit 2; }
case "$MODE" in
  selftest)
    "$PY" -I "$SC/selftest.py"
    "$PY" -I "$SC/check_mutations.py"
    ;;
  stage)
    : "${CONFIG:?CONFIG}" "${STAGE:?STAGE（a・b・c）}" "${OUT:?OUT}"
    grep -q '^<!-- conditions: fixed -->$' "$EXP_DIR/conditions.md" \
      || { echo "conditions.md に固定の印が無い（記録で回す前に固定してコミットする）" >&2; exit 3; }
    "$PY" -I "$SC/selftest.py" >/dev/null
    ARGS=(--config "$CONFIG" --stage "$STAGE" --out "$OUT")
    [ -n "${STAGE_A:-}" ] && ARGS+=(--stage-a "$STAGE_A")
    [ -n "${STAGE_B:-}" ] && ARGS+=(--stage-b "$STAGE_B")
    "$PY" -I "$SC/analyze.py" "${ARGS[@]}"
    ;;
  *) echo "使い方: bash run.sh [selftest|stage]" >&2; exit 2 ;;
esac
