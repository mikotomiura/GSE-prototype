#!/usr/bin/env bash
# 段 1 の論文の公開 repo（keystroke-two-tests-power）の中身を、GSE のコミット済みの中身から写す（判断 13）。
# 使い方: assemble.sh <GSE の checkout（枝 docs/per-person-power-paper）> <出力先（空か、.git だけのディレクトリ）>
# 写す一覧はこのファイルが単一の記録。写した後の検査は出力先の tools/verify.sh。
# 凍結したコードと記録はバイト単位で写す（論文 3 の公開 repo の判断 1 と同じ）。書き換えるのは redact.py の 2 ファイルだけ（判断 14）。
# パスを変えるのは、事後の計算（得られる得・表）と原稿だけ。得られる得の attain.py は自分の 3 つ上を repo の根として
# 段 1 の scripts を読むので、3 段の深さ（analysis/posthoc/attainable-gain/）に置く。
# 終了コード: 0 = 写した / 1 = 一覧のファイルが無い / 2 = 使い方
set -euo pipefail
export LC_ALL=C
[ $# -eq 2 ] || { echo "usage: assemble.sh <gse-checkout> <out>" >&2; exit 2; }
SRC="$(cd "$1" && pwd -P)"; OUT="$2"
if [ -e "$OUT" ] && [ -n "$(ls -A "$OUT" 2>/dev/null | grep -v '^\.git$' || true)" ]; then
  echo "output dir is not empty (only .git may exist): $OUT" >&2; exit 2
fi
# Windows はパスの大文字と小文字を区別しないので、比べる前にそろえる（code-reviewer M1）
fold() { case "$(uname -s)" in MINGW* | MSYS* | CYGWIN*) printf '%s' "$1" | tr '[:upper:]' '[:lower:]' ;; *) printf '%s' "$1" ;; esac; }
inside() { case "$(fold "$1")/" in "$(fold "$SRC")"/*) return 0 ;; esac; return 1; }
parent="$OUT"; while [ ! -e "$parent" ]; do parent="$(dirname "$parent")"; done
inside "$(cd "$parent" && pwd -P)" && { echo "output must be outside the GSE checkout" >&2; exit 2; }
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd -P)"
inside "$OUT" && { echo "output must be outside the GSE checkout" >&2; exit 2; }

BRANCH_NAME=docs/per-person-power-paper
STEER=.steering/20261215-per-person-power-paper
# 1) ディレクトリごと（追跡済みのファイル全部）
WHOLE=(experiments/20261130-per-person-power-stage1)
# 2) 依存先（pinned7.py が SHA-256 で照らして読み込む）: スクリプトと SEED・実行の手順だけ（条件・notes・results は入れない）
DEP_DIRS=(
  experiments/20261104-timeseries-tau-extend
  experiments/20261110-per-person-sensitivity
  experiments/20261112-sensitivity-ten-seeds
  experiments/20261126-per-person-weight-eye-v2
)
# 依存先のうち scripts の外で照らされるファイル
DEP_FILES=(experiments/20261110-per-person-sensitivity/results/calibration.json)
KIT=papers/per-person-learning/kit/symbols          # pinned7.py がこのパスで照らすので、パスを変えない
# 3) 事後の計算と表（パスを変える: GSE のパス → 公開のパス）
MOVE=(
  "$STEER/attainable-gain/attain.py|analysis/posthoc/attainable-gain/attain.py"
  "$STEER/attainable-gain/classify.py|analysis/posthoc/attainable-gain/classify.py"
  "$STEER/attainable-gain/plan.md|analysis/posthoc/attainable-gain/plan.md"
  "$STEER/attainable-gain/out_P.json|analysis/posthoc/attainable-gain/out_P.json"
  "$STEER/attainable-gain/out_R.json|analysis/posthoc/attainable-gain/out_R.json"
  "$STEER/attainable-gain/classify-out.txt|analysis/posthoc/attainable-gain/classify-out.txt"
  "$STEER/paper-write/make_tables.py|analysis/posthoc/tables/make_tables.py"
  "$STEER/paper-write/posthoc.py|analysis/posthoc/tables/posthoc.py"
  "$STEER/paper-write/boundary.py|analysis/posthoc/tables/boundary.py"
)
# 4) 原稿（outline.md は入れない: 投稿先と内部の状態）
PAPER=papers/per-person-power-map/manuscript
PAPER_FILES=(main.tex supplement.tex references.bib build.sh BUILD.md submission/title-page.tex)
# 5) 公開 repo だけのファイル（README・ライセンス・検査・事前登録の英訳）。この dir の files/ の下にある
FILES="$STEER/public-repo/files"

cd "$SRC"
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.quotePath GIT_CONFIG_VALUE_0=false  # 日本語のパスを引用しない
[ "$(git branch --show-current)" = "$BRANCH_NAME" ] || { echo "the checkout is not on $BRANCH_NAME" >&2; exit 1; }
# ref は最初に 1 度だけコミットの id に固定する（一覧・写し・来歴の表が同じコミットを見る）
REF="$(git rev-parse --verify -q 'HEAD^{commit}')" || { echo "HEAD not found" >&2; exit 1; }
fail=0
declare -a list=()
add_dir() {  # <dir> <filter: all|dep>
  local d="$1" mode="$2" n=0 f
  while IFS= read -r f; do
    if [ "$mode" = dep ]; then
      case "$f" in
        "$d"/scripts/*|"$d"/run*.sh|"$d"/SEED) ;;
        *) continue ;;
      esac
    fi
    list+=("$f"); n=$((n + 1))
  done < <(git ls-tree -r --name-only "$REF" -- "$d")
  [ "$n" -gt 0 ] || { echo "no tracked files under $d at $REF" >&2; fail=1; }
}
for d in "${WHOLE[@]}"; do add_dir "$d" all; done
for d in "${DEP_DIRS[@]}"; do add_dir "$d" dep; done
add_dir "$KIT" all
add_dir "$FILES" all
for f in "${DEP_FILES[@]}"; do list+=("$f"); done
for f in "${PAPER_FILES[@]}"; do list+=("$PAPER/$f"); done
while IFS= read -r f; do list+=("$f"); done < <(git ls-tree -r --name-only "$REF" -- "$PAPER/generated")
for m in "${MOVE[@]}"; do list+=("${m%%|*}"); done

# 一覧はファイルに書いて照らす（Windows ではパスを引数に並べると長さの上限を超える）
LIST="$(mktemp)"; TREE="$(mktemp)"; trap 'rm -f "$LIST" "$TREE"' EXIT
printf '%s\n' "${list[@]}" > "$LIST"
git ls-tree -r --full-tree "$REF" > "$TREE"
missing="$(awk -F'\t' 'NR == FNR {have[$2] = 1; next} !($0 in have)' "$TREE" "$LIST")"
[ -z "$missing" ] || { echo "files not in $REF:" >&2; echo "$missing" >&2; fail=1; }
# 写すのは通常のファイル（mode 100644 / 100755）だけ。シンボリックリンク（120000）などは写さない
odd="$(awk -F'\t' 'NR == FNR {want[$0] = 1; next} ($2 in want) {split($1, m, " "); if (m[1] != "100644" && m[1] != "100755") print $2}' "$LIST" "$TREE")"
[ -z "$odd" ] || { echo "not regular files, not copied:" >&2; echo "$odd" >&2; fail=1; }
dup="$(sort "$LIST" | uniq -d)"
[ -z "$dup" ] || { echo "path listed twice: $dup" >&2; fail=1; }
[ "$fail" -eq 0 ] || exit 1

# コミット済みの中身を写す（作業ツリーの変更は写らない）。実行の権限は mode 100755 のファイルにだけ付ける
while IFS= read -r f; do
  mkdir -p "$OUT/$(dirname "$f")"
  git cat-file blob "$REF:$f" > "$OUT/$f"
done < "$LIST"
awk -F'\t' 'NR == FNR {want[$0] = 1; next} ($2 in want) && ($1 ~ /^100755 /) {print $2}' "$LIST" "$TREE" |
  while IFS= read -r f; do chmod +x "$OUT/$f"; done
# 公開のパスへ
declare -A dest=()
for m in "${MOVE[@]}"; do
  s="${m%%|*}"; t="${m#*|}"; dest["$s"]="$t"
  mkdir -p "$OUT/$(dirname "$t")"; mv "$OUT/$s" "$OUT/$t"
done
mkdir -p "$OUT/paper/submission"
for f in "${PAPER_FILES[@]}"; do dest["$PAPER/$f"]="paper/$f"; mv "$OUT/$PAPER/$f" "$OUT/paper/$f"; done
mv "$OUT/$PAPER/generated" "$OUT/paper/generated"
while IFS= read -r f; do dest["$f"]="paper/generated/${f#$PAPER/generated/}"; done < <(git ls-tree -r --name-only "$REF" -- "$PAPER/generated")
rmdir "$OUT/$PAPER/submission" "$OUT/$PAPER" "$OUT/papers/per-person-power-map"
# 公開 repo だけのファイルは根へ
while IFS= read -r f; do dest["$f"]="${f#$FILES/}"; done < <(git ls-tree -r --name-only "$REF" -- "$FILES")
clash="$(cd "$OUT/$FILES" && find . -type f | sed 's|^\./||' | while IFS= read -r f; do [ -e "$OUT/$f" ] && echo "$f"; done || true)"
[ -z "$clash" ] || { echo "files of the release root would overwrite copied files: $clash" >&2; exit 1; }
(cd "$OUT/$FILES" && tar -cf - .) | tar -xf - -C "$OUT"
rm -rf "$OUT/.steering"
# 凍結した条件（事前登録）の原本を、凍結のコミットからそのまま写す（判断 13）
FREEZE=0ed30750eb27e056c94d47d4731754687ec036b5
mkdir -p "$OUT/preregistration"
git cat-file blob "$FREEZE:experiments/20261130-per-person-power-stage1/conditions.md" \
  > "$OUT/preregistration/conditions-frozen-2026-11-30.md"
# 凍結の run.sh（追記 1 が R の段 plan-r-v2 を足す前の版。凍結の前後の計算の来歴はこの版を記録している）
git cat-file blob "$FREEZE:experiments/20261130-per-person-power-stage1/run.sh" \
  > "$OUT/preregistration/run-frozen-2026-11-30.sh"
[ -z "$(ls -A "$OUT/papers")" ] && { echo "papers/ unexpectedly empty" >&2; exit 1; } || true

# 書き換える 2 ファイル（out_R.json の実際の書き手ごとのセッションの数・notes.md のローカルのパス・判断 14）
git cat-file blob "$REF:$STEER/public-repo/redact.py" > "$OUT/.redact.py"
python3 -I "$OUT/.redact.py" "$OUT"
rm "$OUT/.redact.py"

export TZ=UTC0
# 開発の repo の来歴（各ファイルを最初と最後に入れたコミットの時刻と id）
row() {  # <path in the development repo> <path in the release>
  local first last
  first="$(git log "$REF" --diff-filter=A --follow --format='%H%x09%cd' --date=format-local:'%Y-%m-%dT%H:%M:%SZ' -- "$1" | tail -1)"
  last="$(git log "$REF" -1 --format='%H%x09%cd' --date=format-local:'%Y-%m-%dT%H:%M:%SZ' -- "$1")"
  [ -n "$first" ] && [ -n "$last" ] || { echo "no commit found for $1" >&2; exit 1; }
  printf '%s\t%s\t%s\t%s\n' "$2" "$1" "$first" "$last"
}
{
  printf 'path\tdev_path\tfirst_commit\tfirst_commit_utc\tlast_commit\tlast_commit_utc\n'
  {
    for f in "${list[@]}"; do
      case "$f" in "$FILES"/*) continue ;; esac   # 公開 repo だけのファイルは公開 repo の履歴が来歴
      row "$f" "${dest[$f]:-$f}"
    done
    # 凍結の原本は凍結のコミットの版（最初と最後を同じコミットとして書く）
    t="$(git log -1 --format='%H%x09%cd' --date=format-local:'%Y-%m-%dT%H:%M:%SZ' "$FREEZE")"
    printf '%s\t%s\t%s\t%s\n' preregistration/conditions-frozen-2026-11-30.md \
      experiments/20261130-per-person-power-stage1/conditions.md "$t" "$t"
    printf '%s\t%s\t%s\t%s\n' preregistration/run-frozen-2026-11-30.sh \
      experiments/20261130-per-person-power-stage1/run.sh "$t" "$t"
  } | sort
} > "$OUT/source-commits.tsv"
printf 'ref\tcommit\n%s\t%s\n%s\t%s\n' "$BRANCH_NAME" "$REF" "freeze" "$FREEZE" > "$OUT/source.tsv"
echo "copied ${#list[@]} files into $OUT"
