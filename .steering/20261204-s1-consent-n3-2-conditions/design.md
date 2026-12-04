# 設計: メモの欄（条件 16）・戻る時の感じ（条件 17）・同意の画面（条件 6・19）

## アプローチ

### 条件 16 しおりのメモの欄

- 流れ（判断 6）: タブかトレイで挟むと、その場で挟まる（今と同じ行・同じ時刻）。続けて、タブの横に一行の欄の小さな窓（ラベル `s1-memo`）が出て焦点を取る。Enter で置き、Esc・何も書かずに外を押す・30 秒ほど触れないで閉じる。戻すとき（タブ・トレイ）に、メモがあれば同じ窓に一度だけ見せ、閉じたら消す。
- メモの文字の置き場所: `s1-memo` の webview の JS のメモリ（React の状態）だけ。invoke にも emit にも載せない。窓は閉じずに隠すだけにして、戻すときまで文字を保つ。窓が作り直された・再読込された・アプリを終了したときは文字が消え、戻すときに何も見せない（失ってもよい側に倒す）。backend は文字を一度も受け取らないので、ディスク・NDJSON・applog・tracing・送信物に出る道が構造上ない。
- 欄を開いていた区間の行: 新しい行種 `shiori_memo`。`{"type":"shiori_memo","t":閉じた時刻,"open_ts":開いた時刻,"closed_by":"enter|esc|blur|timeout|return|pause|quit"}`。書いたかの欄はつくらない（改訂の判断 1）。開いた時刻は backend が窓を出した時刻、閉じた時刻は窓からの `s1_memo_closed(closed_by)`（引数は閉じ方だけ）か、backend 側で閉じたとき（戻した・一時停止・終了）。区間の削除は `open_ts`〜`t` を区間として持つ（`s1_tab`・`probe_invite` の先例）。
- 戻すときに見せる窓は「欄」ではない（入力欄が無い）ので行を書かない。戻した時刻は `shiori` の行にある。
- 手跡の 1 枚: 挟んだ時点の 1 枚を保って見せる処理は今もある（`handmark_driver` の Hold・背景と縁の帯）。新しく足さない。
- 窓の作り:
  - macOS: タブと同じく NSPanel（`overlay_panel::convert_overlay_to_panel` と activation を止める処理）にし、欄を出すときだけ key にする（非アクティブ化パネルは、アプリを前に出さずに key になれる。隠すと key は元のアプリへ戻る）。⚠️ overlay は IME の件で key にしていない（`overlay_panel.rs:147-159`）。メモの窓は打たせるのが目的なので key にするが、出ている間だけにする。
  - Windows: 通常の焦点を取る窓（`always_on_top`・`skip_taskbar`・装飾なし）。隠すと Windows が前の窓へ焦点を返す。実機の確かめは G-GEAR（配る版で・条件 16 の残り）。
  - 両 OS とも画面の取り込みから外し、読み返して外れていなければ出さない（タブの `s1_tab_window*.rs` の fail-closed と同じ）。
  - capability は `capabilities/s1-memo.json`（`windows: ["s1-memo"]`・listen だけ）。
- 打鍵の扱い: 欄で打ったキーは、ほかの打鍵と同じく key 行に残る（注 G のとおり）。解析は `shiori_memo` の区間を介入の区間として除く（道具 2）。
- 鍵の順: メモの窓の状態は新しい葉のロック（`S1_MEMO`）に置き、`SHIORI`・手跡・`S1_TAB` のロックを持ったまま窓を出さない（`shiori_press` の後、ロックを放してから開く）。

### 条件 17 戻る時の感じ

- `probe_arbiter.rs` の `DayRecord` に `bookmarked: bool`（serde の既定 false。本人の `~/.gse/s1_day_state.json` を読めるまま）。しおりを挟んだとき、挟んだ時刻の現地の日（4:00 区切り・`eh3::local_day`）の印を立てる。
- 日の問いを出すとき、対象日（当日も拾い直しも・判断 2）の印が立っていればカードに 2 つ目の問いを出す（`DayCard`・`S1CardView::Day` に `ask_return`）。
- `record_day_question` に `return_feel: Option<u8>`。行 `day_question` に `return_asked: bool`・`return_feel`（答えて 1..5 のときだけ数・それ以外 null）。2 つ目だけ答えないことは `answered=true` かつ `return_feel=null` で表す。`items_version` を `dq-draft-2` に上げる。
- 文面（承認済みの注 E）: 「今日、しおりを挟んで離れたあと、作業に戻るのはどうでしたか」1（戻りにくかった）〜5（戻りやすかった）。拾い直しでは「昨日、…」。

### 条件 6・19 同意の画面

- `S1ConsentPanel.tsx` を s1-n3-2 の本文に合わせた（くじ・タブ・しおりとメモ・課題・戻る時の感じ・4 択の答え方・取り消しの扱い）。済み。

### 条件 18

- この枝の定数は変えない。点検の script `check-s1-release-readiness.sh` の参加者向け（`--audience participants`）で、同意文書の版（状態の表の `s1-n3-2`）と配る版の `S1_PROBE_CONSENT_VERSION` が一致しなければ赤にする（今の script が版を見ているかは実装の前に確かめる）。

## 変更対象ファイル

- `src-tauri/src/shiori.rs` — `Effect::MemoOpen`（挟んだ）・`Effect::MemoShow`（戻した）を足す。行は書かない（純粋な部分）
- `src-tauri/src/s1_memo.rs`（新）— メモの窓の状態（開いた時刻・閉じ方）の純粋な部分と行の組み立て
- `src-tauri/src/s1_memo_window.rs`（新・macOS と共通の窓の作り）、必要なら `_windows.rs`
- `src-tauri/src/lib.rs` — 窓の配線・コマンド `s1_memo_closed`・一時停止と終了での閉じ
- `src-tauri/src/logger.rs`・`schema_dto.rs`・`schema/current.json`・`capabilities.rs`・`redaction.rs`・`bin/replay.rs`・`s1_replay.rs` — 行種 `shiori_memo`・`day_question` の 2 欄
- `src-tauri/src/analysis/probe_arbiter.rs`・`s1_driver.rs` — 戻る時の感じ
- `src-tauri/capabilities/s1-memo.json`（新）・`src/main.tsx`・`src/components/S1Memo.tsx`（新）・`DayQuestionCard.tsx`・`probeTypes.ts`
- `experiments/20261204-stage1-arms-analysis/scripts/analysis.py`・`selftest.py`・`notes.md`
- `scripts/check-s1-release-readiness.sh`（条件 18）
- docs: `docs/functional-design.md`・`docs/glossary.md`（新しい語があれば）

## 既存パターンとの整合

- 窓はタブ（`s1_tab_window*.rs`）の作り・取り込みの除外の読み返しに乗る。焦点を取る点だけが違う。
- 行は `s1_tab`（`t` と経過）・`probe_invite`（`scheduled_ts`〜`t`）の区間の先例に乗る。
- 打ち込みの文字を backend に渡さない作りは鏡の課題（`MirrorTaskCard.tsx`）と同じ。今回は加えてテストで縛る。

## テスト戦略

- `cargo test`: `shiori_memo` の行の形（文字の欄が無い・鍵 `t`・区間の削除で消える）、schema の全行種の網羅テスト、日の問いの `bookmarked` の印（当日・拾い直し・4:00 の境界・古い状態ファイルが読める）、`return_feel` の範囲外の拒否。
- 文字が漏れないことの縛り: (1) `S1Memo.tsx` の invoke・emit の呼び出しに文字の変数が渡らないことを静的に検査する script（`scripts/` の grep の検査・偽陰性を変異で確かめる）、(2) `S1Memo.tsx` が localStorage・sessionStorage・IndexedDB を使わないことを同じ検査で、(3) backend のコマンド `s1_memo_closed` の引数が閉じ方の enum だけであること（型で縛る）。
- `tsc`・`cargo clippy`・`emit_schema` の byte-equal・`gse-replay --snapshot` の回帰。
- 道具 2 の自己検査に `shiori_memo` の合成の区間を足す。
- 手動: 開発版（本人の版と並べて起動・macos-app-verification Skill）で、挟む → 欄が出て焦点を取る → 日本語で打てる → Enter で閉じて焦点が元のアプリへ戻る → 戻すとメモが一度出る、を見る。⚠️ この Mac の研究者のアカウントで新しい版の段 1 の同意を押さない（memory: s1-consent-mark-single-file）。同意が要る画面の確かめは shim のハーネスか、同意の印のファイルを分けた起動で行う（実装の前に方法を確かめる）。Windows の実機は G-GEAR（配る版で）。
