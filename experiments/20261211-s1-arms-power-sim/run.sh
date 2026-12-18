#!/usr/bin/env bash
# 段 1 の節 K の見込みの模擬（conditions.md）。
#   bash run.sh selftest      台本の自己検査（合成のデータだけ・記録を読まない）
#   bash run.sh time          合成の窓の元で 1 回の解析の秒数を測る
#   RECORDS_DIR=~/Documents/GSE-sessions NDAY_JSON=<1 日の機会の数の配列の JSON のファイルのパス> bash run.sh records
# 窓の元は ~/.cache/gse-s1-power/pool.json（0600・コミットしない）。results/ には集計だけを置く。
set -euo pipefail
EXP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODE="${1:-selftest}"
python3 -I "$EXP_DIR/scripts/power_sim.py" --selftest
case "$MODE" in
  selftest) ;;
  time) python3 -I "$EXP_DIR/scripts/power_sim.py" --time ;;
  records)
    grep -q '<!-- conditions: fixed v2 -->' "$EXP_DIR/conditions.md" || { echo "conditions.md が固定されていない" >&2; exit 1; }
    : "${RECORDS_DIR:?RECORDS_DIR を渡す}"
    : "${NDAY_JSON:?NDAY_JSON を渡す}"
    test -f "$NDAY_JSON" || { echo "NDAY_JSON はファイルのパス" >&2; exit 1; }
    mkdir -p "$EXP_DIR/results"
    CACHE="$HOME/.cache/gse-s1-power"
    mkdir -p "$CACHE" && chmod 700 "$CACHE"
    python3 -I "$EXP_DIR/scripts/power_sim.py" --extract "$RECORDS_DIR" "$CACHE/pool.json"
    python3 -I "$EXP_DIR/scripts/power_sim.py" --run "$CACHE/pool.json" "$NDAY_JSON" "$EXP_DIR/results/summary-v2.json"
    echo "wrote results/summary-v2.json"
    ;;
  *) echo "unknown mode: $MODE" >&2; exit 2 ;;
esac
