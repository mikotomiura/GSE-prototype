# tasklist

- [x] 調停器: `SuppressReason::Bookmark`・`TickInput.bookmark_toggles_ms`・無作為と層化の判定・テスト
- [x] 段 1 の駆動役: `TickEnv` にしおりの切り替え・`TickInput` へ渡す
- [x] 行種 `shiori`: logger・schema_dto・emit_schema・capabilities・bin/replay の読み飛ばし
- [x] 再生: `s1_replay.rs` の `Row::Shiori` と再生ループ・一致テスト
- [x] `shiori.rs`: 状態と操作の純粋な部品・テスト
- [x] 手跡の駆動役: `Effect::Hold`・保った 1 枚・テスト（長さで変わらない）
- [x] 窓: `handmark_stage.rs`・`handmark_edge_strip.rs` の emit・`HandmarkStage.tsx`・`HandmarkEdgeStrip.tsx` の止める・戻す
- [x] トレイ: 項目の出し入れ・照合・アイコンの差し替え・禁止語のテスト
- [x] `lib.rs`: 押下の配り・終了時の戻す行・一時停止の扱い
- [x] 印つきのアイコン（PNG ではなく実行時に描く・判断 7）
- [ ] 版 0.1.49
- [x] cargo test・tsc・emit_schema の照合・gse-replay --snapshot
- [ ] 研究者がこの Mac で画面を確かめる（on の日・off の日・アイコン）
- [x] code-reviewer ＋ security-checker
- [x] ADR-059・functional-design・glossary
- [x] /cross-review（判断 8）
- [ ] /finish-task（/cross-review に Codex を加える・gse-dataset を fetch してから照合）
- [x] 引き継ぎ: 机上の描き直しにしおりの区間（判断 6）・main への移し・事前登録 A5 への行の形（`/Users/johnd/GSE-prototype/.steering/_handoff/next-session-gse-shiori-release-and-prereg-rest.md`）
