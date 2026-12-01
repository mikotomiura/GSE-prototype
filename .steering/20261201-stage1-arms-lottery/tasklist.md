# タスクリスト: 段 1 の 3 つの腕のくじ

- [x] 引き継ぎ・ADR-060・判断 26〜33・調停器を読む
- [x] 研究者に聞く: 誘いの窓（3 分）・区切りの記録（生の量）（判断 1・2）
- [x] 調停器: 腕・くじ・設定・版（`s1-arbiter-2`）・どの腕も空けと上限に数える・層化にも腕
- [x] 駆動役: 腕の行・(a) だけカード・(b) の誘いの窓（時間・挟む・一時停止・終了・取り消し）
- [x] 記録: `probe_arm`・`probe_invite`・`probe_frame` の腕の欄・capabilities・削除の区間・schema_dto・`current.json`
- [x] 信号の口: `s1_invite_state { open }`
- [x] 再生: 腕と生の量の照合・`s1-arbiter-1` の読み込み・`arm_assignment_mismatch`・`bin/replay.rs` の読み飛ばし
- [x] テスト: `cargo test --workspace`・clippy `-D warnings`・`emit_schema` の照合・golden の `--snapshot`
- [x] 本人の v1 の記録 50 本で、元の版と新しい版の `--probes` の出力が（足した欄を除き）同じ
- [x] functional-design §3.7b・glossary「腕（段 1）」
- [x] /cross-review（Codex を含む）2 巡と指摘の直し（判断 7〜10）
- [ ] コミット（push・PR は研究者に確かめる）
- [ ] gse-dataset の schema の同期（main へ移すとき・判断 6）
