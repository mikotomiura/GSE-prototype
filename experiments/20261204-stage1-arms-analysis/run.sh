#!/usr/bin/env bash
# 段 1 の節 K（腕のくじと 2 つの比べ）と節 R（鏡）の解析（事前登録の草案 S1-K2〜K6・S1-R2・R3）。
#
#   bash run.sh                 自己検査（合成のデータだけ・A 部品・B 検定・C 本物の gse-replay で端から端まで）
#   QUICK=1 bash run.sh         自己検査を少ない回数で
#   CONFIG=... RECORDS_DIR=... bash run.sh records
#                               本人・確認の参加者の段 1 の記録で回す。集計だけを results/records/ に置く
#
# ⚠️ CONFIG は config.template.json を写して空欄（§6）を埋めたもの。既定値は持たない（空欄なら止まる）。
# ⚠️ RECORDS_DIR には 1 人の記録だけを置く（推論は 1 人ごと・2 人分の o1_install_id があれば analysis.py が止まる）。
# ⚠️ 記録・打鍵の時刻列を repo に置かない。results/records/ には集計（ファイル名を含まない）だけを置く。
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
EXP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SC="$EXP_DIR/scripts"
PY="${PYTHON:-$(command -v python3 || command -v python)}"
: "${PY:?python が見つかりません}"
export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$HOME/.cache/gse-target}"

(cd "$REPO_ROOT/src-tauri" && cargo build -q --release --bin gse-replay)
REPLAY="$CARGO_TARGET_DIR/release/gse-replay"

if [ "${1:-selftest}" = selftest ]; then
  Q=()
  [ -n "${QUICK:-}" ] && Q=(--quick)
  "$PY" -I "$SC/selftest.py" --replay-bin "$REPLAY" ${Q[@]+"${Q[@]}"}
  exit $?
fi

if [ "$1" != records ]; then
  echo "使い方: bash run.sh [selftest|records]" >&2
  exit 2
fi

: "${CONFIG:?CONFIG（空欄を埋めた設定）}"
: "${RECORDS_DIR:?RECORDS_DIR（段 1 の記録の場所・書き込み中の記録を含めない）}"

# 段 1 の記録だけ（先頭の meta の s1_mode で絞る）を選ぶ。ファイル名は端末にも結果にも出さない
RUNW="$(mktemp -d "${TMPDIR:-/tmp}/s1-arms-analysis.XXXXXX")"
trap 'rm -rf "$RUNW"' EXIT
chmod 700 "$RUNW"
"$PY" -I - "$RECORDS_DIR" > "$RUNW/list.txt" <<'PYEOF'
import json, sys
from pathlib import Path
excluded = 0
for p in sorted(Path(sys.argv[1]).glob("*.ndjson")):
    with open(p, encoding="utf-8", errors="replace") as fh:
        first = fh.readline()
    try:
        meta = json.loads(first)
    except json.JSONDecodeError:
        continue
    if meta.get("type") == "meta" and meta.get("s1_mode"):
        # 時計の確かめの走行など、session_start が 2020〜2100 年の外の記録は除く（gse-replay の範囲と同じ・
        # 鏡の机上の版 3 の追記と同じ規則）。数だけを端末に出す
        if not 1_577_836_800_000 <= int(meta.get("session_start", 0)) <= 4_102_444_800_000:
            excluded += 1
            continue
        print(p)
print(f"session_start が範囲の外で除いた段 1 の記録: {excluded} 本", file=sys.stderr)
PYEOF
N="$(wc -l < "$RUNW/list.txt" | tr -d ' ')"
[ "$N" -gt 0 ] || { echo "段 1 の記録が無い" >&2; exit 3; }
echo "段 1 の記録: $N 本"

# Step 0: capabilities の機械判定（ADR-013 Migration 4）。読む行種のうち、旧い記録にもあるもの
mkdir -p "$RUNW/rec"
while IFS= read -r f; do ln -s "$f" "$RUNW/rec/"; done < "$RUNW/list.txt"
OUT="$EXP_DIR/results/records"
mkdir -p "$OUT"
RUN_ID="$(date -u +%Y%m%dT%H%M%SZ)_$$"
PYTHONUTF8=1 "$PY" -I "$REPO_ROOT/scripts/capabilities_gate.py" "$RUNW/rec" --require key --require feat \
  --json > "$RUNW/caps.json"
mv "$RUNW/caps.json" "$OUT/capabilities_${RUN_ID}.json"

# Step 1・2: 解析（腕の行があれば、無作為化検定のために gse-replay --arm-seed を呼ぶ）
# ★ macOS の bash 3.2 には mapfile が無い。行ごとに読む（パスの空白で割らない）
FILES=()
while IFS= read -r f; do FILES+=("$f"); done < "$RUNW/list.txt"
"$PY" -I "$SC/analysis.py" --config "$CONFIG" --seed-file "$EXP_DIR/SEED" --replay-bin "$REPLAY" \
  --out "$OUT/k_r_${RUN_ID}.json" "${FILES[@]}"
git -C "$REPO_ROOT" rev-parse HEAD > "$OUT/commit_${RUN_ID}.txt"
echo "集計: results/records/k_r_${RUN_ID}.json"
