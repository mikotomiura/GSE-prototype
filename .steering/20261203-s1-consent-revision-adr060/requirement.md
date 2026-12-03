# 段 1 の 3 名の同意文書の改訂案（ADR-060 の腕・タブ・しおり・鏡）

## 背景

- ADR-060（段 1 の作り直し・main・PR #450・Proposed）は、研究者が同意文書の改訂を承認し、事前登録を凍結したら Accepted になる（Migration 3・4）。
- 3 名の同意文書 `.steering/20261114-gse-stage1-n3-consent/consent-draft-s1.md`（main の版・承認の印あり・同意の版 `s1-n3-1`）には、腕のくじ・右の縁のタブ・しおり・鏡の課題がまだ入っていない。
- 実装は枝 `feature/s1-v050` にある（行種 `probe_arm`・`probe_invite`・`shiori`・`s1_tab`・`mirror_trial`、手跡の本番の描き方は鏡の b=2・窓 2 秒でポインタの経路なし）。
- 入口: `.steering/_handoff/next-session-gse-s1-main-window-and-consent.md` の B。

## ゴール

承認済みの文面（main の版）を元に、ADR-060 と枝の実装に一致する改訂案を、別のファイルとして書く。研究者が承認できる形にし、data-privacy の観点の確かめ（security-checker）を済ませる。

## スコープ

### 含むもの
- 今の同意文書と ADR-060・枝の実装を並べた、変える節の洗い出し
- 決めずに残すもの 4（メモの欄・書いたかの記録）など、同意の文に直接かかる判断を研究者に聞く
- 改訂案のファイル（承認の印なし）と、記録の項目の表を実装の行種に一致させること
- security-checker による確かめ

### 含まないもの
- コードの変更（メモの欄・戻る時の感じの項目の実装・同意の版の定数の変更）
- 承認済みの文書の書き換え・承認の印の入れ直し
- 正本のフォーム（`Form_O1/GSE_O1_Form_Builder.gs`）の作り直し
- 事前登録の凍結・本人の版（`s1-self-trial-1`）の同意

## 受け入れ条件

- [ ] 改訂案が ADR-060 の Consequences の「同意文書」の 5 項目をすべて扱う
- [ ] 記録の項目の表・注が、枝の `logger.rs` の行種と欄に一致する（実装に無いものは「配る前の条件」に置く）
- [ ] 研究者に聞いた判断を decisions.md に記録した
- [ ] security-checker の指摘を受けて直した
- [ ] 研究者の承認待ちで止める（印を入れない）

## 関連ドキュメント

- docs/adr/ADR-060-stage1-redo-arms-tab-mirror.md（main）・docs/adr/ADR-059-shiori-in-stage1-late-period.md
- .steering/20261202-stage1-mirror/design.md §7・.steering/20261201-stage1-arms-lottery/design.md

## 運用メモ
- /reimagine 適用: No
- 理由: 文書の改訂案で、設計の判断は ADR-060 で済んでいる。残る判断は研究者に AskUserQuestion で聞く
