# design —— 段 1 の開いたままのカードの期限・終わりの行と、送り先の門

## アプローチ

### A. 期限と終わりの行（Rust）

1. `logger::SkipReason` に `Expired`・`Ended` を足す（`as_str`・`parse`・`ALL`・網羅の印）。`schema_dto::SkipReasonDto` と `emit_schema` の出力・`calibration_eval::SkipReasonKind`・`s1_replay` の `SKIP_REASONS` もそろえる。UI のコマンド（`record_realtime_skip`・`record_probe_skip`）は 2 値を拒む（調停器・駆動役だけが書く）。
2. `s1_driver.rs`:
   - 定数 `S1_PROBE_CARD_EXPIRE_MS = 600_000`。
   - `Effect::Superseded` を `Effect::ProbeUnanswered { t, card, reason: Unanswered }`（`Superseded`・`Expired`・`Ended`）に広げる。
   - `tick` の終わりで、開いている（debug でない）問いのカードが `wall - shown_ts >= 期限` なら下ろして `Expired`。
   - `finish_before_end` と `on_pause_requested` は開いていた問いのカードに `Ended`。`revoke` は変えない。
3. `lib.rs`: `emit_s1_superseded` を `emit_s1_unanswered(log_tx, t, card, reason)` にして 3 値を書く。6 択の行を組む関数の許可の一覧（テスト）を直す。
4. `s1_replay.rs`: 2 値を読み、数え（`c.superseded` の隣）に `expired`・`ended` を足す。区間の閉じは今のまま（ラベルの時刻）。引き直し（`redraw_card_end`）で新しく開いたカードの閉じに期限を入れる。

### B. 送り先の門（bash）

- 基準の受け口 = `--o1-ref <path>`。省くと本線のチェックアウト（`git rev-parse --git-common-dir` の親）の `Form_O1/o1_submit.json`。無ければ赤（fail-closed）。
- `make-common-app-zip.sh`: `--mode o1|s1` で `--config` の JSON が基準と一致しなければ止める（値は出さない）。selftest に G1 の送り先で止まる対照と O1 の受け口で通る対照。
- `check-s1-release-readiness.sh` [4]: 配布物の `g1-submit.json` が基準と JSON で一致するか。selftest に一致しない配布物で赤になる対照。

### C. README

- 3 名向けの README に「答えないカードは 10 分で消えます」の 1 行。

## 変更対象

- `src-tauri/src/logger.rs`・`schema_dto.rs`・`schema/current.json`・`analysis/calibration_eval.rs`・`s1_driver.rs`・`lib.rs`・`s1_replay.rs`
- `experiments/20260801-controlled-friction-task/make-common-app-zip.sh`・`scripts/check-s1-release-readiness.sh`・3 名向けの README

## テスト戦略

- 駆動役: 期限で下ろした後に次の無作為が出る／期限の前は出ない／終了・一時停止で 1 行／取り消しで 0 行／差し替えと期限が同じ tick で重なっても 1 行。
- 再生: 期限の行を含む記録を記録どおりに回す。
- 変異: 期限の判定を外して赤になるのを確かめる（memory `guard-test-must-stub-guarded-action`）。
- bash: 両台本の selftest。
