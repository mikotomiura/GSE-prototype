# 段 1 の調停器に 3 つの腕のくじを入れる（ADR-060 D2・D3）

## 背景

ADR-060（Proposed・枝 `docs/adr-060-stage1-redo`）は段 1 を作り直し、抑止の連鎖を通った機会ごとに
(a) 問う／(b) 誘う／(c) 何もしない を 1/3 ずつくじで割り付ける。主の問いは「問いの代価」（(a) と (c)）と
「誘いの近い効果」（(b) と (c)）で、結果は記録から機械で数える。そのために、調停器がくじを引き、
腕と確率を記録に残し、`gse-replay --probes` が腕まで本番と一致させる必要がある。

引き継ぎ: `/Users/johnd/GSE-prototype/.steering/_handoff/next-session-gse-stage1-arms-impl.md`。
判断 26〜33: `/Users/johnd/GSE-prototype/.steering/20261126-gse-concept-field-companion/decisions.md`。

## ゴール

- 調停器が、連鎖を通った機会（無作為の候補と層化の引き金）ごとに腕を種から引く。くじは連鎖の後。
  どの腕も空けと上限に数える（`record_fire` を腕の前に呼ぶ）。
- 記録: 機会ごとの腕・確率・区切りか最中かの生の量（`probe_arm`）と、誘いの開閉（`probe_invite`）。
- (b) の誘いの信号の口（画面への emit）を作る。タブの表示は次のタスク。
- `gse-replay --probes` が腕まで照合する。`ARBITER_VERSION` を上げ、v0.1.48 までの記録（`s1-arbiter-1`）の再生を壊さない。
- schema（`current.json`）と gse-dataset の schema を合わせる。

## スコープ

### 含むもの
- `probe_arbiter.rs` のくじ・設定・版、`s1_driver.rs` の写しと誘いの窓、`lib.rs` の行と emit、
  `logger.rs`・`schema_dto.rs`・`capabilities.rs`・`redaction.rs`・`bin/replay.rs`・`s1_replay.rs`、schema、gse-dataset の schema。

### 含まないもの
- 右の縁のタブの表示（次のタスク）。しおりを前期から全日にすること（タブのタスク）。
- しおりのメモ欄と、その打鍵の区間の印（同意文書の改訂の後）。
- 日の終わりの問いへの腕（当てない）・戻る時の感じの項目（同意文書の改訂の後）。
- AI の作業の区別（しない・判断 33）。鏡。
- 本人の版のリリース（12-08 まで v0.1.49 のまま）。push・PR・merge（研究者に確かめる）。

## 受け入れ条件

- [ ] 腕のくじが種と機会の時刻と層だけで決まり、1/3 ずつに近いことを単体テストで固定
- [ ] 腕を外した設定で、無作為の候補と発火の列が今と同じ（`arms_enabled = false` が v1 と同じ振る舞い）
- [ ] どの腕も空けと上限に数えることを単体テストで固定
- [ ] (b)・(c) ではカードを開かず、層化のカードを差し替えない
- [ ] `arbiter_input_has_no_estimator_fields` が通る（くじは `probe_arbiter.rs` の中）
- [ ] `probe_arm`・`probe_invite` の書き出しを byte-equal で固定・schema の drift が無い
- [ ] `gse-replay --probes` が腕を照合し、`s1-arbiter-1` の記録も読める
- [ ] `cargo test`・clippy・`emit_schema` の照合・`gse-replay` の golden が緑
- [ ] /cross-review（Codex を含む）

## 関連ドキュメント

- `/Users/johnd/GSE-prototype-adr060/docs/adr/ADR-060-stage1-redo-arms-tab-mirror.md` D2・D3
- `docs/adr/ADR-059-shiori-in-stage1-late-period.md`

## 運用メモ
- /reimagine 適用: No
- 理由: 案の比べは ADR-060（判断 26〜31・作り手 3 人と評価者の比べ）で済んでいる。残る実装の分かれ目（誘いの窓・区切りの記録）は研究者に AskUserQuestion で聞いた（decisions の判断 1・2）。
