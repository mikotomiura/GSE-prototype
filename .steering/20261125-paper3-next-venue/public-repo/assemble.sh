#!/usr/bin/env bash
# 論文 3 の公開 repo（per-person-keystroke-models）の中身を、GSE のコミット済みの中身から写す。
# v1.1.0（2026-12-04）: v1.0.0 の一覧（.steering/20261120-gse-paper3-public-repo/assemble.sh）に、補足 S14〜S16 の
# 実験 4 つを足した（重みを見る目 v1・v2 は枝 exp/gse-per-person-weight-eye、窓の歩みと gain-source は
# 枝 exp/gse-per-person-gain-source の origin のコミットから）。
# 使い方: assemble.sh <GSE の checkout（枝 docs/gse-paper3-per-person-learning）> <出力先（空か、.git だけのディレクトリ）>
# v1.2.0（2026-12-17）: 補足 S17（経験ベイズ）と S9 の同じ平滑どうしの比の実験 2 つを枝から足した（判断 27）。
#   重みを見る目の ref は v1.1.0 と同じコミット f11d86c に固定する（origin の枝は先へ進んだが、写すディレクトリの中身は同じ）。
#   書き換え（v1.2.0）: 2 つの試験の conditions.md の 3 行目の投稿先の名（"MBR 版の"・"revision-mbr"）を
#   「［公開の写しでは投稿先の名を外した］」に。provenance の conditions_sha256 は置き換える前の版のもの。
#   Windows（git-bash）で回せるよう git の呼び出しを 300 件ずつに分け、python の書き戻しを LF に固定した。
# v1.3.0（2026-12-25）: 補足 S18 の別の日の試験（UB）を枝から足した（判断 49）。UB は合意書が再配布を認めないので、
#   写すのはコード・条件・記録・集計だけ（results/ の追跡済みのファイルは集計と合成の対照だけで、書き手ごとの値は
#   repo の外にあり追跡していない＝判断 33）。書き換え: run.sh の UB の zip の既定の場所（作業機の Drive のパス）を
#   <DATA_DIR>/UB_keystroke_dataset.zip に。notes.md の 2 つの見出しの投稿先の名（"revision-jowr"）を伏せる。
#   provenance の files_sha256 は置き換える前の版のもの。
# 写す一覧はこのファイルが単一の記録。写した後の検査は出力先の tools/verify.sh。
# 写さないもの（v1.1.0）: 重みを見る目 v2 の results/realdata/ の main.json・main_before_fix.json・pre.json・
#   pre_before_fix.json（実データの書き手ごとの値: 並べた AUC と得・書き手ごとの単位の数。Data availability の約束）
# 書き換え（README に明記。休止の割合の範囲は論文と同じく出す＝判断 2）:
#   重みを見る目 v1・v2 の selftest.json と mutations/w*.json（30 ファイル）  作業機のパスの頭（利用者名を含む）を
#                         <checkout> と <DATA_DIR> に置き換える（v1.1.0）
#   experiments/20261122-per-person-weight-eye/conditions.md  投稿先と査読の状態を書いた 2 か所（3 行目の括弧・241 行目の
#                         1 文）を「［公開の写しでは投稿先と査読の状態の記述を外した］」に置き換える（v1.1.0）。
#                         この版の provenance の "conditions" の SHA-256 は置き換える前の版のもの
#   paper/supplement.tex  \journalline を空にし、その説明のコメント 1 行を外し、1 行目のコメントから提出のファイル名
#                         （ESM_1.pdf）を外す（投稿先と状態を書かない・判断 5）
# 終了コード: 0 = 写した / 1 = 一覧のファイルが無い・書き換えの前提が違う / 2 = 使い方
set -euo pipefail
export LC_ALL=C
[ $# -eq 2 ] || { echo "usage: assemble.sh <gse-checkout> <out>" >&2; exit 2; }
SRC="$(cd "$1" && pwd -P)"; OUT="$2"
if [ -e "$OUT" ] && [ -n "$(ls -A "$OUT" 2>/dev/null | grep -v '^\.git$' || true)" ]; then
  echo "output dir is not empty (only .git may exist): $OUT" >&2; exit 2
fi
parent="$OUT"; while [ ! -e "$parent" ]; do parent="$(dirname "$parent")"; done
case "$(cd "$parent" && pwd -P)/" in "$SRC"/*) echo "output must be outside the GSE checkout" >&2; exit 2 ;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd -P)"
case "$OUT/" in "$SRC"/*) echo "output must be outside the GSE checkout" >&2; exit 2 ;; esac

BRANCH_NAME=docs/gse-paper3-per-person-learning   # 論文 3 の枝（HEAD がこの枝であること）
MAIN_NAME=origin/main                             # 構造の補い（S8 の確かめ 2）はこの枝に無い
# 1) ディレクトリごと（追跡済みのファイル全部）
WHOLE=(
  experiments/20261103-coauthor-per-person
  experiments/20261104-coauthor-ml-improve
  experiments/20261104-cs1-landscape
  experiments/20261104-timeseries-tau-extend
  experiments/20261106-tau-mode-candidate
  experiments/20261107-unsmoothed-residual-check
  experiments/20261110-per-person-sensitivity
  experiments/20261111-mode-in-selection
  experiments/20261111-objective-and-pause
  experiments/20261111-sensitivity-mode-decomposition
  experiments/20261112-selection-split-and-smoothing
  experiments/20261112-sensitivity-ten-seeds
  experiments/20261113-null-from-shared
  experiments/20261217-paper3-empirical-bayes-shrinkage   # v1.2.0: S17
  experiments/20261217-paper3-ratio-same-smoothing        # v1.2.0: S9 の同じ平滑どうしの比
  experiments/20261223-paper3-ub-cross-day                # v1.3.0: S18（UB・集計だけ）
)
WHOLE_MAIN=(experiments/20261107-structure-deficit-test)
EYE_NAME=f11d86c3867769de77766c19902b86843aaca15a  # S14（origin/exp/gse-per-person-weight-eye の v1.1.0 の時点・v1.2.0 で固定）
WHOLE_EYE=(experiments/20261122-per-person-weight-eye experiments/20261126-per-person-weight-eye-v2)
GAIN_NAME=origin/exp/gse-per-person-gain-source   # S15・S16（窓の歩みの木は枝 exp/gse-per-person-window-overlap と同じ）
WHOLE_GAIN=(experiments/20261127-window-overlap-dose experiments/20261130-gain-source)
# 2) 依存先: 変換と解析のスクリプト・実行の手順・条件・データの記録だけ（results と notes は入れない）
DEP_DIRS=(
  experiments/20261031-coauthor-pre-request-signal
  experiments/20261101-klicke-early-stall-trigger
  experiments/20261102-public-data-landscape
)
KIT=papers/per-person-learning/kit/symbols
PAPER=papers/per-person-learning/manuscript
PAPER_FILES=(main.tex supplement.tex references.bib)   # ＋ figdata/*.csv。様式（cls・bst）と outline.md は入れない

cd "$SRC"
[ "$(git branch --show-current)" = "$BRANCH_NAME" ] || { echo "the checkout is not on $BRANCH_NAME" >&2; exit 1; }
# ref は最初に 1 度だけコミットの id に固定する（一覧・写し・来歴の表が同じコミットを見る）
BRANCH_REF="$(git rev-parse --verify -q 'HEAD^{commit}')" || { echo "HEAD not found" >&2; exit 1; }
MAIN_REF="$(git rev-parse --verify -q "$MAIN_NAME^{commit}")" || { echo "ref not found: $MAIN_NAME (git fetch origin main)" >&2; exit 1; }
EYE_REF="$(git rev-parse --verify -q "$EYE_NAME^{commit}")" || { echo "ref not found: $EYE_NAME" >&2; exit 1; }
GAIN_REF="$(git rev-parse --verify -q "$GAIN_NAME^{commit}")" || { echo "ref not found: $GAIN_NAME" >&2; exit 1; }
fail=0
declare -a list_b=() list_m=() list_e=() list_g=()
add_dir() {  # <ref> <dir> <filter: all|dep> <array name>
  local ref="$1" d="$2" mode="$3" n=0 f
  while IFS= read -r f; do
    if [ "$mode" = dep ]; then
      case "$f" in
        "$d"/scripts/*|"$d"/run*.sh|"$d"/conditions*.md|"$d"/data.md|"$d"/env.md|"$d"/SEED|"$d"/mutate.sh|"$d"/.gitattributes) ;;
        *) continue ;;
      esac
    fi
    eval "$4+=(\"\$f\")"; n=$((n + 1))
  done < <(git ls-tree -r --name-only "$ref" -- "$d")
  [ "$n" -gt 0 ] || { echo "no tracked files under $d at $ref" >&2; fail=1; }
}
for d in "${WHOLE[@]}"; do add_dir "$BRANCH_REF" "$d" all list_b; done
for d in "${DEP_DIRS[@]}"; do add_dir "$BRANCH_REF" "$d" dep list_b; done
for d in "${WHOLE_MAIN[@]}"; do add_dir "$MAIN_REF" "$d" all list_m; done
for d in "${WHOLE_EYE[@]}"; do add_dir "$EYE_REF" "$d" all list_e; done
# 実データの書き手ごとの値は写さない（4 つがちょうど一覧にあることを確かめてから外す）
RD=experiments/20261126-per-person-weight-eye-v2/results/realdata
WITHHELD=("$RD/main.json" "$RD/main_before_fix.json" "$RD/pre.json" "$RD/pre_before_fix.json")
for w in "${WITHHELD[@]}"; do
  printf '%s\n' "${list_e[@]}" | grep -qxF "$w" || { echo "withheld file not in the list: $w" >&2; fail=1; }
done
keep=(); for f in "${list_e[@]}"; do
  skip=0; for w in "${WITHHELD[@]}"; do [ "$f" = "$w" ] && skip=1; done
  [ "$skip" -eq 1 ] || keep+=("$f")
done; list_e=("${keep[@]}")
# v1.3.0: UB の追跡済みの results は集計と合成の対照だけであることを名前で確かめる（書き手ごとの値・名簿・記号を写さない）
UBD=experiments/20261223-paper3-ub-cross-day
while IFS= read -r f; do
  case "$f" in
    "$UBD"/results/summary.json|"$UBD"/results/tables.md|"$UBD"/results/provenance.json|"$UBD"/results/selftest.json|\
    "$UBD"/results/timing_synth.json|"$UBD"/results/build_check.json|"$UBD"/results/holdout_check.json|\
    "$UBD"/results/extract_check.json|"$UBD"/results/mutations/*.json|"$UBD"/results/mutations/*.exit) ;;
    "$UBD"/results/*) echo "unexpected UB result file (not on the aggregate list): $f" >&2; fail=1 ;;
  esac
done < <(printf '%s\n' "${list_b[@]}")
for d in "${WHOLE_GAIN[@]}"; do add_dir "$GAIN_REF" "$d" all list_g; done
add_dir "$BRANCH_REF" "$KIT" all list_b
for f in "${PAPER_FILES[@]}"; do list_b+=("$PAPER/$f"); done
while IFS= read -r f; do list_b+=("$f"); done < <(git ls-tree -r --name-only "$BRANCH_REF" -- "$PAPER/figdata")

# 必ずあるはずのもの
for f in experiments/20261113-null-from-shared/scripts/pinned6.py "$KIT/selftest.py" "$KIT/hashes/hashes.py" \
         "$PAPER/main.tex" "$PAPER/supplement.tex"; do
  git cat-file -e "$BRANCH_REF:$f" 2>/dev/null || { echo "required file not in $BRANCH_REF: $f" >&2; fail=1; }
done
git cat-file -e "$MAIN_REF:experiments/20261107-structure-deficit-test/run.sh" 2>/dev/null || { echo "structure-deficit-test missing in $MAIN_REF" >&2; fail=1; }
# シンボリックリンク（mode 120000）は写さない
# v1.2.0: Windows（git-bash）では 1 回の引数が長すぎて git が起動しないので、300 件ずつに分けて呼ぶ
chunked() {  # <array name> <command...>: command に配列を 300 件ずつ付けて繰り返し呼ぶ
  local -n arr="$1"; shift; local i
  for ((i = 0; i < ${#arr[@]}; i += 300)); do "$@" "${arr[@]:i:300}"; done
}
links="$( { chunked list_b git ls-tree -r "$BRANCH_REF" --; chunked list_m git ls-tree -r "$MAIN_REF" --
            chunked list_e git ls-tree -r "$EYE_REF" --; chunked list_g git ls-tree -r "$GAIN_REF" --; } | awk '$1 == "120000" {print $4}')"
[ -z "$links" ] || { echo "symbolic links are not copied:" >&2; echo "$links" >&2; fail=1; }
# 同じパスを 2 つの ref から写さない
dup="$(printf '%s\n' "${list_b[@]}" "${list_m[@]}" "${list_e[@]}" "${list_g[@]}" | sort | uniq -d)"
[ -z "$dup" ] || { echo "path listed twice: $dup" >&2; fail=1; }
[ "$fail" -eq 0 ] || exit 1

# コミット済みの中身を写す（作業ツリーの変更は写らない）
extract() { local ref="$1"; shift; git archive --format=tar "$ref" -- "$@" | tar -x -C "$OUT"; }
chunked list_b extract "$BRANCH_REF"
chunked list_m extract "$MAIN_REF"
chunked list_e extract "$EYE_REF"
chunked list_g extract "$GAIN_REF"
# kit と原稿は短いパスへ
mkdir -p "$OUT/kit" "$OUT/paper"
mv "$OUT/$KIT" "$OUT/kit/symbols"
for f in "${PAPER_FILES[@]}"; do mv "$OUT/$PAPER/$f" "$OUT/paper/$f"; done
mv "$OUT/$PAPER/figdata" "$OUT/paper/figdata"
rm -rf "$OUT/papers"

# 書き換え: 補足の \journalline を空に（行がちょうど 1 つあることを確かめる）
SUP="$OUT/paper/supplement.tex"
[ "$(grep -c '^\\newcommand{\\journalline}{' "$SUP")" = 1 ] || { echo "journalline line not found once" >&2; exit 1; }
python3 -I - "$SUP" <<'PY'
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
s2, n = re.subn(r"^\\newcommand\{\\journalline\}\{.*\}$", r"\\newcommand{\\journalline}{}", s, flags=re.M)
assert n == 1
# このコメントは提出の版の作り方を書いたもので、公開の写しには要らない（状態を書かない）
c = "% The journal line is required in the submitted file only; it is left out of public copies.\n"
assert s2.count(c) == 1, "comment line not found once"
s2 = s2.replace(c, "")
f = "% Online Resource 1 (supplementary information, file ESM_1.pdf) for the manuscript in main.tex.\n"
assert s2.startswith(f), "first comment line not as expected"
s2 = s2.replace(f, "% Online Resource 1 (supplementary information) for the manuscript in main.tex.\n", 1)
open(p, "w", encoding="utf-8", newline="\n").write(s2)  # v1.2.0: LF に固定（Windows で CRLF が入った）
PY

# 書き換え（v1.1.0）: 重みを見る目の自己検査と変異の記録にある作業機のパスの頭（利用者名を含む）
python3 -I - "$OUT" <<'PY'
import glob, os, sys
out = sys.argv[1]
subs = [  # (書き換え前, 後)。JSON の中の Windows のパスは \ が 2 字
    ("/Users/johnd/GSE-prototype-weight-eye", "<checkout>"),
    ("C:\\\\Users\\\\SDS02\\\\GSE-prototype-weight-eye", "<checkout>"),
    ("/Users/SDS02/gse-public-data", "<DATA_DIR>"),
]
files = []
for d in ("experiments/20261122-per-person-weight-eye", "experiments/20261126-per-person-weight-eye-v2"):
    for pat in ("results/v1/selftest.json", "results/hpz2/v1/selftest.json", "results/v1/mutations/w*.json",
                "results/hpz2/v1/mutations/w*.json"):
        files += sorted(glob.glob(os.path.join(out, d, pat)))
assert len(files) == 30, len(files)
n = 0
for p in files:
    s = open(p, encoding="utf-8").read()
    t = s
    for a, b in subs:
        t = t.replace(a, b)
    assert t != s, p
    n += sum(s.count(a) for a, _ in subs)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
print("rewrote local paths: %d places in %d files" % (n, len(files)))
# 投稿先と査読の状態の記述を外す（どちらもちょうど 1 回当たること）
p = os.path.join(out, "experiments/20261122-per-person-weight-eye/conditions.md")
s = open(p, encoding="utf-8").read()
mark = "［公開の写しでは投稿先と査読の状態の記述を外した］"
for a, b in (("論文 3（投稿済み）の続きの別の研究", "論文 3 " + mark + "の続きの別の研究"),
             ("論文 3 は UMUAI で不採録になった（2026-11-25・\"lack sufficient depth\"）。", mark)):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("removed the venue and review status from the weight-eye conditions (2 places)")
# v1.2.0: 2 つの事後の試験の条件の 3 行目にある投稿先の名（"MBR 版の" と作業記録のパス "revision-mbr"）を伏せる
vmark = "［公開の写しでは投稿先の名を外した］"
for d, rnd in (("experiments/20261217-paper3-empirical-bayes-shrinkage", "round-1"),
               ("experiments/20261217-paper3-ratio-same-smoothing", "round-2")):
    p = os.path.join(out, d, "conditions.md")
    s = open(p, encoding="utf-8").read()
    for a, b in (("論文 3 の MBR 版の attack-me", "論文 3 の" + vmark + "attack-me"),
                 ("`attack-me/revision-mbr/" + rnd + "/verdict.md`", "`attack-me/" + vmark + "/" + rnd + "/verdict.md`")):
        assert s.count(a) == 1, (d, a)
        s = s.replace(a, b)
    if rnd == "round-1":  # 9 行目の「MBR の読者」も投稿先の名なので、読者の分野の語に替える
        a = "MBR の読者の標準"
        assert s.count(a) == 1, (d, a)
        s = s.replace(a, "行動科学の計量の読者の標準" + vmark)
    assert "MBR" not in s and "mbr" not in s, d
    open(p, "w", encoding="utf-8", newline="\n").write(s)
print("removed the venue name from the conditions of the two post hoc checks (2 places each)")
# v1.3.0: UB の run.sh の zip の既定の場所（作業機の Drive のパス・利用者の作業の名を含む）と、notes の見出しの投稿先の名
d = os.path.join(out, "experiments/20261223-paper3-ub-cross-day")
p = os.path.join(d, "run.sh")
s = open(p, encoding="utf-8").read()
lines = [l for l in s.split("\n") if l.startswith(': "${UB_ZIP:=')]
assert len(lines) == 1 and "UB_keystroke_dataset.zip" in lines[0], lines
s = s.replace(lines[0], ': "${UB_ZIP:=$DATA_DIR/UB_keystroke_dataset.zip}"')
assert "G:/" not in s and "\u30de\u30a4\u30c9\u30e9\u30a4\u30d6" not in s
open(p, "w", encoding="utf-8", newline="\n").write(s)
p = os.path.join(d, "notes.md")
s = open(p, encoding="utf-8").read()
for r in ("3", "4"):
    a = "attack-me revision-jowr round " + r + " の後"
    assert s.count(a) == 1, a
    s = s.replace(a, "attack-me " + vmark + " round " + r + " の後")
assert "jowr" not in s.lower()
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("UB: replaced the local zip path in run.sh and removed the venue name from notes.md (2 places)")
PY

export TZ=UTC0
# GSE の git の来歴（GSE は非公開なので、各ファイルを最初と最後に入れたコミットの時刻と id を表にする）
row() {  # <ref> <path in GSE> <path in release>
  local first last
  first="$(git log "$1" --diff-filter=A --follow --format='%H%x09%cd' --date=format-local:'%Y-%m-%dT%H:%M:%SZ' -- "$2" | tail -1)"
  last="$(git log "$1" -1 --format='%H%x09%cd' --date=format-local:'%Y-%m-%dT%H:%M:%SZ' -- "$2")"
  [ -n "$first" ] && [ -n "$last" ] || { echo "no commit found for $2" >&2; exit 1; }
  printf '%s\t%s\t%s\t%s\n' "$3" "$2" "$first" "$last"
}
{
  printf 'path\tgse_path\tfirst_commit\tfirst_commit_utc\tlast_commit\tlast_commit_utc\n'
  for f in "${list_b[@]}"; do
    case "$f" in
      "$KIT"/*) rel="kit/symbols/${f#$KIT/}" ;;
      "$PAPER"/*) rel="paper/${f#$PAPER/}" ;;
      *) rel="$f" ;;
    esac
    row "$BRANCH_REF" "$f" "$rel"
  done
  for f in "${list_m[@]}"; do row "$MAIN_REF" "$f" "$f"; done
  for f in "${list_e[@]}"; do row "$EYE_REF" "$f" "$f"; done
  for f in "${list_g[@]}"; do row "$GAIN_REF" "$f" "$f"; done
} | sort > "$OUT/gse-commits.tsv.tmp"
{ head -1 <(printf 'path\tgse_path\tfirst_commit\tfirst_commit_utc\tlast_commit\tlast_commit_utc\n'); grep -v '^path	' "$OUT/gse-commits.tsv.tmp"; } > "$OUT/gse-commits.tsv"
rm "$OUT/gse-commits.tsv.tmp"
printf 'ref\tcommit\nbranch\t%s\nmain\t%s\nweight-eye\t%s\ngain-source\t%s\n' "$(git rev-parse "$BRANCH_REF")" "$(git rev-parse "$MAIN_REF")" \
  "$(git rev-parse "$EYE_REF")" "$(git rev-parse "$GAIN_REF")" > "$OUT/gse-source.tsv"
echo "copied $(( ${#list_b[@]} + ${#list_m[@]} + ${#list_e[@]} + ${#list_g[@]} )) files into $OUT"
