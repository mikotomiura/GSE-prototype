#!/usr/bin/env bash
# 段 1（conditions.md）。段ごとに回す（D7 の回す順。コミットは段の間に人が行う）。
#   bash run.sh selftest                         V1 の門（合成だけ）→ 変異 x1〜x12 → provenance
#   bash run.sh calibrate-p | pnull | plan-p     土台 P の較正・E1 だけの帰無の門・複製（どの機械でも）
#   DATA_DIR=… bash run.sh count-holdout         取り置きの人数（D9・Mac か HP Z2）
#   DATA_DIR=… bash run.sh rbag                  土台 R の袋と P-RBAG（Mac か HP Z2）
#   DATA_DIR=… bash run.sh anchor                袋の書き手の間の標準偏差（λ の目安・記述だけ・Mac か HP Z2）
#   DATA_DIR=… bash run.sh calibrate-r | rnull | plan-r   土台 R（Mac か HP Z2・出力は repo の外）
#   DATA_DIR=… bash run.sh plan-r-v2             条件の追記 1（版 2・判断 23）: R の plan-r を予算の上限と削りなしで（plan.json を引き継ぐ）
#   DATA_DIR=… bash run.sh report               集計だけを results/summary.json に
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
EXP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="${OUT:-$EXP_DIR/results}"
SC="$EXP_DIR/scripts"
JOBS="${JOBS:-16}"
PY="${PYTHON:-python3}"
DATA_DIR="${DATA_DIR:-$HOME/gse-public-data}"   # landscape と同じ置き場（repo の外）
LAND="$DATA_DIR/landscape"
HOLD="$LAND/holdout.json"
CZIP="$DATA_DIR/coauthor/raw/coauthor.zip"
META=("$DATA_DIR/coauthor/raw/metadata_creative.csv" "$DATA_DIR/coauthor/raw/metadata_argumentative.csv")
R_OUT="${R_OUT:-$LAND/stage1/r}"
BAG="$LAND/stage1/bag.pkl"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
RUN_ID="${RUN_ID:-$(date +%Y%m%dT%H%M%S)-$$}"
GSE_GIT_HEAD="$(git -C "$REPO_ROOT" rev-parse HEAD)"
GSE_GIT_DIRTY="$(cd "$REPO_ROOT" && git status --porcelain -- experiments/20261130-per-person-power-stage1 | tr '\n' ';')"
export GSE_GIT_HEAD GSE_GIT_DIRTY
STAGE="${1:?段を渡す（selftest・calibrate-p・pnull・plan-p・count-holdout・rbag・anchor・calibrate-r・rnull・plan-r・plan-r-v2・report）}"
[ "$(cat "$EXP_DIR/SEED")" = 2026113001 ] || { echo "SEED が条件の値と違う" >&2; exit 1; }
mkdir -p "$OUT/p"
"$PY" -I -X utf8 -c "import sys; sys.path.insert(0, sys.argv[1]); import pinned7" "$SC"   # 読み込む先の SHA-256（外れれば止める・パスは引数で渡す〔git-bash のパスの書き換えが効くように〕）
prov() {
"$PY" -I -X utf8 - "$(git -C "$REPO_ROOT" rev-parse HEAD)" \
  "$(cd "$REPO_ROOT" && git status --porcelain -- experiments/20261130-per-person-power-stage1)" \
  "$EXP_DIR" "$RUN_ID" "$JOBS" "$1" "$STAGE" <<'PY'
import glob, hashlib, json, os, platform, sys
import numpy
head, dirty, exp, run_id, jobs, out, stage = sys.argv[1:8]
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
sys.path.insert(0, os.path.join(exp, "scripts"))
import pinned7, run_plan
P = dict(run_id=run_id, stage=stage, git_head=head, uncommitted=dirty.splitlines(), jobs=int(jobs),
         python=platform.python_version(), numpy=numpy.__version__, machine=platform.platform(),
         scripts={os.path.basename(p): h(p) for p in sorted(glob.glob(os.path.join(exp, "scripts", "*.py")))},
         run_sh=h(os.path.join(exp, "run.sh")), conditions=h(os.path.join(exp, "conditions.md")),
         seed_file=h(os.path.join(exp, "SEED")), pinned=pinned7.hashes(), code_hash=run_plan.code_hash())
tmp = out + ".tmp"
json.dump(P, open(tmp, "w", encoding="utf-8", newline="\n"), indent=1)
os.replace(tmp, out)
PY
}
sha() { "$PY" -I -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
need_data() {
  [ -f "$HOLD" ] && [ -f "$CZIP" ] || { echo "実データが無い（$DATA_DIR・Mac か HP Z2 で回す）" >&2; exit 1; }
  # landscape の run.sh と同じ入力（SHA-256 が違えば止める）
  [ "$(sha "$CZIP")" = 8d7380ca3811c671e774e43bfb9f5d3265e2a5d425788a066a612831aa1e418b ] || { echo "coauthor.zip の SHA-256 が違う" >&2; exit 1; }
  [ "$(sha "${META[0]}")" = 66fd2ca541999412de4050a85c17274f02eea04424e83906b697f4cd824c65bf ] || { echo "metadata_creative の SHA-256 が違う" >&2; exit 1; }
  [ "$(sha "${META[1]}")" = cfadf031b21c07951f648b02422b6703850359c7ff6a78a8ef513624c8e4c0d1 ] || { echo "metadata_argumentative の SHA-256 が違う" >&2; exit 1; }
}
case "$STAGE" in
  selftest)
    "$PY" -I -X utf8 "$SC/selftest.py" "$OUT/selftest.json" "$JOBS"
    "$PY" -I -X utf8 "$SC/check_mutations.py" "$OUT/mutations" "$JOBS"
    prov "$OUT/provenance_selftest.json" ;;
  calibrate-p) "$PY" -I -X utf8 "$SC/run_plan.py" cal P "$OUT/p" "$JOBS"; prov "$OUT/p/provenance_cal.json" ;;
  pnull) "$PY" -I -X utf8 "$SC/run_plan.py" null-gate P "$OUT/p" "$JOBS"; prov "$OUT/p/provenance_null.json" ;;
  plan-p) "$PY" -I -X utf8 "$SC/run_plan.py" run P "$OUT/p" "$JOBS" --run-id "$RUN_ID"; prov "$OUT/p/provenance_run.json" ;;
  count-holdout)
    need_data
    "$PY" -I -X utf8 "$SC/count_holdout.py" "$HOLD" "$CZIP" "$OUT/holdout_count.json" "${META[@]}" ;;
  rbag)
    need_data; mkdir -p "$LAND/stage1"
    "$PY" -I -X utf8 "$SC/base_r.py" "$CZIP" "$HOLD" "$BAG" "$OUT/bag_info.json" "${META[@]}" ;;
  anchor) need_data; "$PY" -I -X utf8 "$SC/anchor.py" "$BAG" "$OUT/anchor.json" "${META[@]}" ;;
  calibrate-r) need_data; mkdir -p "$R_OUT"; "$PY" -I -X utf8 "$SC/run_plan.py" cal R "$R_OUT" "$JOBS" --bag "$BAG"; prov "$OUT/provenance_cal_r.json" ;;
  rnull) need_data; "$PY" -I -X utf8 "$SC/run_plan.py" null-gate R "$R_OUT" "$JOBS" --bag "$BAG"; cp "$R_OUT/null_gate.json" "$OUT/rnull_gate.json"; prov "$OUT/provenance_rnull.json" ;;
  plan-r-v2) need_data; "$PY" -I -X utf8 "$SC/run_plan_r_v2.py" "$R_OUT" "$JOBS" --bag "$BAG" --run-id "$RUN_ID"; prov "$OUT/provenance_run_r.json" ;;
  plan-r) need_data; "$PY" -I -X utf8 "$SC/run_plan.py" run R "$R_OUT" "$JOBS" --bag "$BAG" --run-id "$RUN_ID"; prov "$OUT/provenance_run_r.json" ;;
  report) "$PY" -I -X utf8 "$SC/run_plan.py" report "$OUT/p" "$R_OUT" "$OUT/summary.json"; prov "$OUT/provenance_report.json" ;;
  *) echo "知らない段: $STAGE" >&2; exit 1 ;;
esac
echo "終わり: $STAGE $RUN_ID"
