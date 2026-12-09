# 段 1 の開いたままのカードの期限・終わりの行と、送り先の門

## 背景

- 回 2 で答えの行が無かった記録の途中の 2 件は、無作為のカードが答えられないまま開いていて、セッションの終わりで行を書かずに下ろされたものだった。11-29 の 1 件は約 22 時間開き、その間の問い（無作為 20・層化 87）が `card_open` で止まった（`.steering/20261117-stage1-self-run1/decisions.md` 判断 8・枝 `exp/gse-stage1-self-run2`）。
- 開いている問いのカードには期限が無く（`analysis/probe_arbiter.rs` の `CardOpen`）、終了の `finish_before_end` と一時停止の `on_pause_requested`（`s1_driver.rs`）は開いている問いのカードを行を書かずに下ろす。
- 本人の Mac を v0.1.54 に入れ替えたとき、`--config` に G1 の受け口（本線の `g1-submit.json`）を渡しても、組み立ての自己検査と段 1 の門は緑のままだった（判断 7）。
- 入口: `.steering/_handoff/next-session-gse-stage1-n3-before-release.md` §1。

## ゴール

3 名に配る前に、(1) 開いた問いのカードが次の問いを長く塞がず、(2) 終わり・一時停止で下ろしたカードにも答えの行が残り、(3) s1・o1 の組み立てと段 1 の門が O1 の受け口でない送り先を赤にする。

## スコープ

### 含むもの
- 問いのカード（無作為・層化）に 10 分の期限。超えたら `realtime_label`・`activity_label` を `skip_reason = expired` で書いて下ろす。
- 終了・一時停止で開いていた問いのカードに `skip_reason = ended` の 2 行。
- `logger::SkipReason`・`schema_dto::SkipReasonDto`・`schema/current.json`・`calibration_eval::SkipReasonKind`・`s1_replay` の数え。
- `make-common-app-zip.sh`（s1・o1）と `check-s1-release-readiness.sh` に、同梱の送り先が O1 の受け口と JSON で一致するかの検査と、G1 の送り先で赤になる対照。
- 3 名向けの README に、答えないカードは時間がたつと消える旨を 1 行。

### 含まないもの
- 同意の取り消し（`revoke`）は行を書かないまま（ADR-057 D3）。
- 同意文書と同意の版（`s1-n3-2`）は変えない。
- 無作為の空け（gap）の起点は今のまま（発火の時刻）。
- 版を上げた組み立て・本人の Mac の入れ替え（引き継ぎ §2）・関門の確かめ直し（§3）・事前登録の書き足し（§4）。
- 日の終わりの問いのカード（今までどおり日の切れ目・終了で閉じる）。

## 受け入れ条件

- [ ] 期限で下ろした後、次の無作為の候補が `card_open` で抑えられずに出る（テスト）
- [ ] 期限・終了・一時停止で、開いていたカードに `realtime_label` が 1 行だけ出る（テスト）
- [ ] 取り消しでは行が出ない（既存のテストが緑のまま）
- [ ] `superseded` との順（同じ tick で差し替えと期限が重なっても行は 1 つ）
- [ ] 再生（`gse-replay --probes`）が新しい 2 値を読み、記録どおりに回る
- [ ] 変異（期限の守りを外す）で上のテストが赤になる
- [ ] 組み立てと門が G1 の送り先で赤（selftest の対照）、O1 の受け口で緑
- [ ] `cargo test`・schema の parity・/cross-review（Codex を加える）

## 関連ドキュメント

- ADR-057（カードの一手・D3 取り消し）・ADR-058（手応えの 4 択）
- `docs/preregistration-stage1.md` S1-A4（遅れの上限 10 分）・S1-F9（枝 `docs/stage1-prereg-values-and-stop-rule`）

## 運用メモ
- /reimagine 適用: No
- 理由: 分岐（期限の長さ・対象・一時停止・本人への説明）は研究者が 2026-12-09 に AskUserQuestion で選んだ。残る設計は既存の `superseded` の経路に揃える小さな拡張で、案が割れない。
