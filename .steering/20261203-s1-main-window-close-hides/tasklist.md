# tasklist

- [x] 原因の調べ（コード・ログ・記録の行種）と直し方・版の選択（研究者: × で隠す・v0.1.52）
- [x] 設計の承認（2026-12-03）
- [x] テストを先に: `close_request_action` の 4 通り（赤を確かめる）
- [x] `CloseAction`・`close_request_action`・`show_main_window` と `.on_window_event` の分岐
- [x] `.run` を `build`＋`run` にし、macOS の `RunEvent::Reopen` で本体の窓を出す
- [x] トレイに「記録の画面を開く」
- [x] `App.tsx` のコメント
- [x] cargo test（lib）・clippy・npm run build
- [x] 開発版で確かめる（× で隠れてプロセスが残る・トレイで開く・Dock で開く。トレイで終わるのは未確認・下の記録）
- [x] code-reviewer＋security-checker（HIGH なし・下の記録）
- [x] /finish-task（/cross-review・コミット。push は研究者に確かめてから・PR は作らない）
- [x] v0.1.52 の版上げとリリース（研究者の承認・2026-12-03・下の記録）

## 記録

- テストを先に書き、`close_request_action` が無いことで赤になるのを確かめた（E0425）。実装の後、`cargo test --lib` は 1513 passed・0 failed。clippy の新しい警告なし（`block v0.1.6` の将来の非互換の警告は前から）。`npm run build` 緑。
- 開発版で確かめた（2026-12-03 18:07〜18:12 JST・identifier `com.johnd.gse-next.closehide`・実行ファイル名 gse-dev・一時の HOME・本人の gse-next pid 3832 には触れていない・自動起動の plist は本人の版のまま）:
  - 本体の窓の × を CGEvent で押した（AX で読んだ閉じるボタンの中心・押す前に最前面が開発版の窓であることを CGWindowList で確かめた）→ `main window close requested -> hidden (O1: ...)` の行が出て、プロセスは残り、窓は onscreen=false。
  - pid を宛先にした reopen の Apple Event（`kAEReopenApplication`・LaunchServices を通さない）→ 窓が onscreen=1 に戻った。
  - もう一度 × で隠し、トレイの「記録の画面を開く」を押した → 窓が onscreen=1 に戻った。合成のクリックではトレイのメニューが開かなかった（メニューの窓が出ない）ため、研究者が押した。AX で、開発版のメニューの並びが「状態・区切り・記録の画面を開く・しおりを挟む・GSE を終了」であることを読んだ（本人の版のメニューにはこの項目が無い）。
  - 隠していた間も記録は 1 本のファイルに続いた（`feat` 124 行・ファイルの更新時刻が隠した後）。`shutdown` の行は 0。
  - 確かめていないもの: トレイの「GSE を終了」で終わること（コードは変えていない）。Windows の実機（CI でコンパイルとテスト）。
- 片付け: 開発版を pid で止め、置き場を消した。デスクトップに撮影の残りなし。

## レビュー（Step G・2026-12-03）

- security-checker: HIGH なし。MEDIUM 1（トレイが作れなかったとき O1 で × を押すと表示も出し直す道も無いまま記録が続く）→ 直した: `TRAY_READY` を `tray::setup` の成功で立て、立っていなければ O1 でも `ShutDown`。テスト `in_o1_without_tray_main_window_close_still_shuts_down` を足した（実装と同時に書いた・先に赤は見ていない）。LOW 3: Windows 11 はトレイのアイコンを既定で隠す／「すぐ止める」は本体の窓にしか無く隠した後は 3 手／本体の窓に content protection が無い（前から）→ 今回は直さず、引き継ぎの候補。
- code-reviewer: HIGH なし。MEDIUM 1（隠した窓の WebView のタイマーが止まりうる。O1 では何も進めないので今は困らない）→ design.md に前提として書いた（`INTERVENTION_ENABLED.store(false)` が O1 の分岐にあることを一次で確かめた）。LOW: 古いコメント 2 か所（`lib.rs` の session_end の 3 経路・`tray.rs` のモジュールの doc）→ 直した。single-instance の callback → `show_main_window` に揃えた。Cmd+Q が `ExitRequested` を経て `shutdown()` を通らない（前からの抜け）→ 引き継ぎの候補。トレイの並びのテストが無い → コメントで足りるとして見送り。
- 直した後: `cargo test --lib` 1514 passed・0 failed。clippy の新しい警告なし。fmt の後の hunk は全部今回の変更の分。

## /cross-review（2026-12-03・Claude ∥ Codex）

- Codex は走った（rc=0・本線の台帳で約 25.3k トークン・wrapper は本線の `run-codex-review.sh` を cwd だけ s1-arms の 3 ファイルに向けた scratchpad の写しで回した。secrets-filter・予算・台帳は本線のまま）。両者一致の HIGH なし。
- 採った: `hide()` の失敗を `tracing::warn!` にし、成功の行は成功のときだけ出す（Codex P3・Claude と弱い一致）。
- 部分的に採った: テストが判定の関数だけで配線（`prevent_close`・`hide`・Reopen）を見ていない（Codex P2）→ 配線は macOS の開発版で確かめた。自動テストは足さない（UI の配線で、テストに実行環境が要る）。
- 済み: 隠れた窓の JS のタイマー（Claude のみ）→ design.md に前提を書いた。O1 では何も進めない。
- 直した後: close のテスト 4 本緑・clippy の新しい警告なし。

## 残り（引き継ぎの候補）

- Windows の実機: × で隠れる・トレイの「記録の画面を開く」で出る・スタートから開き直すと出る（single-instance の callback は `second-instance-blocked` の通知も出すので、O1 の出し直しで紛らわしくないかを見る）。CI はコンパイルとテストだけ。
- トレイが作れなかったときに × で終わることの実機の確かめ（判定はテスト済み）。
- 前からの抜け: macOS の Cmd+Q が `ExitRequested` を経て `shutdown()` を通らない。今回 run の closure ができたので捌く場所はある（`code: None` だけを `prevent_exit`→`shutdown_and_exit`、`app.exit(0)` からの `Some(0)` は通す）。
- Windows 11 はトレイのアイコンを既定で隠す（配布の手順で常に表示にするか）／トレイに「すぐ止める」を置くか／本体の窓の content protection。

## v0.1.52（2026-12-03）

- 研究者の承認で push（81ffcf36・d0655b2f）。枝の CI（run 47075005608・d0655b2f）は緑: check（gse-mac-selfhosted・gse-win-selfhosted）・frontend-check。81ffcf36 の run は次の push に置き換わって cancelled（中身は d0655b2f に含まれる）。
- タグ `v0.1.52`（注釈つき・d0655b2f）を push。release の run 47077858171 は緑（build-macos・build-windows・release）。資産: `gse-next_0.1.52_aarch64.dmg`（11048233 バイト・SHA-256 `e701d20569053824824475ef0d1d648fa06cfc198f9a066b720d3e5582797a0c`）・`gse-next.exe`・`gse-submit.exe`・`gse-unpack(.exe)`。
- dmg の中身: 版 0.1.52・identifier `com.johnd.gse-next`・実体に `s1-self-trial-1` が 1・`s1-n3-1` が 0・「記録の画面を開く」が 1・`main window close requested -> hidden` が 1・`STAGE 1 MODE ENABLED` が 1。同意の版は v0.1.51 から変わっていない（`git diff 789cd819 81ffcf36 -- src-tauri/src/submission.rs` に CONSENT_VERSION の行なし）。
- 入れ替えの手順書（`.steering/20261202-stage1-v050-overlay-focus/swap-runbook.md`）を v0.1.52 に読み替え、入れ替えの日に × で隠れることを見る項目を足した。
