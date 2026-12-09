#!/usr/bin/env bash
# ★ **全員共通**のアプリ配布物を組む（Drive の「アプリダウンロードリンク」に置くもの）。
#   ⚠️ `--mode s1` だけは例外で、段 1 の配布物である（共通の Drive に置かない）。
#
# 使い方:
#   ./make-common-app-zip.sh [--mode g1|o1|s1] [--audience self|participants] [--tag vX.Y.Z] [--config <g1-submit.json>]
#                            [--o1-ref <O1 の受け口の設定>]
#   （`--mode o1|s1` では `--config` の中身が O1 の受け口の設定と JSON で一致しなければ止める・2026-12-09。
#    `--o1-ref` を省くと、本線のチェックアウト（git の共通ディレクトリの親）の `Form_O1/o1_submit.json` と比べる。
#    この設定は git に無く本線のチェックアウトにだけあるので、無ければ止める）
#   （`--audience` は `--mode s1` でだけ渡し、s1 では必須。本人用と 3 名向けを黙って取り違えない）
#   → dist/_common/G1_実施用_macOS.zip   ← ★ Drive に置くのはこれ 1 個
#     dist/_common/G1_実施用_Windows.zip
#   ./make-common-app-zip.sh --selftest   # ★ macOS 無しでモード分岐だけ検査する
#
# ============================================================================
# ⚠️★★ `--mode` について（★ 既定は g1。⚠️ 引数を付けない呼び出しは**今までと同じ物**を作る）
# ============================================================================
#   g1 … G1 統制タスク実験（70 分・1 回きり）。マーカーは `g1.mode`。
#   o1 … ★ O1 (R3-a) ふだんの作業の長期記録（数日〜数週間・常時記録）。マーカーは `o1.mode`。
#   s1 … 段 1（ADR-043）。O1 の器の上で問いを出す。`--audience` で本人の試し（self・R5）と
#        3 名向け（participants・同意 s1-n3-2）を分ける。
#        マーカーは `o1.mode`（0 バイト）と `s1.mode`（中身 `audience=<self|participants>` の 1 行）。
#        README は self が O1 のもの、participants が段 1 のもの（`dist-readme-*-s1.txt`）。
#        launcher は `launch-s1-windows.bat`（プローブを止める環境変数を付けない）。
#        出力先は self が `dist/_common`、participants が `dist/_s1_participants`（本人用を上書きしない）。
#        配る前に `scripts/check-s1-release-readiness.sh --audience <同じ値> --dist <フォルダ>` を通す。
#        participants は人ごとのフォルダに手跡の割付の表を置いてから通す（`make-s1-person-folder.sh`）
#        （`.steering/20261107-gse-m5-s1-replay-gate/` の判断 9・10、`.steering/20261207-s1-participants-build/`）。
#
#   ⚠️★★★ **README を流用しない。** G1 は「70 分の 1 回きりのセッション」、
#     O1 は「実業務の常時記録」であり、被験者がやることが違う
#     （O1 には課題ページが無く、代わりに**毎日の自動起動**が要る）。
#   ⚠️★ O1 の被験者向け文面は **2026-09-02 に承認済み**（★ 以前は `【ドラフト・未承認】` だった）。
#     ★ 本スクリプトは承認の有無を判定できないので、**警告を出して続行**する
#       （止めると配布物を作って検算することすらできなくなる）。
#
#   ⚠️★★★ **`g1-submit.json` はファイル名を変えない。** O1 でも `g1-submit.json` のままである。
#     ★ 行き先は中身（endpoint / secret）で決まる（`Form_O1/GSE_O1_Submit.gs` 配備手順 6）。
#     ⚠️ 名前を変えると端末側（`submission.rs`）が読めなくなる。
#
# ============================================================================
# ⚠️★★ `make-distribution.sh` との違い（★ 混同しないこと）
# ============================================================================
#   make-distribution.sh … **被験者 1 人ぶん**。課題ページ (blockNN.html) が入る。割付が要る。
#   このスクリプト        … **全員共通**。⚠️ **課題ページを入れない**。割付は要らない。
#
#   ★ 課題ページを共通側に入れてはならない。入れると全員が同じ課題を持つことになり、
#     被験者ごとの割付が壊れる (`decisions.md` D-1)。
#
# ============================================================================
# ⚠️★★ なぜ zip なのか（フォルダのまま Drive に置かない理由）
# ============================================================================
#   ★ **Drive はパーミッションを保存しない。** 2026-08-07 に実測:
#     Drive から落とした 4 件がすべて `-rw-rw-r--`（元は `-rw-r--r--`）＝
#     保存されたのではなく**後から一律に付け直されている**。
#   ⚠️ `.app` は `Contents/MacOS/` の 7 ファイルが**実行ビットに依存**する。
#     → フォルダのまま置いて「フォルダをダウンロード」させると、
#       ★ **実行ビットの落ちた `.app`** が届く。
#   ★ 単一ファイルの zip なら Drive はただのバイト列として配る（dmg が byte 一致で実測済み）ので、
#     zip 内部に記録された実行ビットごと届く。
#
# ⚠️★ `.app` は **dmg から取り出してフォルダに入れた状態**で固める。
#   ドラッグ工程を残すと、被験者は dmg から直接起動して **G1 モードにならない**
#   （2026-08-07 に実機で発生。`decisions.md` D-9）。

set -euo pipefail
shopt -s nullglob
cd "$(dirname "$0")"

HERE="$(pwd)"
REPO="$(cd ../.. && pwd)"
# ★ 自分自身の絶対パス。⚠️ `$0` のままだと selftest が自分を呼べない
#   （`cd` 済みなので `$0` は "make-common-app-zip.sh" になり、PATH から探されて失敗する）。
SELF="$HERE/$(basename "$0")"
TAG="v0.1.24"
CONFIG="$REPO/g1-submit.json"
MODE=g1
S1_AUDIENCE=""
SELFTEST=0
SELFTEST_DUMP=0
O1_REF=""
CHECK_CONFIG_ONLY=0

die() { echo "[make-common-app-zip] ✗ $*" >&2; exit 1; }
note() { echo "[make-common-app-zip] $*"; }

# 2 つの JSON の設定が同じ中身か（キーの順・改行の違いは問わない）。★ 値は 1 文字も出さない。
# 終了コード: 0 = 一致 / 1 = 不一致 / 2 = 読めない
config_same_json() {
  python3 - "$1" "$2" <<'PY'
import json, sys
try:
    a = json.load(open(sys.argv[1], encoding="utf-8"))
    b = json.load(open(sys.argv[2], encoding="utf-8"))
except Exception:
    sys.exit(2)
sys.exit(0 if a == b else 1)
PY
}

while [ $# -gt 0 ]; do
  case "$1" in
    # ⚠️★ 値なしで渡されたときに `shift 2` を踏むと、`set -e` で**出力ゼロの exit 1**になり
    #   原因が画面に出ない（★ `sync-session.sh` と同じ形にする）。
    --mode)   [ $# -ge 2 ] || die "--mode に値がありません（g1 / o1 / s1）"; MODE="$2"; shift 2 ;;
    --tag)    [ $# -ge 2 ] || die "--tag に値がありません"; TAG="$2"; shift 2 ;;
    --audience) [ $# -ge 2 ] || die "--audience に値がありません（self / participants）"; S1_AUDIENCE="$2"; shift 2 ;;
    --config) [ $# -ge 2 ] || die "--config に値がありません"; CONFIG="$2"; shift 2 ;;
    --o1-ref) [ $# -ge 2 ] || die "--o1-ref に値がありません"; O1_REF="$2"; shift 2 ;;
    # ★ selftest が子プロセスとして呼ぶ内部フラグ（送り先の検査〔1・1b〕だけを通して終わる）。
    --check-config-only) CHECK_CONFIG_ONLY=1; shift ;;
    --selftest) SELFTEST=1; shift ;;
    # ★ selftest が子プロセスとして呼ぶ内部フラグ（同梱ファイルの一覧を出して終わる）。
    --selftest-dump) SELFTEST_DUMP=1; shift ;;
    -h|--help) sed -n '1,60p' "$0"; exit 0 ;;
    *) die "知らない引数: $1" ;;
  esac
done

# --- 0. モードごとの持ち物（★ ここが単一の真実源）------------------------------
# ⚠️★ 「どのファイルを入れるか」を 1 か所にまとめる。★ 散らすと片方のモードだけ
#   直して**もう片方に古いものが残る**（このプロジェクトが繰り返している事故の型）。
case "$MODE" in
  g1)
    LABEL="G1"
    MAC_README_SRC="$HERE/dist-readme-macos.txt"
    WIN_README_SRC=""                       # ★ G1 の Windows には README を入れていない（従来どおり）
    WIN_LAUNCHER_SRC="$HERE/launch-g1-windows.bat"
    WIN_LAUNCHER_DST="launch-g1-windows.bat"
    ;;
  o1)
    LABEL="O1"
    MAC_README_SRC="$HERE/dist-readme-macos-o1.txt"
    WIN_README_SRC="$HERE/dist-readme-windows-o1.txt"
    WIN_LAUNCHER_SRC="$HERE/launch-o1-windows.bat"
    # ★ 被験者がダブルクリックするもの。⚠️ README の【1】【3】と**同じ名前**であること
    #   （下の検査が突き合わせる）。
    WIN_LAUNCHER_DST="GSE_起動.bat"
    ;;
  s1)
    # ★ 本人の試し（self）は README を O1 と同じ物にする（判断 10）。3 名向け（participants）は段 1 の README
    #   （研究者 2026-12-07・`.steering/20261207-s1-participants-build/` 判断 1）。
    LABEL="S1"
    case "$S1_AUDIENCE" in
      self)
        MAC_README_SRC="$HERE/dist-readme-macos-o1.txt"
        WIN_README_SRC="$HERE/dist-readme-windows-o1.txt"
        ;;
      participants)
        MAC_README_SRC="$HERE/dist-readme-macos-s1.txt"
        WIN_README_SRC="$HERE/dist-readme-windows-s1.txt"
        ;;
      *) die "--mode s1 では --audience に self か participants を渡すこと（受け取った値: '$S1_AUDIENCE'）" ;;
    esac
    WIN_LAUNCHER_SRC="$HERE/launch-s1-windows.bat"
    WIN_LAUNCHER_DST="GSE_起動.bat"
    ;;
  *)
    die "--mode は g1 / o1 / s1 です（受け取った値: '$MODE'）"
    ;;
esac
[ "$MODE" = s1 ] || [ -z "$S1_AUDIENCE" ] || die "--audience は --mode s1 でだけ使います（--mode $MODE に渡された）"

# ★ モードに依らず使うもの。⚠️ **「両方の配布物に入る」ではない**（code-reviewer LOW・2026-08-28）:
#   `MAC_SETUP_SRC` は macOS 側だけ、`PUBKEY_SRC` は Windows 側だけに入る
#   （★ macOS は鍵を `.app` の中に持つ。selftest #7b がこの非対称を検査している）。⚠️★★ **変数にする**（E-5・2026-08-28）:
#   ★ 旧版は `--selftest-dump` の中に実パスを**もう一度リテラルで**書いていたので、
#     ⚠️ 本文の `cp` を変えても dump が古いままになりえた（★ ずれても誰も気づかない）。
#   → ★ dump も本文も**この変数だけ**を見る。
MAC_SETUP_SRC="$HERE/初回セットアップ_mac.sh"
PUBKEY_SRC="$REPO/src-tauri/resources/pubkey.txt"
# ⚠️★ 同梱物の単一の真実源。★ `--selftest` の 1 番は「**この表に載ったファイルが実在するか**」を見る。
#   ⚠️ **`cp` 文との対応までは見ていない**（★ `$CONFIG` や `$CACHE/gse-*.exe` は表の外にある）。
MANIFEST=( "$MAC_README_SRC" "$WIN_LAUNCHER_SRC" "$MAC_SETUP_SRC" "$PUBKEY_SRC" )
[ -n "$WIN_README_SRC" ] && MANIFEST+=( "$WIN_README_SRC" )

# ★ macOS の README が**被験者を守る文言**を落としていないことを機械で確かめる（下の検査で使う）。
#   ⚠️★ 表記ゆれで検査が空回りしないよう、**README 側の文言をこの表に合わせる**こと
#     （2026-08-08 に「壊れてはいません」と書いて grep が 0 件になった）。
#   ★ 共通の 4 語は Gatekeeper の経路が同じなので O1 でも必要である。
# ⚠️★★ **配列で持つ**（code-reviewer 指摘・2026-08-28）。
#   ★ 旧版は `|` 区切りの文字列を `IFS='|'` + **クォート無し展開**で回していた。
#     ⚠️ 冒頭で `shopt -s nullglob` が有効なので、将来 `*` `?` `[` を含む語
#     （例:「[注意]」）を足すと **その語が黙って消えて検査が空振りする**。
#     ★ このファイル自身が繰り返し警戒している「見えないまま緑になる」経路そのもの。
# ⚠️★★★ 「書類」フォルダの許可（2026-09-01 追加）。
#   ★ 記録の保存先は `~/Documents/GSE-sessions` / `~/Documents/GSE-submissions` なので、
#     macOS は初回に TCC の許可を求める。⚠️ **許可しないと記録が正しい場所に保存されず、提出できない。**
#     ★ 正確には「空になる」のではない —— `logger.rs:1108-1127` の `open_log_target()` は
#       primary に書けないと `$TMPDIR/GSE-sessions/<pid>_<file>` へ**退避**して
#       `LogStatus::Fallback` を UI に出す。⚠️ つまり **誰も見ない場所に溜まり、提出だけが落ちる**。
#       (★ 当初 README に「空になります」と書いたが実装と違ったので訂正した・code-reviewer 指摘)
#   ⚠️ 実測（2026-09-01）: 被験者が読む 3 本（`dist-readme-macos-o1.txt` /
#     `dist-readme-macos.txt` / `participant-guide.md`）はいずれも **grep 0 件**で、
#     研究者向けの `docs/participant-setup-guide.md` だけが触れていた。
#     ★ つまり **O1 の配布物も 0 件**であり、被験者は案内の無いダイアログに出くわす。
#   → ★ 消えたら赤にする（`.steering/20260819-mac-build-distribution-zips/decisions.md:99-103`）。
README_MUST_COMMON=( "研究者と一緒に" "壊れていません" "ゴミ箱に入れないで" "ターミナルの窓へドラッグ" '"書類" フォルダ内のファイルにアクセス' )
# ⚠️★ O1 固有。★ 「毎日動いていること」と「いつでも止められること」が落ちると、
#   O1 は (a) 記録が空の日ができ (b) 同意文書 §4 の約束が配布物から消える。
README_MUST_O1=( "自動的に立ち上がる" "すぐ止められます" "時間帯を指定して削除" "記録していません" "48 時間" )
README_MUST_NOT=( "右クリック" "開発元を確認できません" )
# ★ 段 1（3 名向け）固有。消してはいけない印と人ごとの表、問いとしおりの説明の在りか（2026-12-07）。
README_MUST_S1=( "s1.mode" "handmark_assignment.json" "同意の説明" )

# ★ 内部ダンプ: このモードで同梱するファイルの実パスを 1 行ずつ出す。
#   ⚠️ ★ ここが `--selftest` の 1 番の検査対象である（★ 表と実体のずれを捕まえる）。
if [ "$SELFTEST_DUMP" -eq 1 ]; then
  printf '%s\n' "${MANIFEST[@]}"
  exit 0
fi

# ⚠️★ O1 の被験者向け文面は **2026-09-02 に研究者が承認した**（★ Gatekeeper が B 型であることを
#   実機で踏んで確認したうえでの承認）。★ 本関数は**番兵として残す** ——
#   ⚠️ 万一ドラフト表示が戻ったら、配布物を作る時点で気づけるようにする。
readme_draft_warn () {
  [ "$MODE" = o1 ] || [ "$MODE" = s1 ] || return 0
  if grep -q "【ドラフト・未承認】" "$MAC_README_SRC" "$WIN_README_SRC" 2>/dev/null; then
    note "⚠️★★ ${MODE} の README はまだ **ドラフト（未承認）** です。研究者の承認まで被験者に配らないこと（段 1 の門の [4] が赤にする）。"
  fi
}

# --- 0b. ★ selftest（⚠️ macOS が無い機械で「モード分岐が壊れていないか」だけ測る）------
#   ⚠️ ★ 限界を隠さない: ここで測れるのは **持ち物の表と README の文言**だけである。
#     `ditto` / `hdiutil` / `codesign` を要する工程は 1 つも実行していない。
#     ★ したがって「selftest が緑 = 配布物が作れる」ではない。
if [ "$SELFTEST" -eq 1 ]; then
  sp=0; sf=0
  ok_()  { echo "  ✅ $*"; sp=$((sp+1)); }
  ng_()  { echo "  ❌ $*"; sf=$((sf+1)); }
  echo "=== make-common-app-zip --selftest（★ モード分岐と README 文言だけ）==="

  # 1. 両モードの持ち物が実在するか
  for m in g1 o1 s1:self s1:participants; do
    margs=(--mode "${m%%:*}"); [ "$m" = "${m#*:}" ] || margs+=(--audience "${m#*:}")
    out=$(bash "$SELF" "${margs[@]}" --selftest-dump 2>/dev/null) || { ng_ "$m: 持ち物を取り出せない"; continue; }
    missing=""
    while IFS= read -r f; do
      [ -n "$f" ] || continue
      [ -f "$f" ] || missing="$missing $f"
    done <<< "$out"
    if [ -z "$missing" ]; then ok_ "$m: 同梱するファイルが全部ある"; else ng_ "$m: 無いファイル:$missing"; fi
  done

  # 2. ⚠️ 知らないモードは受け付けない
  if bash "$SELF" --mode g2 --selftest-dump > /dev/null 2>&1; then
    ng_ "知らない --mode を受け付けてしまう"
  else
    ok_ "知らない --mode を拒否する"
  fi
  # 2b. 段 1 の --audience（本人用と 3 名向けを黙って取り違えない・2026-12-07）。
  if bash "$SELF" --mode s1 --selftest-dump > /dev/null 2>&1; then
    ng_ "s1: --audience なしを受け付けてしまう（黙ってどちらかの配布物ができる）"
  else
    ok_ "s1: --audience なしを拒否する"
  fi
  if bash "$SELF" --mode s1 --audience everyone --selftest-dump > /dev/null 2>&1; then
    ng_ "s1: 知らない --audience を受け付けてしまう"
  else
    ok_ "s1: 知らない --audience を拒否する"
  fi
  if bash "$SELF" --mode o1 --audience participants --selftest-dump > /dev/null 2>&1; then
    ng_ "o1: --audience を受け付けてしまう（段 1 でない配布物に段 1 の宛先を渡せる）"
  else
    ok_ "o1: --audience を拒否する"
  fi
  # 2c. 段 1 の README（3 名向け）: 共通の語・O1 の語・launcher 名・pubkey の非対称・旧版の案内・
  #     段 1 で消してはいけないファイル（s1.mode・手跡の割付の表）・同意文書への案内。
  s1m="$HERE/dist-readme-macos-s1.txt"; s1w="$HERE/dist-readme-windows-s1.txt"
  miss=""
  for p in "${README_MUST_COMMON[@]}"; do grep -q "$p" "$s1m" 2>/dev/null || miss="$miss 「${p}」"; done
  for r in "$s1m" "$s1w"; do
    for p in "${README_MUST_O1[@]}" "${README_MUST_S1[@]}"; do grep -q "$p" "$r" 2>/dev/null || miss="$miss $(basename "$r"):「${p}」"; done
  done
  # 旧版の案内は macOS の README だけに当てる（Windows の「タスクバーを右クリック」は正しい案内・5 番と同じ）。
  for p in "${README_MUST_NOT[@]}"; do ! grep -q "$p" "$s1m" 2>/dev/null || miss="$miss $(basename "$s1m"):旧版「${p}」"; done
  grep -q "GSE_起動.bat" "$s1w" 2>/dev/null || miss="$miss launcher 名"
  ! grep -q "pubkey.txt" "$s1m" 2>/dev/null || miss="$miss macOS に pubkey.txt"
  grep -q "pubkey.txt" "$s1w" 2>/dev/null || miss="$miss Windows に pubkey.txt が無い"
  if [ -z "$miss" ]; then ok_ "s1: 3 名向けの README（両 OS）の文言がそろう"; else ng_ "s1: 3 名向けの README の欠け:$miss"; fi

  # 3. README の文言（★ 共通 4 語）
  for m in g1 o1; do
    case "$m" in
      g1) r="$HERE/dist-readme-macos.txt" ;;
      o1) r="$HERE/dist-readme-macos-o1.txt" ;;
    esac
    miss=""
    for p in "${README_MUST_COMMON[@]}"; do
      grep -q "$p" "$r" 2>/dev/null || miss="$miss 「${p}」"
    done
    if [ -z "$miss" ]; then ok_ "$m: macOS README に共通の ${#README_MUST_COMMON[@]} 語がある"; else ng_ "$m: 欠けている語:$miss"; fi
  done

  # 4. ★ O1 固有の語（★ G1 の README には**無くてよい**ことも測る = 流用の検出）
  miss=""
  for p in "${README_MUST_O1[@]}"; do
    grep -q "$p" "$HERE/dist-readme-macos-o1.txt" 2>/dev/null || miss="$miss 「${p}」"
  done
  if [ -z "$miss" ]; then ok_ "o1: macOS README に O1 固有の語がある"; else ng_ "o1: 欠けている語:$miss"; fi

  miss=""
  for p in "${README_MUST_O1[@]}"; do
    grep -q "$p" "$HERE/dist-readme-windows-o1.txt" 2>/dev/null || miss="$miss 「${p}」"
  done
  if [ -z "$miss" ]; then ok_ "o1: Windows README に O1 固有の語がある"; else ng_ "o1: 欠けている語:$miss"; fi

  # 5. ⚠️ 旧版の案内が戻っていないこと
  for r in "$HERE/dist-readme-macos.txt" "$HERE/dist-readme-macos-o1.txt"; do
    bad=""
    for p in "${README_MUST_NOT[@]}"; do
      ! grep -q "$p" "$r" 2>/dev/null || bad="$bad 「${p}」"
    done
    if [ -z "$bad" ]; then ok_ "$(basename "$r"): 旧版の案内が無い"; else ng_ "$(basename "$r"): 旧版が残っている:$bad"; fi
  done

  # 6. ★★ README が案内する launcher 名と、実際に入れる名前が一致するか
  #    ⚠️ ずれると被験者は**存在しないファイルを探す**（★ 実害が出るのは配った後）。
  if grep -q "GSE_起動.bat" "$HERE/dist-readme-windows-o1.txt" 2>/dev/null; then
    ok_ "o1: Windows README の launcher 名が配布物と一致する（GSE_起動.bat）"
  else
    ng_ "o1: Windows README が案内する launcher 名が配布物と食い違う"
  fi

  # 7. ⚠️★★★ マーカーを取り違えていないこと（★ 両方入ると lib.rs が起動を拒否する）
  if grep -q ': > "$M/o1.mode"' "$SELF" && grep -q ': > "$M/g1.mode"' "$SELF"; then
    ok_ "両モードのマーカー書き出しが別々に存在する"
  else
    ng_ "マーカーの書き出しが見つからない（★ ゲートの検査対象でもある）"
  fi
  # 7c. 段 1: 本人用の印を macOS と Windows の両方に、段 1 の分岐の中でだけ書く（判断 9・10）。
  #     ★ O1 の門と段 1 の門が `[ "$MODE" = s1 ] &&` の形で見分けるので、形を崩すと両方の門が赤になる。
  #     ⚠️ 探す行は実行時に組み立てる（書き出しの形をこの行に書くと、門がこの検査の行を書き出しと数える）。
  s1_line_ () { printf '[ "$MODE" = s1 ] && printf %s%s%s %s > "$%s/s1%s"' "'" '%s\n' "'" '"audience=${S1_AUDIENCE}"' "$1" '.mode'; }
  self_trim="$(sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//' "$SELF")"
  if grep -qxF -- "$(s1_line_ M)" <<< "$self_trim" && grep -qxF -- "$(s1_line_ W)" <<< "$self_trim"; then
    ok_ "s1: 段 1 の印（audience=<--audience の値>）を macOS と Windows の両方に段 1 の分岐で書く"
  else
    ng_ "s1: 段 1 の印の書き出しが見つからない（★ 段 1 の門の検査対象でもある）"
  fi
  # 7d. 段 1 の launcher はプローブを止める環境変数を付けない（計画の判断 6）。
  #     ★ 語は実行時に連結する（このファイル自身に一致させない）。
  dp_word="$(printf '%s%s' 'GSE_DISABLE' '_PROBES')"
  s1_bat_bad () { tr -d '\r' < "$1" | grep -viE '^[[:space:]]*(rem([[:space:]]|$)|::)' | grep -qiF "$dp_word"; }
  if s1_bat_bad "$HERE/launch-s1-windows.bat"; then
    ng_ "s1: 段 1 の launcher がプローブを止める環境変数を付けている"
  else
    ok_ "s1: 段 1 の launcher はプローブを止める環境変数を付けない"
  fi
  ctl_bat="$(mktemp)"; ctl_bat2="$(mktemp)"
  printf 'set %s=1\r\n' "$dp_word" > "$ctl_bat"
  printf 'rem set %s=1\r\n' "$dp_word" > "$ctl_bat2"
  ctl_bat3="$(mktemp)"
  # ★ Windows の環境変数は大文字小文字を区別しない（2026-11-07 点検 両者一致）。小文字の対照。
  printf 'set %s=1\r\n' "$(printf '%s' "$dp_word" | tr 'A-Z' 'a-z')" > "$ctl_bat3"
  if s1_bat_bad "$ctl_bat" && ! s1_bat_bad "$ctl_bat2" && s1_bat_bad "$ctl_bat3"; then
    ok_ "s1: 環境変数の検査は付けた行を捕まえ、コメントの行を数えない（★ 陽性対照）"
  else
    ng_ "s1: 環境変数の検査が空回りしている"
  fi
  rm -f "$ctl_bat" "$ctl_bat2" "$ctl_bat3"

  # 7b. ⚠️★★ **同梱しない物を「入っているもの」に書かない**（security-checker 指摘・2026-08-28）。
  #     ★ macOS の配布物に `pubkey.txt` は入らない（鍵は `.app` の中）。⚠️ 書いてあると
  #       被験者は無いファイルを探し、「消さないでください」と言われた物が最初から無い状態になる。
  #     ★ Windows には**入る**ので、そちらは書いてあるのが正しい（★ 非対称を検査で固定する）。
  if grep -q "pubkey.txt" "$HERE/dist-readme-macos-o1.txt"; then
    ng_ "o1: macOS README が pubkey.txt を挙げている（★ macOS 配布物には入らない）"
  else
    ok_ "o1: macOS README が同梱しない pubkey.txt を挙げていない"
  fi
  if grep -q "pubkey.txt" "$HERE/dist-readme-windows-o1.txt"; then
    ok_ "o1: Windows README が同梱する pubkey.txt を挙げている"
  else
    ng_ "o1: Windows README に pubkey.txt が無い（★ Windows 配布物には入る）"
  fi

  # 8b. ⚠️★★ **持ち物の二重管理へ戻っていないこと**（E-5・2026-08-28）。
  #     ★ 実パスがスクリプト内に 2 度以上現れたら、⚠️ dump と本文がずれる余地が復活している。
  # ⚠️★★★ **`grep -vc` の戻り値で死なせない**（security-checker HIGH・2026-08-28 に実測）:
  #   一致 0 件だと `grep` が exit 1 を返し、`set -euo pipefail`（冒頭）で
  #   ★ **集計行を出さないままスクリプトごと終了する** ——「✅ が並んで終わった」ように見える。
  #   → ★ `|| true` で受け、⚠️ **0 件は「二重管理でない」ではなく「アンカーを見失った」**として赤にする。
  dup=""
  for lit in '"$HERE/初回セットアップ_mac.sh"' '"$REPO/src-tauri/resources/pubkey.txt"'; do
    # ⚠️★ **この検査自身の行を数に入れない**（★ 入れると常に 2 件になり、必ず赤くなる）。
    n=$(grep -F "$lit" "$SELF" | grep -vc 'for lit in' || true)
    n=${n:-0}
    if [ "$n" -eq 0 ]; then
      dup="$dup $lit(★ 見失った)"
    elif [ "$n" -gt 1 ]; then
      dup="$dup $lit(${n}回)"
    fi
  done
  if [ -z "$dup" ]; then
    ok_ "同梱物の実パスが 1 か所にまとまっている（★ dump と本文が同じ表を見る）"
  else
    ng_ "同梱物の実パスが二重管理に戻っている / アンカーを見失った:$dup"
  fi

  # 8c. ⚠️★★ **Windows の launcher が BOM ＋ CRLF であること**（E-4・2026-08-28）。
  #     ★ 実際に配っている G1 の launcher が `EF BB BF` ＋ CRLF なので、⚠️ O1 だけ違う形にしない
  #       （★ 日本語 Windows で **文字化け / 改行の解釈**の差が出る経路である）。
  #     ★ CRLF は `.gitattributes` の `*.bat text eol=crlf` が checkout 時に担保している。
  #       ⚠️ ここで**もう一度測る**のは、その行が消えたときに**配布物の側で**気づくためである
  #       （★ BOM のほうは「内容」なので git が保持する = 検査の意味が異なる）。
  #     ⚠️ 実機の表示そのものは**まだ確認していない**（★ ここで測れるのはバイト形式だけ）。
  # ⚠️★★ **`grep` で CR を探さない。** ★ git-bash の grep は CR を落としてから比較するので、
  #   CRLF のファイルでも当たらない（2026-08-28 に両 launcher で実測）。→ ★ バイトを数える。
  # ⚠️★★★ **`tr -cd '\\r'` と書くと空回りする**（code-reviewer HIGH・2026-08-28 に実測で発覚）:
  #   GNU tr は集合を「バックスラッシュと r の 2 文字」と読むので、⚠️ `rem` 行の `r` を数えてしまい、
  #   ★ **LF only のファイルでも必ず通る**。→ ★ バックスラッシュは **1 個**である。
  # ⚠️★★★ **`od` の区切り幅に依存しない**（2026-08-29 に macOS 実機で発覚）:
  #   ★ BSD(macOS) の `od -An -tx1` はバイト間を **2 スペース**で区切るが、GNU coreutils は 1。
  #   → `grep -q 'ef bb bf'` は **macOS では必ず外れ**、⚠️ **正常な launcher を「BOM 無し」と
  #     誤判定していた**（★ 偽陽性）。しかも BOM 検査が常に false になるせいで、
  #     ⚠️ 隣の陽性対照 (8d) まで自動的に緑になり、空回りを検出できなかった。
  #   → ★ **空白を全部落として完全一致**で比べる。⚠️ 部分一致 (`grep`) もやめる
  #     （★ 先頭 3 バイト以外に ef bb bf が出たときに通る余地を残さない）。
  bom_crlf_ok () {
    local head3
    head3="$(head -c 3 "$1" 2>/dev/null | LC_ALL=C od -An -tx1 | LC_ALL=C tr -d '[:space:]')"
    [ "$head3" = "efbbbf" ] || return 1
    # ⚠️★★ **CR が 1 個でもあれば通す、にしない**（Codex /cross-review 指摘・2026-08-28）。
    #   ★ 大半が LF only でも 1 行だけ CRLF なら合格してしまう。
    #   → ★ **全行が CRLF**（CR の数 == LF の数、かつ 0 でない）を要求する。
    local cr lf
    cr=$(tr -cd '\r' < "$1" | wc -c)
    lf=$(tr -cd '\n' < "$1" | wc -c)
    [ "$cr" -gt 0 ] && [ "$cr" -eq "$lf" ] || return 1
    return 0
  }
  batbad=""
  for b in "$HERE/launch-g1-windows.bat" "$HERE/launch-o1-windows.bat" "$HERE/launch-s1-windows.bat"; do
    bom_crlf_ok "$b" || batbad="$batbad $(basename "$b")"
  done
  if [ -z "$batbad" ]; then
    ok_ "3 モードの Windows launcher が BOM ＋ CRLF である"
  else
    ng_ "launcher のバイト形式がそろっていない:$batbad"
  fi

  # 8d. ⚠️★★★ **上の検査自身が空回りしていないか**（★ 陽性対照。2026-08-28 に実際に空回りしていた）。
  #     ★ 本物を 1 バイトも変えず、**壊した複製**で必ず落ちることを測る。
  ctl="$(mktemp)"; ctl2="$(mktemp)"
  ctl3="$(mktemp)"
  tr -d '\r' < "$HERE/launch-g1-windows.bat" > "$ctl"          # CR を全部剥いだ複製
  tail -c +4 "$HERE/launch-g1-windows.bat" > "$ctl2"       # BOM を外した複製
  # ⚠️★ **1 行だけ LF にした複製**（Codex 指摘: 「CR が 1 個でもあれば通る」を塞いだことの対照）
  # ⚠️★★★ **旧 `sed '2s/$\r//'` は 1 バイトも変えていなかった**（2026-08-29 に macOS で実測）:
  #   ★ BRE では行頭以外の `$` は**リテラル**、かつ BSD sed は `\r` を**エスケープとして解さない**
  #     ので、この式は「`$r` という文字列」を探していた。→ ⚠️ 対照が**元ファイルの完全な複製**になり、
  #     ★ 何も壊していないものを「壊した複製」と呼んでいた。
  #   ★ 直し方: **リテラルの CR** を `printf` で作って渡す（BSD/GNU の両方で同じ意味になる）。
  ctl_cr="$(printf '\r')"
  sed "2s/${ctl_cr}\$//" "$HERE/launch-g1-windows.bat" > "$ctl3"
  ctlbad=""
  # ⚠️★★ **対照が本当に壊れているかを先に確かめる**（★ 対照の検査）。
  #   ★ 複製が元と 1 バイトも違わないなら、下の判定は**何も測っていない**。
  cmp -s "$HERE/launch-g1-windows.bat" "$ctl3" && ctlbad="$ctlbad 対照3が元と同一(壊せていない)"
  bom_crlf_ok "$ctl"  && ctlbad="$ctlbad CR欠落を見逃す"
  bom_crlf_ok "$ctl2" && ctlbad="$ctlbad BOM欠落を見逃す"
  bom_crlf_ok "$ctl3" && ctlbad="$ctlbad 1行だけLFを見逃す"
  rm -f "$ctl" "$ctl2" "$ctl3"
  if [ -z "$ctlbad" ]; then
    ok_ "バイト形式の検査は壊れた複製を捕まえる（★ 陽性対照）"
  else
    ng_ "★ バイト形式の検査が空回りしている:$ctlbad"
  fi

  # 8. ⚠️★★ O1 の README は **2026-09-02 に研究者が承認した**（★ Gatekeeper が B 型であることを
  #    実機で踏んで、文言が実体と合っていることを確認したうえでの承認）。
  #    ★ 旧検査は「ドラフト表示が**ある**こと」を守っていた（＝承認前配布の抑止）。
  #    ⚠️ 承認後もそれを残すと、**外した瞬間に赤になる**ので外す必要があった。
  #    → ★ 向きを逆にして残す: **ドラフト表示が戻っていないこと**を守る。
  #      ⚠️ 検査ごと消すと、誤って「未承認」の文面を配布物に焼いても誰も気づかない。
  if grep -q "【ドラフト・未承認】" "$HERE/dist-readme-macos-o1.txt" \
     || grep -q "【ドラフト・未承認】" "$HERE/dist-readme-windows-o1.txt"; then
    ng_ "o1: README にドラフト表示が戻っている（★ 2026-09-02 に承認済みのはず）"
  else
    ok_ "o1: README が承認済みの文面である（★ ドラフト表示が無い）"
  fi

  # 9. ⚠️★★★ **確認文言の 3 点を鎖にする**（code-reviewer MEDIUM・2026-08-30）。
  #   ★ 「配布物そのもので初回セットアップ」検査は `SETUP_MUST` と
  #     `初回セットアップ_mac.sh` の `expect=` を**手で一致させているだけ**である。
  #   ⚠️ 片方だけ直すと、フル build（macOS 実機 ＋ dmg ＋ gh）を回すまで赤くならない。
  #   ⚠️★★ さらに、照合しているのはシェル 2 本の**間だけ**なので、UI 側の文言が変わると
  #     ★ **被験者に存在しない文字列を探させたまま両ゲートが緑**になる。
  #   → ★ セットアップ script ＋ 本ファイル ＋ **UI の実装**の 3 つを繋ぐ
  #     （memory: `name-lookup-only-works-within-one-source`）。
  chain_bad=""
  for pair in "G1 モードで動作しています:src/App.tsx" "記録中 · 作業の種類:src/components/RecordingControls.tsx"; do
    phrase="${pair%%:*}"; ui="$REPO/${pair#*:}"
    grep -q "$phrase" "$MAC_SETUP_SRC"  || chain_bad="$chain_bad セットアップに「${phrase}」が無い"
    grep -q "$phrase" "$SELF"           || chain_bad="$chain_bad 本ファイルに「${phrase}」が無い"
    grep -q "$phrase" "$ui" 2>/dev/null || chain_bad="$chain_bad UI(${pair#*:})に「${phrase}」が無い"
  done
  if [ -z "$chain_bad" ]; then
    ok_ "★ 確認文言が セットアップ / 配布ゲート / UI 実装 の 3 点で一致している"
  else
    ng_ "★ 確認文言の鎖が切れている:$chain_bad"
  fi
  # 9b. ⚠️★★ **この鎖の検査自身に陽性対照を付ける**（cross-review LOW・2026-08-30）。
  #   ★ 実ファイルを直接 grep する一発検査なので、⚠️ パスの解決を間違えていても
  #     「3 点そろっている」と言い続けられる。→ ★ **存在しない文言で同じ判定を回す**。
  #   ⚠️ 実ファイルは 1 バイトも触らない（★ 判定側に偽の語を通すだけ）。
  # ⚠️★★★ **対照語を 1 つの文字列でソースに書かない**（2026-08-30 に実測で踏んだ）。
  #   ★ 書くと `$SELF`（このファイル自身）に一致し、⚠️ 対照が常に「空回りしている」と言う。
  #   → ★ 実行時に連結して作る（★ `check-o1-release-readiness.sh` の `plant_secret` と同じ手）。
  chain_ctl=""
  ctl_phrase="$(printf '%s%s' 'ZZQX-ABSENT-' 'CONTROL-PHRASE')"
  for f in "$MAC_SETUP_SRC" "$SELF" "$REPO/src/components/RecordingControls.tsx"; do
    grep -q "$ctl_phrase" "$f" 2>/dev/null && chain_ctl="$chain_ctl ${f}"
  done
  if [ -z "$chain_ctl" ]; then
    ok_ "★ 鎖の検査は存在しない文言を「ある」と言わない（★ 陽性対照）"
  else
    ng_ "★ 鎖の検査が空回りしている（存在しない語に一致した）:$chain_ctl"
  fi

  # 10. ★ 送り先が O1 の受け口か（2026-12-09・判断 7 の取り違え）。合成の設定で本物の経路（1・1b）を通す。
  #     ⚠️ 値は実行時に組み立てる（実在の受け口・secret を使わない）。
  cfgd="$(mktemp -d)"
  mkcfg_ () { printf '{"endpoint": "https://script.google.com/macros/s/%s/exec", "secret": "%s"}\n' "$2" "$3" > "$cfgd/$1"; }
  mkcfg_ o1.json "SELFTEST-O1-$$" "$(printf '%s%s' 'selftest-secret-o1-' '0123456789')"
  mkcfg_ g1.json "SELFTEST-G1-$$" "$(printf '%s%s' 'selftest-secret-g1-' '0123456789')"
  # 同じ中身でキーの順を変えたもの（中身で比べることの対照）
  python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); open(sys.argv[2],"w").write(json.dumps(dict(reversed(list(d.items())))))' "$cfgd/o1.json" "$cfgd/o1-reordered.json"
  for m in o1 s1:participants s1:self; do
    margs=(--mode "${m%%:*}"); [ "$m" = "${m#*:}" ] || margs+=(--audience "${m#*:}")
    # ★ 止まっただけでなく、止まった理由が送り先の不一致であることを見る（2026-12-09 に bash 3.2 が
    #   変数 O1_REF の直後の全角の括弧を変数名の続きと読んで「未定義」で落ち、この対照を偽って緑にした）
    o="$(bash "$SELF" "${margs[@]}" --config "$cfgd/g1.json" --o1-ref "$cfgd/o1.json" --check-config-only 2>&1)" && r=0 || r=$?
    if [ "$r" -ne 0 ] && printf '%s' "$o" | grep -q "O1 の受け口の設定" && printf '%s' "$o" | grep -q "と一致しません"; then
      ok_ "$m: G1 の送り先で止まる（理由は送り先の不一致）"
    else
      ng_ "$m: G1 の送り先で止まらないか、理由が送り先の不一致でない（rc=${r}）"
    fi
    if bash "$SELF" "${margs[@]}" --config "$cfgd/o1-reordered.json" --o1-ref "$cfgd/o1.json" --check-config-only > /dev/null 2>&1; then
      ok_ "$m: O1 の受け口（キーの順が違っても）で通る"
    else
      ng_ "$m: O1 の受け口で止まる（陽性対照が通らない）"
    fi
    o="$(bash "$SELF" "${margs[@]}" --config "$cfgd/o1.json" --o1-ref "$cfgd/missing.json" --check-config-only 2>&1)" && r=0 || r=$?
    if [ "$r" -ne 0 ] && printf '%s' "$o" | grep -q "O1 の受け口の設定がありません"; then
      ok_ "$m: O1 の受け口の設定が無ければ止まる"
    else
      ng_ "$m: O1 の受け口の設定が無いのに止まらないか、理由が違う（rc=${r}）"
    fi
  done
  # 止まったときに値を出さない（endpoint の id と secret の断片が出力に無い）
  leak="$(bash "$SELF" --mode o1 --config "$cfgd/g1.json" --o1-ref "$cfgd/o1.json" --check-config-only 2>&1 || true)"
  if printf '%s' "$leak" | grep -q -e "SELFTEST-G1-" -e "SELFTEST-O1-" -e "selftest-secret"; then
    ng_ "送り先の不一致の知らせに設定の値が出る"
  else
    ok_ "送り先の不一致の知らせに設定の値が出ない"
  fi
  rm -rf "$cfgd"

  echo
  echo "  selftest: 通過 $sp 件 / 失敗 $sf 件"
  if [ "$sf" -eq 0 ]; then
    echo "  ✅ モード分岐と文言は健全（⚠️ ★ dmg / 署名 / zip は 1 つも実行していない）"
    exit 0
  fi
  echo "  ❌ 上の ❌ を直すこと。"
  exit 1
fi

# --- 1. 送信先の設定（★ 無ければ止める。無いまま配ると記録が研究者に届かない） -----
# ⚠️★★★ **`--mode o1` で `--config` の既定を黙って使わせない**（security-checker HIGH・2026-08-30）。
#   ★ 既定は `$REPO/g1-submit.json`（G1 の設定）である。⚠️ `--mode o1` を渡しても
#     CONFIG は G1 のままで、下の検査は endpoint の書式と `len(secret) >= 24` しか見ないので
#     **G1 の endpoint ＋ secret を含む O1 配布物が緑で完成する**。
#   ⚠️ 被験者の提出は G1 の受け口へ飛び、`GSE_G1_Submit.gs` の `sanitizeName_` が O1 名を
#     全弾きするので ★ **`bad name` が毎回返り、その被験者のデータは永久に届かない**。
#     しかも G1 の secret がより広い範囲に配られる。
#   → ★ O1 では **明示を必須**にする（★ 暗黙の既定採用を禁止する）。
if { [ "$MODE" = o1 ] || [ "$MODE" = s1 ]; } && [ "$CONFIG" = "$REPO/g1-submit.json" ]; then
  die "★ --mode ${MODE} では --config を明示すること（⚠️ 既定は G1 の設定なので、黙って G1 の受け口へ飛ぶ配布物ができる）。
    例: --config \"\$REPO/Form_O1/o1_submit.json\""
fi
[ -f "$CONFIG" ] || die "送信先の設定がありません: $CONFIG"
python3 - "$CONFIG" <<'PY' || exit 1
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
ep, sec = d.get("endpoint", ""), d.get("secret", "")
if not (isinstance(ep, str) and ep.startswith("https://script.google.com/macros/s/") and ep.endswith("/exec")):
    sys.exit("[make-common-app-zip] ✗ endpoint が /exec で終わる Apps Script の URL ではありません")
if not (isinstance(sec, str) and len(sec) >= 24):
    sys.exit("[make-common-app-zip] ✗ secret が 24 文字未満です")
print(f"[make-common-app-zip] 送信先の設定 ✅ (endpoint {len(ep)} 文字 / secret {len(sec)} 文字)")
PY

# --- 1b. ★ O1・段 1 の送り先が O1 の受け口か（2026-12-09） ---------------------------------
#   ⚠️ 上の検査は書式しか見ないので、別の場所の G1 の設定（本線のチェックアウトの `g1-submit.json`）を
#     `--config` に渡すと緑のまま G1 の受け口へ飛ぶ配布物ができた（2026-12-09 に本人の Mac の組み立てで実際に起きた・
#     `.steering/20261117-stage1-self-run1/decisions.md` 判断 7）。→ O1 の受け口の設定と中身で比べる。
if [ "$MODE" = o1 ] || [ "$MODE" = s1 ]; then
  if [ -z "$O1_REF" ]; then
    common="$(git -C "$REPO" rev-parse --path-format=absolute --git-common-dir 2>/dev/null)" \
      || die "git の共通ディレクトリが分かりません。--o1-ref に O1 の受け口の設定を渡すこと"
    O1_REF="$(cd "$common/.." && pwd)/Form_O1/o1_submit.json"
  fi
  [ -f "$O1_REF" ] || die "★ O1 の受け口の設定がありません: ${O1_REF}
    （git に無く本線のチェックアウトにだけある。別の場所なら --o1-ref で渡すこと）"
  rc=0; config_same_json "$CONFIG" "$O1_REF" || rc=$?
  case "$rc" in
    0) note "送信先は O1 の受け口と一致 ✅（値は出さない）" ;;
    1) die "★ --config の中身が O1 の受け口の設定（${O1_REF}）と一致しません（値は出さない）。
    ⚠️ G1 の設定（g1-submit.json）を渡していないか確かめること。このまま配ると提出が O1 の受け口に届きません" ;;
    *) die "★ --config か O1 の受け口の設定を JSON として読めません" ;;
  esac
fi
if [ "$CHECK_CONFIG_ONLY" -eq 1 ]; then
  note "送信先の検査だけで終わる（selftest 用）"
  exit 0
fi

# --- 2. タグに自動送信が入っているか（★ サイズや名前では確かめたことにならない） ----
# ⚠️★ **「ローカルに無い」と「中身が古い」を混ぜない**（code-reviewer MEDIUM・2026-08-30）。
#   ★ 未取得のタグでも下の cat-file は失敗するので、旧版は「タグを切り直せ」と誤診させた。
#     ⚠️ 正解は `git fetch --tags` である。
git -C "$REPO" rev-parse -q --verify "$TAG^{commit}" > /dev/null 2>&1 \
  || die "タグ $TAG がローカルにありません。★ 先に: git fetch --tags"
git -C "$REPO" cat-file -e "$TAG:src-tauri/src/reconcile.rs" 2>/dev/null \
  || die "$TAG に reconcile.rs がありません = 自動送信が入っていないビルドです"
note "タグ $TAG に自動送信あり ✅"

# --- 2b. ⚠️★★★ **タグに O1 実装が入っているか**（2026-08-30 に本番事故として実測） ------
#   ★ 旧版は「タグが新しいこと」しか見ていなかった。⚠️ `v0.1.29`（2026-08-23）は
#     **`o1.rs` を 1 バイトも含まない**（O1 実装は 08-27 の 7a062cc）。それでも
#     `--mode o1 --tag v0.1.29` は**最後まで緑で完走し**、`o1.mode` 入りの zip を作った。
#   ⚠️★★ 被験者の端末で何が起きるか: マーカーを**読む側のコードが無い**ので
#     アプリは**黙って通常モードで動く** —— ★ ファイル名は `gse_o1_*` にならず、
#     日次ローテートも 48 時間猶予も動かず、⚠️ **ランダムプローブが復活する**
#     （preregistration.md §5.4-5 / 初回セットアップ_mac.sh 冒頭が警告している事故そのもの）。
#     ★ 画面上は何も壊れて見えないので、**数日〜数週間ぶんが丸ごと無駄になる**まで気づけない。
#   → ★ ソースの有無を**タグの中身で**確かめる（`reconcile.rs` の検査と同じ形）。
#     ⚠️ ただしこれだけでは足りない（★ タグにソースがあっても資産が古いことはある）
#       → 実体の検査は下の「4b」。
if [ "$MODE" = o1 ] || [ "$MODE" = s1 ]; then
  git -C "$REPO" cat-file -e "$TAG:src-tauri/src/o1.rs" 2>/dev/null \
    || die "★ $TAG に src-tauri/src/o1.rs がありません = **O1 を知らないビルド**です。
    ⚠️ このまま配ると、アプリは o1.mode を読めず**黙って通常モードで動きます**
       （gse_o1_* にならない / 日次ローテートも自動提出も動かない / ランダムプローブが復活する）。
    ★ 先に O1 実装を含むタグを切って release 資産を作ること（--tag でそれを指す）。"
  note "タグ $TAG に O1 実装あり ✅"
fi
# ★ 段 1: タグに段 1 の実装（印の判定と駆動役）が入っているか。⚠️ 無いと s1.mode を読めず、問いが出ないまま素の O1 で動く。
if [ "$MODE" = s1 ]; then
  for f in s1.rs s1_driver.rs; do
    git -C "$REPO" cat-file -e "$TAG:src-tauri/src/$f" 2>/dev/null \
      || die "★ $TAG に src-tauri/src/$f がありません = **段 1 を知らないビルド**です（s1.mode を置いても問いが出ません）。"
  done
  note "タグ $TAG に段 1 の実装あり ✅"
fi

CACHE="$HERE/dist/_release/$TAG"
mkdir -p "$CACHE"
if [ ! -f "$CACHE/gse-next.exe" ] || [ ! -f "$CACHE/gse-submit.exe" ] || [ -z "$(echo "$CACHE"/*.dmg)" ]; then
  note "リリース成果物を取得します ($TAG)"
  ( cd "$CACHE" && gh release download "$TAG" --repo mikotomiura/GSE-prototype --clobber \
      --pattern 'gse-next.exe' --pattern 'gse-submit.exe' --pattern '*.dmg' ) \
    || die "gh release download に失敗しました"
fi

OUT="$HERE/dist/_common"
# ★ 3 名向けは別の置き場（本人用の S1_実施用_* を上書きしない・取り違えない）。
[ "$S1_AUDIENCE" = participants ] && OUT="$HERE/dist/_s1_participants"
# ⚠️★★★ **`rm -rf "$OUT"` にしない**（code-reviewer 指摘・2026-08-28）。
#   ★ `dist/_common` は**両モード共通**なので、まるごと消すと
#     `--mode o1` を回した瞬間に **さっき作った G1 の zip 2 本が黙って消える**。
#   ⚠️ 末尾の「できました:」は `"$OUT"/*.zip` を列挙するので O1 の 2 本しか出ず、
#     **G1 が消えたことが画面に出ない**。★ G1 は実施中であり、実害になる。
#   → ★ **自分のモードの生成物だけ**を消す。
mkdir -p "$OUT"
rm -rf "${OUT:?}/${LABEL}_実施用_"*

# --- 3. macOS（★ .app 同梱・課題ページ無し） ---------------------------------
readme_draft_warn
M="$OUT/${LABEL}_実施用_macOS"
mkdir -p "$M"
DMG=$(basename "$(ls "$CACHE"/*.dmg | head -1)")
cp "$CONFIG" "$M/g1-submit.json"   # ⚠️★ O1 でも名前は g1-submit.json のまま（中身で行き先が決まる）
# ⚠️★★★ マーカーは**モードごとに literal で書く**。★ 変数にまとめない:
#   `scripts/check-o1-release-readiness.sh` が「`o1.mode` を**書き出す文**があるか」を
#   grep で検査しており、変数にすると検査から見えなくなる（★ 緑にならないのではなく
#   **見えないまま緑になる**経路を作らないため、あえて 2 行に分ける）。
# ⚠️★★★ **両方あるときアプリは止まらない。** `lib.rs` は `tracing::error!` を 1 行出したうえで
#   ★ **G1 を勝たせて起動する**（`o1::resolve`。⚠️ 理由: G1 の 1 ブロックは事後除外できない）。
#   → ⚠️ O1 の配布物に `g1.mode` が混ざると、被験者の端末は **黙って G1 として動く**:
#     「開始する」を押すまで記録されず、日次ローテートも自動提出も動かない。
#     ⚠️★ **その日のデータは丸ごと取れないのに、画面上は何も壊れて見えない。**
#   ★ だから配布物の側で 1 つだけ置き、下の検査でもう片方の不在を確かめる。
if [ "$MODE" = o1 ] || [ "$MODE" = s1 ]; then
  : > "$M/o1.mode"
else
  : > "$M/g1.mode"
fi
# ★ 段 1 の印（本人用・判断 9）。⚠️ この 1 行の形（`[ "$MODE" = s1 ] &&` で始まる）を崩さない:
#   O1 の門はこの形でだけ s1.mode の書き出しを許し、段 1 の門はこの形が両 OS にあることを見る。
[ "$MODE" = s1 ] && printf '%s\n' "audience=${S1_AUDIENCE}" > "$M/s1.mode"
# ★ 組んだタグを残す（段 1 の門が [2] のタグと照らす・古いバイナリの使い回しを見つける）。
[ "$MODE" = s1 ] && printf '%s\n' "$TAG" > "$M/s1-release-tag.txt"
sed "s/@DMG@/$DMG/g" "$MAC_README_SRC" > "$M/README_先に読む.txt"

# ★★ 初回セットアップスクリプト（preregistration.md 第 13 版 §2.14）。
#   ⚠️ 手打ちの `xattr` の置き換え。★ ドラッグして実行するのでパスを打たない。
#   ⚠️ quarantine が付いていても `bash <パス>` なら動く（2026-08-08 実測）。
cp "$MAC_SETUP_SRC" "$M/" || die "初回セットアップ_mac.sh を入れられません"
bash "$M/初回セットアップ_mac.sh" --selftest > /dev/null \
  || die "★ 初回セットアップ_mac.sh の自己検査が赤い。壊れたものを配らない"

MNT=$(mktemp -d)
trap 'hdiutil detach "$MNT" -quiet 2>/dev/null || true; rmdir "$MNT" 2>/dev/null || true' EXIT
hdiutil attach "$CACHE/$DMG" -mountpoint "$MNT" -nobrowse -quiet || die "dmg をマウントできません"
[ -d "$MNT/gse-next.app" ] || die "dmg に gse-next.app がありません"
codesign --verify --strict "$MNT/gse-next.app" || die "dmg 内の署名が壊れています"
ditto "$MNT/gse-next.app" "$M/gse-next.app" || die "gse-next.app を取り出せません"
hdiutil detach "$MNT" -quiet || true
trap - EXIT
rmdir "$MNT" 2>/dev/null || true

codesign --verify --strict "$M/gse-next.app" || die "フォルダへ置いた後に署名が壊れました"

# --- 4b. ⚠️★★★ **実体**に O1 が入っているか（★ 2b のソース検査だけでは足りない） --------
#   ★ タグにソースがあっても、release 資産が**そのタグより前に作られている**ことはある。
#     → ⚠️ 「タグが正しい」と「配るバイナリが正しい」は別の主張である。
#   ★ 2026-08-30 の実測: `v0.1.29` の `gse-next` は
#       `o1.mode` 0 件 / `GSE_O1_MODE` 0 件 / `gse_o1_` 0 件（`g1.mode` は 3 件あった）。
#     ⚠️ **文字列が 1 つも無い**ので、マーカーを置いても読む側が存在しない。
#   ⚠️★ `grep -c` を使う（`grep -q` は SIGPIPE で偽陰性を作る — 既存の gse-submit 検査と同じ理由）。
if [ "$MODE" = o1 ] || [ "$MODE" = s1 ]; then
  if command -v strings > /dev/null 2>&1; then
    MACBIN="$M/gse-next.app/Contents/MacOS/gse-next"
    [ -f "$MACBIN" ] || die "実体の検査対象がありません: $MACBIN"
    for lit in 'o1.mode' 'gse_o1_' 'GSE_O1_MODE'; do
      n=$(strings -a "$MACBIN" | LC_ALL=C grep -cF -- "$lit" || true)
      [ "${n:-0}" -gt 0 ] || die "★ 配布する gse-next の実体に「${lit}」がありません = **O1 を知らないビルド**です（${TAG}）。
    ⚠️ マーカーを置いても読む側のコードが無いので、**黙って通常モードで動きます**。
    ★ O1 実装を含むタグで release 資産を作り直すこと。"
    done
    note "gse-next の実体に O1 あり ✅ (o1.mode / gse_o1_)"
    if [ "$MODE" = s1 ]; then
      for lit in 's1.mode' 'GSE_S1_MODE'; do
        n=$(strings -a "$MACBIN" | LC_ALL=C grep -cF -- "$lit" || true)
        [ "${n:-0}" -gt 0 ] || die "★ 配布する gse-next の実体に「${lit}」がありません = **段 1 を知らないビルド**です（${TAG}）"
      done
      note "gse-next の実体に段 1 あり ✅ (s1.mode / GSE_S1_MODE)"
    fi
    # ★ 提出側も見る。⚠️ `--o1` が無いと O1 の規則（gse_o1_* 対象・48h 猶予）で包めない。
    # ⚠️★ **無ければ飛ばす、にしない**（code-reviewer / security-checker MEDIUM・2026-08-30）。
    #   ★ すぐ上の MACBIN は die なのにここだけ条件付きだと、将来バンドル構成が変わったとき
    #     **O1 の提出経路が無検査で配られる**（★ このファイルが繰り返し警戒している型）。
    SUBBIN="$M/gse-next.app/Contents/MacOS/gse-submit"
    [ -f "$SUBBIN" ] || die "実体の検査対象がありません: $SUBBIN"
    n=$(strings -a "$SUBBIN" | LC_ALL=C grep -cF -- '--o1' || true)
    [ "${n:-0}" -gt 0 ] || die "★ gse-submit の実体に「--o1」がありません = O1 の規則で包めないビルドです（${TAG}）"
    note "gse-submit の実体に --o1 あり ✅ ($n 箇所)"
  else
    # ⚠️ 黙って素通りさせない（memory: silent-failure-in-guard-scripts）。
    die "strings がありません。★ O1 の実体検査ができないので配布物を作りません"
  fi
fi

# ⚠️★ 課題ページが紛れていないことを確かめる（共通側に入れてはならない・D-1）
[ -z "$(echo "$M"/block*.html)" ] || die "共通の配布物に課題ページが入っています（被験者別のはず）"

( cd "$OUT" && ditto -c -k --sequesterRsrc --keepParent "${LABEL}_実施用_macOS" "${LABEL}_実施用_macOS.zip" ) \
  || die "macOS の zip を作れません"
# ⚠️★ `--sequesterRsrc` は AppleDouble (`._*`) を撒かない代わりに `__MACOSX/` へ集める。
#   ★ 集めただけで消えてはいないので、配る前に取り除く（2026-08-23 実測: 51 エントリ中 25 件が混入）。
zip -d "$OUT/${LABEL}_実施用_macOS.zip" "__MACOSX/*" > /dev/null \
  || die "macOS zip から __MACOSX を除去できません"

# --- 4. Windows（★ 日本語ファイル名の文字化けを避けるため、こちらも zip で配る） ----
# ⚠️ Windows に実行ビットの問題は無いが、Drive の「フォルダをダウンロード」で
#   日本語名が化ける経路がある (memory: participant-launcher-encoding)。★ zip で固めて配る。
W="$OUT/${LABEL}_実施用_Windows"
mkdir -p "$W"
cp "$CACHE/gse-next.exe" "$CACHE/gse-submit.exe" "$W/"
cp "$WIN_LAUNCHER_SRC" "$W/$WIN_LAUNCHER_DST" || die "launcher を入れられません: $WIN_LAUNCHER_SRC"
# ★ O1 だけ Windows にも README を入れる（★ 自動起動の手順が要る・研究者判断 2026-08-28）。
#   ⚠️ G1 は従来どおり入れない（★ G1 は対面で読み上げるため）。
if [ -n "$WIN_README_SRC" ]; then
  cp "$WIN_README_SRC" "$W/README_先に読む.txt" || die "Windows の README を入れられません"
fi
cp "$PUBKEY_SRC" "$W/"
cp "$CONFIG" "$W/g1-submit.json"   # ⚠️★ O1 でも名前は g1-submit.json のまま
# ⚠️★★★ macOS 側と同じ理由で literal で書く（★ ゲートの grep から見えるようにする）。
if [ "$MODE" = o1 ] || [ "$MODE" = s1 ]; then
  : > "$W/o1.mode"
else
  : > "$W/g1.mode"
fi
[ "$MODE" = s1 ] && printf '%s\n' "audience=${S1_AUDIENCE}" > "$W/s1.mode"
[ "$MODE" = s1 ] && printf '%s\n' "$TAG" > "$W/s1-release-tag.txt"
# ★ 実体に自動送信が入っているか（`grep -c` を使う。`grep -q` は SIGPIPE で偽陰性を作る）
if command -v strings > /dev/null 2>&1; then
  n=$(strings -a "$W/gse-submit.exe" | grep -c -- 'reconcile' || true)
  [ "${n:-0}" -gt 0 ] || die "gse-submit.exe に reconcile が見当たりません（古いビルド）"
  note "gse-submit.exe の実体に reconcile あり ✅ ($n 箇所)"
  # ⚠️★★★ O1 は **Windows が主ターゲット**である（`docs/agent-shared.md`）。
  #   ★ macOS 側だけ検査して安心する型を作らない（memory: windows-only-code-needs-ci の逆向き）。
  if [ "$MODE" = o1 ] || [ "$MODE" = s1 ]; then
    for lit in 'o1.mode' 'gse_o1_' 'GSE_O1_MODE'; do
      n=$(strings -a "$W/gse-next.exe" | LC_ALL=C grep -cF -- "$lit" || true)
      [ "${n:-0}" -gt 0 ] || die "★ gse-next.exe の実体に「${lit}」がありません = **O1 を知らないビルド**です（${TAG}）"
    done
    n=$(strings -a "$W/gse-submit.exe" | LC_ALL=C grep -cF -- '--o1' || true)
    [ "${n:-0}" -gt 0 ] || die "★ gse-submit.exe の実体に「--o1」がありません = O1 の規則で包めないビルドです（${TAG}）"
    note "Windows の実体に O1 あり ✅ (o1.mode / gse_o1_ / --o1)"
    if [ "$MODE" = s1 ]; then
      for lit in 's1.mode' 'GSE_S1_MODE'; do
        n=$(strings -a "$W/gse-next.exe" | LC_ALL=C grep -cF -- "$lit" || true)
        [ "${n:-0}" -gt 0 ] || die "★ gse-next.exe の実体に「${lit}」がありません = **段 1 を知らないビルド**です（${TAG}）"
      done
      note "Windows の実体に段 1 あり ✅ (s1.mode / GSE_S1_MODE)"
    fi
  fi
else
  # ⚠️ O1 では黙って飛ばさない（★ 飛ばすと「O1 を知らないビルド」を配れてしまう）。
  [ "$MODE" = g1 ] || die "strings がありません。★ O1 の実体検査ができないので配布物を作りません"
  note "⚠️ strings が無いので実体検査を飛ばしました"
fi
[ -z "$(echo "$W"/block*.html)" ] || die "共通の配布物に課題ページが入っています"
# ⚠️★★ **Windows 向けは `ditto` で作ってはならない。** 2026-08-07 に実測で踏んだ:
#   ditto の zip は (a) `__MACOSX/._*` を撒き、(b) ★ **ZIP の UTF-8 フラグ (汎用ビット 11) を
#   立てない**ので、Windows エクスプローラで**日本語のフォルダ名が化ける**
#   (memory: participant-launcher-encoding)。
#   → 既存の対策スクリプトを使う。⚠️ 自前で作り直さない（同じ罠を踏み直すため）。
"$REPO/scripts/make-participant-zip.sh" "$W" "$OUT/${LABEL}_実施用_Windows.zip" > /dev/null \
  || die "Windows の zip を作れません"

# --- 5. 展開して確かめる（★ 配る前に、配る物そのものを検査する） -----------------
V=$(mktemp -d)
# ⚠️★ 新しい die 経路が増えたので後片付けを trap で担保する（★ .app 込みで数十 MB 残る）。
trap 'rm -rf "${V:?}"' EXIT
ditto -x -k "$OUT/${LABEL}_実施用_macOS.zip" "$V" || die "macOS zip を展開できません"
codesign --verify --strict "$V/${LABEL}_実施用_macOS/gse-next.app" || die "展開後に署名が壊れています"
[ -x "$V/${LABEL}_実施用_macOS/gse-next.app/Contents/MacOS/gse-next" ] || die "展開後に実行ビットが落ちています"
# ⚠️★★★ **正しいマーカーが 1 つだけ**入っていること。
#   ★ 「あるか」だけでなく「**もう片方が無いか**」も見る —— 両方あると
#     `lib.rs` は起動を拒否する（"BOTH g1.mode and o1.mode are present"）。
if [ "$MODE" = o1 ] || [ "$MODE" = s1 ]; then
  [ -f "$V/${LABEL}_実施用_macOS/o1.mode" ] || die "展開後に o1.mode がありません"
  [ ! -f "$V/${LABEL}_実施用_macOS/g1.mode" ] || die "⚠️ O1 の配布物に g1.mode が混ざっています（★ G1 が勝ち、O1 として記録されません）"
  # ★ 段 1 の印の有無と中身・EH3 の印の不在（計画の判断 7・本タスクの判断 9）。
  [ ! -f "$V/${LABEL}_実施用_macOS/eh3.mode" ] || die "⚠️ 配布物に eh3.mode が混ざっています"
  if [ "$MODE" = s1 ]; then
    [ "$(cat "$V/${LABEL}_実施用_macOS/s1.mode" 2>/dev/null)" = "audience=${S1_AUDIENCE}" ] \
      || die "展開後の s1.mode が無いか、中身が audience=${S1_AUDIENCE} ではありません"
    [ "$(cat "$V/${LABEL}_実施用_macOS/s1-release-tag.txt" 2>/dev/null)" = "$TAG" ] \
      || die "展開後の s1-release-tag.txt が無いか、$TAG ではありません"
  else
    [ ! -f "$V/${LABEL}_実施用_macOS/s1.mode" ] || die "⚠️ O1 の配布物に s1.mode が混ざっています（★ O1 の参加者に段 1 の問いが出る）"
  fi
else
  [ -f "$V/${LABEL}_実施用_macOS/g1.mode" ] || die "展開後に g1.mode がありません"
  [ ! -f "$V/${LABEL}_実施用_macOS/o1.mode" ] || die "⚠️ G1 の配布物に o1.mode が混ざっています（★ 取り違えの証拠。配らない）"
  # ★ Windows の zip の検査（forbid）とそろえる（/cross-review LOW）。
  [ ! -f "$V/${LABEL}_実施用_macOS/s1.mode" ] || die "⚠️ G1 の配布物に s1.mode が混ざっています"
  [ ! -f "$V/${LABEL}_実施用_macOS/eh3.mode" ] || die "⚠️ G1 の配布物に eh3.mode が混ざっています"
fi

# ★★ 初回セットアップスクリプトが**展開後も動く**こと（2026-08-08）。
#   ⚠️ 同梱しただけでは足りない。⚠️ zip 越しに壊れていないかは**展開して走らせないと分からない**。
[ -f "$V/${LABEL}_実施用_macOS/初回セットアップ_mac.sh" ] || die "展開後に 初回セットアップ_mac.sh がありません"
bash "$V/${LABEL}_実施用_macOS/初回セットアップ_mac.sh" --selftest > /dev/null \
  || die "展開後の 初回セットアップ_mac.sh が自己検査に落ちました"

# ⚠️★★★ **`--selftest` は「配られる実体」を 1 度も見ていない**（2026-08-30 に本番欠陥として実測）。
#   ★ `--selftest` は自前の fixture に `g1.mode` を作って回すので、
#     同梱スクリプトが `g1.mode` 決め打ちのままでも **O1 の配布物ごと緑になっていた**。
#     ⚠️ 実際に O1 の被験者は README 【1】で必ず `NG: g1.mode が…` に落ちる状態だった。
#   → ★ **引数なしで、展開したフォルダそのものに対して**走らせる（被験者と同じ実行の仕方）。
#     ⚠️ この検査は fixture を持たない。★ だから決め打ちを構造的に見逃せない。
SETUP_OUT=$(bash "$V/${LABEL}_実施用_macOS/初回セットアップ_mac.sh" 2>&1) \
  || die "★ 配布物そのものに対する初回セットアップが失敗しました（被験者が踏むのはこれ）: ${SETUP_OUT}"
case "$SETUP_OUT" in
  OK:*) : ;;
  *) die "★ 初回セットアップが OK を返しませんでした（被験者が踏むのはこれ）: ${SETUP_OUT}" ;;
esac
# ⚠️★★ **モードに合った文面**まで見る。★ 「OK: で始まる」だけでは
#   G1 の案内を O1 の被験者に読ませる取り違えを捕まえられない。
case "$MODE" in
  o1|s1) SETUP_MUST="記録中 · 作業の種類" ; SETUP_MUST_NOT="G1 モードで動作しています" ;;
  *)  SETUP_MUST="G1 モードで動作しています" ; SETUP_MUST_NOT="記録中 · 作業の種類" ;;
esac
case "$SETUP_OUT" in
  *"$SETUP_MUST"*) : ;;
  *) die "★ 初回セットアップの案内が ${MODE} 向けではありません（「${SETUP_MUST}」を含むはず）: ${SETUP_OUT}" ;;
esac
case "$SETUP_OUT" in
  *"$SETUP_MUST_NOT"*) die "★ 初回セットアップが他モードの案内を出しています（「${SETUP_MUST_NOT}」）: ${SETUP_OUT}" ;;
esac
note "配布物そのもので初回セットアップ ✅（${SETUP_OUT}）"

# ★★ README が**被験者を守る 3 文**を落としていないこと（2026-08-08）。
#   ⚠️ ★ 「壊れていません」「ゴミ箱に入れないで」が無いと、被験者は
#      「壊れているため開けません」を見て **本当にゴミ箱に入れてしまう**（取り返しがつかない）。
#   ⚠️ ★ 表記ゆれで検査が空回りしないよう、**README 側の文言をこの検査に合わせる**こと
#      （2026-08-08 に「壊れてはいません」と書いて grep が 0 件になった）。
R="$V/${LABEL}_実施用_macOS/README_先に読む.txt"
for phrase in "${README_MUST_COMMON[@]}"; do
  grep -q "$phrase" "$R" || die "README に「${phrase}」がありません（★ 被験者を守る文言・§2.14 第 13 版）"
done
# ⚠️ 旧版（A 型ダイアログ向け）の案内が戻っていないこと。★ B 型では効かない。
for phrase in "${README_MUST_NOT[@]}"; do
  ! grep -q "$phrase" "$R" || die "README に旧版の案内「${phrase}」が残っています（★ B 型では効かない）"
done

# ⚠️★★★ O1 固有の文言（★ 落ちると (a) 記録が空の日ができ (b) 同意文書 §4 の
#   約束が配布物から消える）。★ Windows 側の README も**同じ表で**検査する。
if [ "$MODE" = o1 ] || [ "$MODE" = s1 ]; then
  # ⚠️★★ **macOS と Windows の README を両方見る**（code-reviewer 指摘・2026-08-28）。
  #   ★ 旧版は変数名こそ `RW` だったが中身は macOS の README で、
  #     **同じファイルを 2 度検査していた**。⚠️ O1 は Windows が主ターゲットであり、
  #     自動起動の手順（`shell:startup`）が落ちても誰も気づかない状態だった。
  #   ★ `$W` は zip 化前の実体なのでここでまだ読める。
  for R_O1 in "$V/${LABEL}_実施用_macOS/README_先に読む.txt" "$W/README_先に読む.txt"; do
    [ -f "$R_O1" ] || die "O1 の README がありません: $R_O1"
    for phrase in "${README_MUST_O1[@]}"; do
      grep -q "$phrase" "$R_O1" || die "O1 の README に「${phrase}」がありません: $(basename "$(dirname "$R_O1")")"
    done
    # ⚠️★ 「G1 の文面を流用していないか」を機械で見る。★ O1 に課題ページは無い。
    for phrase in "課題のページ" "block01.html"; do
      ! grep -q "$phrase" "$R_O1" || die "⚠️ O1 の README に G1 の文面（${phrase}）が混ざっています"
    done
  done
fi

rm -rf "$V"

# ★ macOS zip 自体にも余計なものが無いことを機械で確かめる（Windows 側と対称の検査）。
#   ⚠️ `--sequesterRsrc` は __MACOSX/ へ集めるだけで消さない。`zip -d` 後にここで確定させる。
python3 - "$OUT/${LABEL}_実施用_macOS.zip" <<'PY' || exit 1
import sys, zipfile
p = sys.argv[1]
names = zipfile.ZipFile(p).namelist()
junk = [n for n in names if "__MACOSX" in n or n.endswith("/.DS_Store") or n == ".DS_Store"]
if junk:
    sys.exit(f"[make-common-app-zip] ✗ macOS zip に余計なものが入っています: {junk[:3]}")
print(f"[make-common-app-zip] macOS: 余計なもの無し ✅ ({len(names)} エントリ)")
PY

note "macOS: 展開して検査 ✅（署名 / 実行ビット / ${MODE}.mode / セットアップ自己検査 / README 文言 / __MACOSX 不在）"

# ★ Windows zip は「Windows で化けないこと」を機械で確かめる。
#   ⚠️ 目で見て判断しない（macOS の unzip は化けて見えても Windows では正しいことがある）。
python3 - "$OUT/${LABEL}_実施用_Windows.zip" "$LABEL" "$S1_AUDIENCE" <<'PY' || exit 1
import struct, sys, zipfile
p = sys.argv[1]
with open(p, "rb") as fh:
    d = fh.read()
i = d.find(b"PK\x03\x04")
flag = struct.unpack_from("<H", d, i + 6)[0]
if not (flag & 0x0800):
    sys.exit("[make-common-app-zip] ✗ Windows zip の UTF-8 フラグ (bit 11) が立っていません")
names = zipfile.ZipFile(p).namelist()
junk = [n for n in names if "__MACOSX" in n or n.endswith("/.DS_Store")]
if junk:
    sys.exit(f"[make-common-app-zip] ✗ Windows zip に余計なものが入っています: {junk[:3]}")
label = sys.argv[2]
root = f"{label}_実施用_Windows/"
if not any(n.startswith(root) for n in names):
    sys.exit("[make-common-app-zip] ✗ Windows zip の中のフォルダ名が壊れています")

# ⚠️★★ **中身も見る**（Codex 指摘・2026-08-28）。★ 旧版はフォルダ名・UTF-8・ゴミしか見ておらず、
#   macOS 側（展開してマーカー / 署名 / README を検査）より**明らかに弱かった**。
#   ⚠️ O1 は **Windows が主ターゲット**なので、弱いほうが本命という逆転が起きていた。
base = {n[len(root):] for n in names if n.startswith(root)}
mode = {"O1": "o1", "S1": "s1"}.get(label, "g1")
# ★ 段 1 は O1 の器の上で動くので o1.mode も要る。
need = {"g1": ["g1.mode"], "o1": ["o1.mode"], "s1": ["o1.mode", "s1.mode"]}[mode]
forbid = {"g1": ["o1.mode", "s1.mode", "eh3.mode"], "o1": ["g1.mode", "s1.mode", "eh3.mode"],
          "s1": ["g1.mode", "eh3.mode"]}[mode]
missing = [f for f in need + ["gse-next.exe", "pubkey.txt", "g1-submit.json"] if f not in base]
if missing:
    sys.exit(f"[make-common-app-zip] ✗ Windows zip に足りないものがあります: {missing}")
mixed = [f for f in forbid if f in base]
if mixed:
    sys.exit(f"[make-common-app-zip] ✗ Windows zip に {mixed} が混ざっています（★ マーカーの取り違え）")
if mode == "s1":
    body = zipfile.ZipFile(p).read(root + "s1.mode").decode("utf-8").strip()
    want = "audience=" + sys.argv[3]
    if body != want:
        sys.exit(f"[make-common-app-zip] ✗ Windows zip の s1.mode の中身が {want} ではありません")
    if root + "s1-release-tag.txt" not in names:
        sys.exit("[make-common-app-zip] ✗ Windows zip に s1-release-tag.txt がありません")
if not any(n.endswith(".bat") for n in base):
    sys.exit("[make-common-app-zip] ✗ Windows zip に launcher (.bat) がありません")
if mode in ("o1", "s1") and "README_先に読む.txt" not in base:
    sys.exit("[make-common-app-zip] ✗ O1 の Windows zip に README_先に読む.txt がありません")
if any(n.startswith("block") and n.endswith(".html") for n in base):
    sys.exit("[make-common-app-zip] ✗ Windows zip に課題ページが入っています（共通側に入れてはならない）")
print(
    f"[make-common-app-zip] Windows: UTF-8 フラグ ✅ / 余計なもの無し ✅ / "
    f"{mode}.mode ＋ launcher ＋ 必須ファイル ✅ ({len(names)} エントリ)"
)
PY

echo
note "できました:"
# ★ 今回のモードの zip だけを並べる（他のモードの zip を並べると、置く物を取り違える・/cross-review MEDIUM）。
for z in "$OUT/${LABEL}_実施用_"*.zip; do
  printf '    %s  %s B\n' "$z" "$(wc -c < "$z" | tr -d ' ')"
done
echo
if [ "$MODE" = s1 ] && [ "$S1_AUDIENCE" = participants ]; then
  # 段 1 の 3 名向けの共通のフォルダ。これをそのまま配らず、人ごとの台本で割付の表を足してから配る（2026-12-07）。
  echo "[make-common-app-zip] ⚠️ これは段 1 の 3 名向けの **共通のフォルダ**です。そのまま配らず、人ごとの台本で割付の表を足してから配ること:"
  echo "      bash \"$REPO/scripts/make-s1-person-folder.sh\" --os macos --pid P0xx ...（Windows の人は --os windows）"
elif [ "$MODE" = s1 ]; then
  # ⚠️ 段 1 の本人用（判断 9・10）。他の参加者に渡すと、同意文書の承認の前に問いの出る版が渡る。
  echo "[make-common-app-zip] ⚠️ これは **研究者本人の試し（R5）の配布物**です。共通の Drive に置かず、他の人に渡さないこと。"
  echo "[make-common-app-zip] ★ 使う前に通す: bash \"$REPO/scripts/check-s1-release-readiness.sh\" --audience self \\"
  echo "      --dist \"$OUT/${LABEL}_実施用_Windows.zip\" --dist \"$OUT/${LABEL}_実施用_macOS.zip\""
else
  echo "[make-common-app-zip] ★ Drive に置くのは上の **zip だけ**です（フォルダのまま置かない）。"
fi
echo "[make-common-app-zip] ⚠️ g1-submit.json はシークレットを含みます。共有範囲に注意してください。"
