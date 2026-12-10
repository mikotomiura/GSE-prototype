#!/usr/bin/env bash
# 段 1 の §6 の B の行の材料（conditions.md）。
#   bash run.sh selftest                     台本の自己検査（記録を使わない）
#   RECORDS_DIR=~/Documents/GSE-sessions bash run.sh records
# results/ には集計だけを置く（ファイル名・日付・時刻を入れない・conditions.md G7）。
set -euo pipefail
EXP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODE="${1:-selftest}"
python3 -I "$EXP_DIR/scripts/gap_dist.py" --selftest
if [ "$MODE" = "records" ]; then
  grep -q '<!-- conditions: fixed -->' "$EXP_DIR/conditions.md"
  : "${RECORDS_DIR:?RECORDS_DIR を渡す}"
  python3 -I "$EXP_DIR/scripts/gap_dist.py" "$RECORDS_DIR" "$EXP_DIR/results/summary.json"
  echo "wrote results/summary.json"
fi
