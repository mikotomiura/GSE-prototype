#!/bin/bash
# 回 2 だけの差し替え: pixels.mjs の呼び出しを、窓の境目で分けた別プロセスに分ける（@napi-rs/canvas の getImageData が手放されないため）
REAL=/usr/local/bin/node; EXP=$HOME/GSE-prototype-s1-run2/experiments/20261115-handmark-leak-desk; K=${PIX_CHUNK_WINDOWS:-400}
case "$1" in *pixels.mjs) ;; *) exec "$REAL" "$@" ;; esac
set -euo pipefail
frames="$2"; samples="$3"; out="$4"; tmp="$(mktemp -d "$(dirname "$frames")/pix.XXXXXX")"
"$REAL" "$EXP/.split_frames.mjs" "$frames" "$K" "$tmp/f" >&2
parts=()
for f in "$tmp"/f.*; do "$REAL" "$1" "$f" "$samples" "$f.p"; parts+=("$f.p"); rm -f "$f"; done
"$REAL" "$EXP/.merge_pixels.mjs" "$out" "${parts[@]}"
rm -rf "$tmp"
