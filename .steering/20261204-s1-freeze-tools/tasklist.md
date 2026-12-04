# タスクリスト

## 道具 1: 腕だけを引き直す再生の口

- [x] 資料を読む（草案 S1-K・R・§5.3・§6、`probe_arbiter.rs`、`s1_replay.rs`、`bin/replay.rs`）
- [x] テストを先に書く: `arm_seed_changes_only_the_arms`（調停器）
- [x] `Arbiter::with_arm_seed`（本番の既定は `frame_seed`・版は据え置き）
- [x] テストを先に書く: 元の鍵で記録の腕の列が再現される・種で腕だけが変わる・開いているカードの経路・記録の (a) が外れる
- [x] `run_phase` に引き直し、`redraw_arms`、`ArmsRedrawReport`
- [x] 変異で検査が効くことを確かめる（鍵を無視・長さを無視・記録のカードを使い続ける の 3 つ）
- [x] CLI `--arm-seed`・`--arm-redraws`・`--arm-recorded-key`・`--arm-new-card-ms`（既定値なし）と引数の検査
- [x] `cargo test --workspace`・clippy が緑
- [x] 本人の記録（v0.1.49）で、差し替えない `--probes` の出力が変更前の binary と byte-equal（4 ファイル・どれも一致 172 件前後）
- [x] 本人の記録で `--arm-recorded-key`・`--arm-seed` を回す（腕なしなので機会は 0・止まらない・base_mismatches 1 は通常の照合の missing 1 と同じ）
- [ ] ここで研究者に報告して止める

## 道具 2: 解析の script（区切りの後）

- [ ] `experiments/20261204-stage1-arms-analysis/` の雛形（SEED・config・run.sh・notes.md）
- [ ] 機会ごとの結果の量（止まりの総長・しおり・最初の作業の打鍵までの時間）
- [ ] Δ・層別の重み・無作為化検定（道具 1 を呼ぶ）
- [ ] 鏡の正答率と Wilson の区間
- [ ] 合成のデータの自己検査（効果なし・効果あり）
- [ ] 本人の v0.1.49 の記録で読めることを確かめる

## 完了

- [ ] `/cross-review`（Codex を加える）
- [ ] コミット（push は研究者に確かめてから・PR は作らない）
