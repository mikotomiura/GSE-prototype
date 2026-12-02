#!/usr/bin/env bash
# 鏡の机上の道具（ADR-060 D6・conditions.md）。公開データだけ（本人の記録は使わない）。
#
#   bash run.sh            段の境 → 区間 → 刺激 → 集計（M1〜M6）
#   CHECK_LEVELS=1 bash run.sh   段の境を生成し直し、src の levels.rs と差が無いことだけを確かめる
#
# 中間は repo の外（WORK・既定 ~/gse-public-data/mirror-desk）。results/ には集計だけを置く。
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
EXP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SC="$EXP_DIR/scripts"
SEED="$(cat "$EXP_DIR/SEED")"
PY="${PYTHON:-$HOME/gse-venvs/handmark-desk/bin/python}"
KLICKE="${KLICKE_WORK:-$HOME/gse-public-data/klicke/work}"
CS1="${CS1_WORK:-$HOME/gse-public-data/cs1/work2019}"
WORK="${WORK:-$HOME/gse-public-data/mirror-desk}"
LEVELS_RS="$REPO_ROOT/src-tauri/src/analysis/handmark/mirror/levels.rs"
export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$HOME/.cache/gse-target}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1

TMP_RS="$(mktemp "${TMPDIR:-/tmp}/levels.XXXXXX.rs")"
trap 'rm -f "$TMP_RS"' EXIT
"$PY" "$SC/levels.py" "$KLICKE" "$CS1" "$EXP_DIR/results" "$TMP_RS"
rustfmt --edition 2021 "$TMP_RS"
if ! diff -q "$TMP_RS" "$LEVELS_RS" >/dev/null; then
  echo "levels.rs が生成し直した表と違う（公開データか道具が変わった）" >&2
  diff "$TMP_RS" "$LEVELS_RS" >&2 || true
  exit 1
fi
echo "levels.rs: 生成し直した表と一致"
[ "${CHECK_LEVELS:-0}" = 1 ] && exit 0

mkdir -p "$WORK"
"$PY" "$SC/segments.py" "$KLICKE" "$CS1" "$WORK" "$SEED"
(cd "$REPO_ROOT/src-tauri" && cargo build -q --bin gse-mirror-desk)
"$CARGO_TARGET_DIR/debug/gse-mirror-desk" < "$WORK/seg10.jsonl" > "$WORK/states10.jsonl"
"$CARGO_TARGET_DIR/debug/gse-mirror-desk" < "$WORK/seg62.jsonl" > "$WORK/states62.jsonl"
"$PY" "$SC/analyze.py" "$WORK" "$EXP_DIR/results" "$SEED"
git -C "$REPO_ROOT" rev-parse HEAD > "$EXP_DIR/results/commit.txt"
