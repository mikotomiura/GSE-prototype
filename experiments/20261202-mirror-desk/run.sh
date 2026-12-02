#!/usr/bin/env bash
# 鏡の机上の道具（ADR-060 D6・conditions.md）。M1〜M6 は公開データだけ。records は本人の記録（版 3）。
#
#   bash run.sh            段の境 → 区間 → 刺激 → 集計（M1〜M6）
#   CHECK_LEVELS=1 bash run.sh   段の境を生成し直し、src の levels.rs と差が無いことだけを確かめる
#   RECORDS_DIR=... TABLE_JSON=... TABLE_SHA=... UTC_OFFSET_SECS=... MAX_DAY=... bash run.sh records
#                          本人の記録での M7・M8（版 3）。集計だけを results/records/ に置く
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

if [ "${1:-}" = records ]; then
  # 本人の記録での M7・M8（conditions.md 版 3・判断 16〜18）。Claude は results/records/ の集計だけを読む。
  #   RECORDS_DIR=... TABLE_JSON=... TABLE_SHA=... UTC_OFFSET_SECS=32400 MAX_DAY=20788 bash run.sh records
  grep -q '<!-- conditions: fixed -->' "$EXP_DIR/conditions.md" || { echo "conditions.md に固定の印が無い" >&2; exit 4; }
  grep -q '^## 版 3' "$EXP_DIR/conditions.md" || { echo "conditions.md に版 3（M7・M8）が無い" >&2; exit 4; }
  : "${RECORDS_DIR:?RECORDS_DIR（本人の段 1 の記録の場所）}"
  : "${TABLE_JSON:?TABLE_JSON（割付の表）}"
  : "${TABLE_SHA:?TABLE_SHA（表の .sha256）}"
  : "${UTC_OFFSET_SECS:?UTC_OFFSET_SECS}"
  : "${MAX_DAY:?MAX_DAY（使う最後の日・4:00 区切りの日の番号）}"
  LEAK="$REPO_ROOT/experiments/20261115-handmark-leak-desk/scripts"
  LEDGER="${REDACTION_LEDGER:-$RECORDS_DIR/redaction_ledger.jsonl}"
  if [ "$LEDGER" != none ] && [ ! -f "$LEDGER" ]; then
    echo "削除の台帳が無い: ${LEDGER}（使っていないなら REDACTION_LEDGER=none）" >&2; exit 2
  fi
  "$PY" -I -c 'import numpy, sys; sys.exit(0 if numpy.__version__ == "2.5.2" else 1)' \
    || { echo "numpy 2.5.2 の venv が要る: PYTHON=$PY" >&2; exit 2; }
  (cd "$REPO_ROOT/src-tauri" && cargo build -q --bin gse-replay)
  REPLAY="$CARGO_TARGET_DIR/debug/gse-replay"
  # 中間（記録の写し・点の表）は私用のディレクトリに置き、終わったら（失敗・中断でも）消す
  RUNW="$(mktemp -d "${TMPDIR:-/tmp}/mirror-desk-records.XXXXXX")"
  chmod 700 "$RUNW"
  trap 'rm -rf "$RUNW"' EXIT
  OUT="$EXP_DIR/results/records"
  mkdir -p "$OUT"
  RUN_ID="$(date -u +%Y%m%dT%H%M%SZ)_$$"
  LEDGER_ARG=()
  [ "$LEDGER" = none ] || LEDGER_ARG=(--ledger "$LEDGER")
  "$PY" -I "$LEAK/prepare_records.py" --records-dir "$RECORDS_DIR" --out "$RUNW/rec" \
    --manifest "$RUNW/manifest.json" ${LEDGER_ARG[@]+"${LEDGER_ARG[@]}"} > "$RUNW/prep.json"
  # 最初の meta の session_start が 2020〜2100 年の外の記録を除く（conditions.md 版 3 の追記）。読むのは meta だけ
  "$PY" -I - "$RUNW/rec" > "$RUNW/out_of_range.json" <<'PYEOF'
import json, os, sys
d = sys.argv[1]
lo, hi = 1_577_836_800_000, 4_102_444_800_000
out = []
for n in sorted(os.listdir(d)):
    with open(os.path.join(d, n), encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            if r.get("type") == "meta" and "session_start" in r:
                if not lo <= r["session_start"] <= hi:
                    out.append(n)
                break
for n in out:
    os.remove(os.path.join(d, n))
print(json.dumps({"excluded_out_of_range": out}))
PYEOF
  PYTHONUTF8=1 "$PY" -I "$REPO_ROOT/scripts/capabilities_gate.py" "$RUNW/rec" --require key --require feat \
    --json > "$OUT/capabilities_${RUN_ID}.json"
  RED=()
  [ "$LEDGER" = none ] || RED=(--handmark-redactions "$RUNW/ledger.jsonl")
  "$REPLAY" "$RUNW"/rec/*.ndjson --handmark-windows --utc-offset-secs "$UTC_OFFSET_SECS" \
    --handmark-table "$TABLE_JSON" --handmark-table-sha "$TABLE_SHA" --labels recorded \
    ${RED[@]+"${RED[@]}"} --clip-overlaps --mirror-points "$RUNW/points.ndjson" > "$RUNW/w.ndjson"
  # 窓の表の要約（数だけ: 除いた窓・ラベルの一致・切った重なり）を残し、窓の表は消す
  "$PY" -I -c 'import json,sys; s=json.loads(open(sys.argv[1]).readlines()[-1]); print(json.dumps({k: s.get(k) for k in ("windows","excluded","segments","seed_mismatch_days","overflow_days","label_check","clipped_overlaps","mirror_points")}, ensure_ascii=False, indent=1))' "$RUNW/w.ndjson" > "$OUT/replay_${RUN_ID}.json"
  rm -f "$RUNW/w.ndjson"
  "$PY" -I "$SC/records.py" "$RUNW/points.ndjson" "$OUT/m78_${RUN_ID}.json" "$SEED" "$MAX_DAY" "${JOBS:-8}"
  # repo に残すのは集計と入力の SHA-256 だけ（元のファイル名は日付と時刻なので残さない）
  "$PY" -I - "$RUNW/manifest.json" "$RUNW/out_of_range.json" > "$OUT/inputs_${RUN_ID}.json" <<'PYEOF'
import json, sys
m = json.load(open(sys.argv[1], encoding="utf-8"))
x = json.load(open(sys.argv[2], encoding="utf-8"))
out = {"records": [{k: r[k] for k in ("copy", "sha256", "last_line_cut")} for r in m["records"]],
       "redaction_ledger": m["redaction_ledger"] and {"sha256": m["redaction_ledger"]["sha256"]},
       "excluded_out_of_range": x["excluded_out_of_range"]}
print(json.dumps(out, ensure_ascii=False, indent=1))
PYEOF
  git -C "$REPO_ROOT" rev-parse HEAD > "$OUT/commit_${RUN_ID}.txt"
  echo "集計: results/records/m78_${RUN_ID}.json"
  exit 0
fi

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
