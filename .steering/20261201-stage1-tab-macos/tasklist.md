# タスクリスト: 段 1 の右の縁のしおりのタブ（macOS）と、しおりの全日化

- [x] 引き継ぎ・ADR-060 D4/D5・ADR-026・ADR-059・腕のくじの記録・既存の窓を読む
- [x] 研究者に聞く: 入口の記録（by=tab）・提示の記録（s1_tab）・一時停止の間は隠す（判断 1〜3）
- [x] 純粋な部分: `s1_tab.rs`（形・提示の記録・幾何）・`shiori` の `by: Tab`
- [x] 記録: `s1_tab` 行（logger・schema_dto・current.json・capabilities〔macOS だけ〕・redaction・bin/replay）・`shiori.by=tab`
- [x] 配線: しおりの全日の口（段 1 の駆動スレッド）・押す経路（`s1_tab_press`）・形の同期・一時停止・終了
- [x] macOS の窓: `s1_tab_window.rs`（NSPanel・クリックを受ける・窓 = タブ・伸び縮み・共有から外す fail-closed・見張り）
- [x] React: `S1Tab.tsx`・`main.tsx`・`capabilities/s1-tab.json`
- [x] ADR-026 M11 の検査（`s1_tab_guard.rs`・仕込みで赤を確かめる）
- [x] テスト: `cargo test --workspace`・clippy `-D warnings`・tsc・`emit_schema` の照合・golden の `--snapshot`
- [x] 画面の確かめ（研究者・判断 7）と、合成のクリックでの確かめ（判断 8・前に出る不具合を直した）
- [x] 画面共有・収録は手跡と同じ仕組みでみなし（研究者の判断・判断 9。会議アプリと収録は手跡も含めて未確認）
- [x] /cross-review（Codex を含む）と security-checker（判断 10 で直した）
- [x] コミット・push（研究者が確かめた・PR は作らない）
- [x] push の前に `cargo clean`（空きが 8 GiB を下回っていた）
