# 段 1 の右の縁のしおりのタブ（Windows の窓）

## 背景

ADR-060 D4 は、段 1 の画面の右の縁の中ほどに、しおりのタブを両 OS・全日で置くと決めた。
Mac のタスク（`.steering/20261201-stage1-tab-macos/`・枝 `feature/s1-tab` のコミット ca5f0e5c）が、
OS に依らない部分（`s1_tab.rs` の形と提示の記録・押す経路 `s1_tab_press`・しおりの全日の口・`s1_tab` 行・
React の `S1Tab.tsx`・M11 の検査）と macOS の窓の層（`s1_tab_window.rs`）を作った。
Windows には窓の層が無く、`s1_tab_sync` は `emit_to` するだけで窓が無い（`capabilities` も `s1_tab` を宣言しない・判断 4）。

引き継ぎ: `.steering/_handoff/next-session-gse-stage1-tab-windows.md`。

## ゴール

1. Windows で、主画面の作業領域の右端の中ほどに、しおりのタブを置く窓の層を作る。
   - 焦点を取らない・タスクバーに出さない・常に前面（`WS_EX_NOACTIVATE`・`WS_EX_TOOLWINDOW`・topmost・`WM_MOUSEACTIVATE` で `MA_NOACTIVATE`）。
   - 窓 = タブの大きさだけ。伸び縮みは窓ごと動かす（WebView2 の透明な窓はクリックを後ろへ通さない・Tauri #11461 ほか）。
   - 共有から外す: `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)` → `GetWindowDisplayAffinity` で読み返し、効いていなければ出さない（fail-closed・Mac と同じ）。
   - 形の知らせは macOS と同じく「窓の大きさと同じ世代で確かめてメインスレッドで送る」（Mac 判断 11）。
2. 提示の記録（PC-12）: 250ms ごとに `s1_tab_presence_sample(伸びきったか, 見えているか)`。読めないときは見えていない側に倒す。
3. しおりの全日の口（段 1 の駆動スレッド）が Windows でも立つことを確かめる。
4. `capabilities.rs` の `HAS_S1_TAB_WINDOW` を Windows でも真にし、M11 の検査に Windows の窓のファイルを入れる。

## スコープ

### 含むもの
- `src-tauri/src/s1_tab_window_windows.rs`（または同等）・`lib.rs` の `#[cfg]` の配線・`capabilities.rs`・`s1_tab_guard.rs`・Cargo.toml の windows crate の feature。
- G-GEAR での `cargo test`・clippy・`emit_schema`・golden・実機の確かめ。

### 含まないもの
- OS に依らない部分の作り直し（不具合を見つけたら研究者・Mac 側に返す）。
- 値（大きさ・色・速さ）の変更。
- 会議アプリの画面共有の確かめ（Mac 判断 9 と同じく研究者に聞く）。
- PR の作成（引き継ぎ §3）。

## 受け入れ条件

- [ ] G-GEAR で `cargo test --workspace`・clippy `-D warnings`・tsc・`emit_schema` 一致・golden の `--snapshot` が緑。
- [ ] 開発版で: タブが右の縁に出る・押すと挟む／戻る・誘いで伸びて戻る（`GSE_DEBUG_S1_TAB_CYCLE=1`）・タブの外のクリックが後ろへ届く・押す前後で `GetForegroundWindow` が変わらない・`GetWindowDisplayAffinity` が `WDA_EXCLUDEFROMCAPTURE`。
- [ ] スクリーンショットにタブが写らない。記録に `shiori` の `by:"tab"` と `s1_tab` の on/off が出る。
- [ ] `/cross-review`（Codex）と security-checker。

## 関連ドキュメント

- ADR-060 D4・D5（Mac の枝 `docs/adr-060-stage1-redo`。要点は引き継ぎ §1）・ADR-026 PC-1〜PC-12・M11・ADR-059
- `.steering/20261201-stage1-tab-macos/`

## 運用メモ
- /reimagine 適用: No
- 理由: 設計は ADR-060 D4 と Mac のタスクの判断 1〜11 で閉じている。Windows の窓の作りは既存の手跡の Windows の窓（`feature/handmark-windows` 等）と Mac の `s1_tab_window.rs` の作法を写す。
