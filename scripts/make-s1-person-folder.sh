#!/usr/bin/env bash
# make-s1-person-folder.sh — 段 1 の 3 名向けの配布物を 1 人ぶん作る（人ごとのファイル＝手跡の割付の表を置く）。
#
# 前提: `experiments/20260801-controlled-friction-task/make-common-app-zip.sh --mode s1 --audience participants
#   --tag <版> --config <送り先>` で共通のフォルダ（dist/_s1_participants/S1_実施用_{macOS,Windows}）を作ってある。
#
# 使い方:
#   bash scripts/make-s1-person-folder.sh --os macos|windows --pid P0xx --seed <u64> --start-date YYYY-MM-DD \
#        --early-min <日> --early-max <日> --late-days <日> --consent <段 1 の同意文書> [--out <置き場>]
#
# すること:
#   1. 共通のフォルダを <置き場>/<P-ID>/S1_実施用_<OS> へ写す（macOS は ditto で署名を保つ）。
#   2. gse-handmark-table で割付の表と .sha256 をその根に作る（段 1 の開始日 = --start-date の現地の日）。
#   3. zip にする（macOS は ditto・Windows は make-participant-zip.sh で UTF-8 の印を立てる）。
#   4. 段 1 の門 check-s1-release-readiness.sh --audience participants を、その zip 1 つで通す（片方の OS）。
#   5. 種・開始日・表の SHA-256 を 1 行で出す（研究者の台帳に写す。P-ID は配布物の中には書かない）。
#
# 日の番号: アプリは現地時刻の 4:00 で日を区切る（eh3::local_day）。開始日 D の 4:00 から翌日の 4:00 までが
#   1970-01-01 からの日数 D になる（日付の差をそのまま使う）。
# どこから回すか: 配る版のタグと同意の版の定数を持つチェックアウト（3 名の版は枝 `release/s1-n3-2-rc`）から回す。
#   段 1 の門はこの台本と同じチェックアウトのソースとタグを読むので、本人の線（`feature/s1-v050`・定数
#   `s1-self-trial-1`）から回すと [2]・[3] が赤になる（2026-12-07 に試して確かめた）。共通のフォルダも同じ
#   チェックアウトの組み立てで作る。
# 限界: 表はこのチェックアウトのソースの gse-handmark-table で作る（配る版のタグと生成の仕組みが同じことは見ない）。
set -euo pipefail

die() { echo "[make-s1-person-folder] ✗ $*" >&2; exit 1; }
note() { echo "[make-s1-person-folder] $*"; }

OS_=""; PID=""; SEED=""; START=""; EMIN=""; EMAX=""; LATE=""; CONSENT=""; OUT=""
while [ $# -gt 0 ]; do
  case "$1" in
    --os|--pid|--seed|--start-date|--early-min|--early-max|--late-days|--consent|--out)
      [ $# -ge 2 ] || die "$1 に値がありません"
      case "$1" in
        --os) OS_="$2" ;; --pid) PID="$2" ;; --seed) SEED="$2" ;; --start-date) START="$2" ;;
        --early-min) EMIN="$2" ;; --early-max) EMAX="$2" ;; --late-days) LATE="$2" ;;
        --consent) CONSENT="$2" ;; --out) OUT="$2" ;;
      esac
      shift 2 ;;
    -h|--help) sed -n '1,22p' "$0"; exit 0 ;;
    *) die "知らない引数: $1" ;;
  esac
done

case "$OS_" in macos) OSN=macOS ;; windows) OSN=Windows ;; *) die "--os は macos か windows" ;; esac
[[ "$PID" =~ ^P[0-9]{3}$ ]] || die "--pid は P と 3 桁（例 P021）"
[[ "$SEED" =~ ^[0-9]+$ ]] || die "--seed は 0 以上の整数"
[[ "$START" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || die "--start-date は YYYY-MM-DD"
for v in "$EMIN" "$EMAX" "$LATE"; do [[ "$v" =~ ^[0-9]+$ ]] || die "--early-min・--early-max・--late-days は整数"; done
[ -f "$CONSENT" ] || die "同意文書がありません: $CONSENT"

CALL_DIR="$(pwd)"
abs_ () { case "$1" in /*) printf '%s' "$1" ;; *) printf '%s/%s' "$CALL_DIR" "$1" ;; esac; }
CONSENT="$(abs_ "$CONSENT")"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$REPO/experiments/20260801-controlled-friction-task/dist/_s1_participants/S1_実施用_${OSN}"
OUT="$(abs_ "${OUT:-$REPO/experiments/20260801-controlled-friction-task/dist/_s1_persons}")"
[ -d "$SRC" ] || die "共通のフォルダがありません: ${SRC}（先に make-common-app-zip.sh --mode s1 --audience participants）"
[ "$(cat "$SRC/s1.mode" 2>/dev/null)" = "audience=participants" ] || die "共通のフォルダの s1.mode が audience=participants でない"

DAY=$(python3 -c 'import datetime,sys;print((datetime.date.fromisoformat(sys.argv[1])-datetime.date(1970,1,1)).days)' "$START") \
  || die "--start-date を日に直せません"

DEST_PARENT="$OUT/$PID"
DEST="$DEST_PARENT/S1_実施用_${OSN}"
ZIP="$DEST_PARENT/S1_実施用_${OSN}.zip"
[ ! -e "$DEST" ] && [ ! -e "$ZIP" ] || die "すでにあります（配った表を上書きしない）: $DEST か $ZIP"
mkdir -p "$DEST_PARENT"

# 1. 写す
if [ "$OS_" = macos ]; then
  ditto "$SRC" "$DEST" || die "写せません"
  codesign --verify --strict "$DEST/gse-next.app" || die "写した後に署名が壊れました"
else
  cp -R "$SRC" "$DEST" || die "写せません"
fi

# 2. 割付の表
SHA=$(cargo run -q --manifest-path "$REPO/src-tauri/Cargo.toml" --bin gse-handmark-table -- \
        --seed "$SEED" --s1-start-day "$DAY" --early-min "$EMIN" --early-max "$EMAX" \
        --late-days "$LATE" --out "$DEST") || die "割付の表を作れません"
[ -f "$DEST/handmark_assignment.json" ] && [ -f "$DEST/handmark_assignment.sha256" ] || die "表か .sha256 ができていない"

# 3. zip
if [ "$OS_" = macos ]; then
  ( cd "$DEST_PARENT" && ditto -c -k --sequesterRsrc --keepParent "S1_実施用_macOS" "S1_実施用_macOS.zip" ) || die "zip にできません"
  zip -d "$ZIP" "__MACOSX/*" > /dev/null 2>&1 || true
else
  bash "$REPO/scripts/make-participant-zip.sh" "$DEST" "$ZIP" > /dev/null || die "zip にできません"
fi

# 4. 段 1 の門（この 1 人ぶん・片方の OS）
bash "$REPO/scripts/check-s1-release-readiness.sh" --audience participants --consent "$CONSENT" \
  --dist "$ZIP" --os-only "$OS_" || die "段 1 の門が赤い（$ZIP を配らない）"

# 5. 台帳の 1 行
LATE_START=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["late_start_day"])' "$DEST/handmark_assignment.json")
note "できました: $ZIP"
printf 'LEDGER\t%s\t%s\tseed=%s\tstart=%s(day %s)\tlate_start_day=%s\tsha256=%s\n' \
  "$PID" "$OS_" "$SEED" "$START" "$DAY" "$LATE_START" "$SHA"
