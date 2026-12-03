# 段 1 の事前登録を ADR-060 に合わせて書き換える（草案・凍結しない）

## 背景

- ADR-060（main・PR #450・Proposed）は、段 1 の主の問いを、推定器と申告の関係（ADR-043 H1〜H3）から、腕のくじによる 2 つの比べ（D3 の 1 問いの代価・2 誘いの近い効果）と鏡（D6）に置き換えた。Migration 3 は「事前登録の書き換えと同意文書の改訂案を並行して作る」。
- 同意文書の改訂案は 2026-12-03 に書いた（枝 `feature/s1-v050`・未承認）。
- 事前登録 `docs/preregistration-stage1.md` の最新は、未マージの枝 `docs/stage1-prereg-values-and-stop-rule`（352aff5b・12-02）にある（値を埋め、attack-me の round 1・2 の直しを入れた版）。ADR-060 は入っていない。
- 引き継ぎ: `/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-prereg-adr060.md`

## ゴール

ADR-060 を反映した事前登録の草案を、枝 `docs/s1-prereg-adr060` にコミットする。凍結しない。値は推測で埋めない。

## スコープ

### 含むもの
- 主の問いを D3 の 1・2 に置き換える（結果の変数・比べ・1 人ごとの推論・無作為化検定）
- 層（無作為と層化の機会・手跡の日の種類・区切りか最中か）と、介入の操作の区間の除き方
- 鏡の判定の規則（本人の曲線・理想の観測者・攻撃者・上限の証明との対）
- ADR-043 の H1〜H3 を記述へ下げる（ADR-060 の「上書きの範囲」）
- 空欄の値の一覧（本人の段で決め、凍結の前に埋める）
- 同意文書の改訂案との突き合わせ
- §0 として、同意文書の改訂案の条件 26 を削除台帳へ移す（枝 `feature/s1-v050`・済み）

### 含まないもの
- 凍結・attack-me（凍結の前に回す。回すかは研究者に聞く）
- 解析の script・模擬（検出力の模擬は凍結の前の課題として書く）
- 実装の変更（腕の種だけを引き直す再生の口などは、要件として書くだけ）
- push・PR（push は研究者に確かめてから。PR は作らない）

## 受け入れ条件

- [ ] 主の問い・層・介入の操作の区間・鏡の規則・H1〜H3 の格下げが本文にある
- [ ] 空欄の値が一覧になり、本人の段で決めて凍結の前に埋めると書いてある
- [ ] 引用は登録済みの番号だけを使う（citation-ssot）
- [ ] 同意文書の改訂案との食い違いを記録し、あれば研究者に聞いた
- [ ] 研究者の選択を decisions.md に残した

## 関連ドキュメント

- `docs/adr/ADR-060-stage1-redo-arms-tab-mirror.md`・ADR-043・ADR-047 D4・D5
- 枝 `feature/s1-v050` の `src-tauri/src/logger.rs`・`analysis/probe_arbiter.rs`・`analysis/handmark/mirror/task.rs`
- 同 `.steering/20261201-stage1-arms-lottery/design.md`・`.steering/20261202-stage1-mirror/design.md`・`decisions.md`
- 同 `.steering/20261203-s1-consent-revision-adr060/consent-draft-s1-n3-2.md`

## 運用メモ
- /reimagine 適用: No
- 理由: 設計の判断は ADR-060 で済んでおり、このタスクは事前登録の文書の書き換え。事前登録が委ねた選択は研究者に AskUserQuestion で聞いた（decisions.md）。
