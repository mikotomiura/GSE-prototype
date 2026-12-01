# タスクリスト: 段 1 の右の縁のしおりのタブ（Windows の窓）

- [x] fetch・引き継ぎ・Mac の記録（`.steering/20261201-stage1-tab-macos/`）・Mac の窓・OS に依らない部分・M11 の検査を読む
- [x] 作業ツリー `C:\wt\s1-tab-windows`（枝 `feature/s1-tab-windows`・`origin/feature/s1-tab` から）
- [x] G-GEAR で GSE が動いていないことを確かめる（2026-12-02・プロセス無し）
- [x] 窓の層 `s1_tab_window_windows.rs`（NOACTIVATE・TOOLWINDOW・topmost・`MA_NOACTIVATE` のサブクラス・`WDA_EXCLUDEFROMCAPTURE` の読み返し・窓 = タブ・伸び縮み・見張り）
- [x] 幾何 `geometry::frame_px`（純粋・テスト）
- [x] 配線（`lib.rs`）・`capabilities.rs`（Windows でも `s1_tab`）・Cargo.toml・`s1-tab.json`
- [x] M11 の検査に Windows の窓（禁じる名前・焦点・世代の順・仕込みで赤）
- [x] clippy `-D warnings`・`cargo test --workspace`（lib 1420）・tsc・fmt・`emit_schema` の照合・golden の `--snapshot`（15 一致）
- [x] 開発版（identifier を変え・`USERPROFILE` を一時フォルダに）で実機の確かめ: 右の縁・押すと挟む／戻る・誘いで伸びる・外のクリックが後ろへ・前面の窓が変わらない・affinity・スクリーンショットに写らない・記録
- [x] 研究者に画面を見てもらう（「このままでよい」）・会議アプリの共有と録画は「みなし」（判断 8）
- [x] `/cross-review`（Codex）と security-checker（1 巡目を判断 5 で直した・2 巡目は下）
- [x] コミット・push（研究者が承認・PR は作らない・判断 8）
- [x] `/cross-review` 2 巡目（直した差分の境界・判断 7 で直した）
