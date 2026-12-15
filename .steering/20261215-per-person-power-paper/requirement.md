# 段 1 の地図を論文にする（paper-write の Step 0〜1）

## 背景

- 段 1（`experiments/20261130-per-person-power-stage1/`・凍結 0ed30750・条件の追記 1）は、合成の個人差で、見分けの物差し（重みを見る目 v2 の E1）と予測の物差し（論文 3 の人ごとの得）の検出力と偽陽性率を、記録の長さ × 差の大きさ × 種類ごとに測った。結果は `notes.md`・`results/summary.json`。
- 研究者の決定（2026-12-15・判断 15）: 段 1 は (a) 論文にする。材料は `.steering/20261130-per-person-power-stage1/next-step-options.md`。
- 引き継ぎ: `.steering/_handoff/next-session-per-person-power-paper.md`。

## ゴール

1. Step 0: 投稿先を広く調べてから厳密に判定し（母集団 20 誌以上 → 1 次の篩い → 2 次の判定）、推奨の 1 誌と次点を理由つきで出し、研究者に確かめる。置き場は `paper-write/venue-fit.md`。
2. Step 1: 原稿の外枠 `papers/<slug>/manuscript/outline.md` の先頭に、持ち帰り 1 文・貢献 2〜4 個（種類・何に比べて新しいか・根拠の位置・強さ）・主張しないことを書く。
3. 論文 3 と重みを見る目との関係（重複に見えないか・引き方）を一次で確かめて判断に書く。

## スコープ

### 含むもの
- 投稿先の規程の一次の取得（Aims & Scope・記事種別・分量・補足資料・事前登録や再現の扱い・費用・登壇）と最近の論文の確認
- 外枠の先頭（主張と新規性）
- 記録した検索のやり残しのうち、新しさの主張に効くものを片付けるかの判断

### 含まないもの
- 本文と補足資料の執筆・公開の再現の写し・attack-me（次の引き継ぎ）
- 論文 3 の改訂（研究者の決定 2026-11-30）
- 凍結した条件・CORE・論文 3・重みを見る目の書き換え
- GSE の SSOT への主張の反映
- 実データ・取り置き・O1 に触れること

## 受け入れ条件

- [ ] venue-fit.md に母集団（20 誌以上・列挙の出どころつき）・1 次の篩い（外した理由を 1 誌ずつ・原文の逐語）・2 次の判定（基準を先に書く・Aims & Scope の全文と最近の論文 5〜10 本）・表・推奨と次点がある
- [ ] 推奨の 1 誌を研究者に AskUserQuestion で確かめ、答えを判断に書いた
- [ ] outline.md の先頭に持ち帰り 1 文・貢献 2〜4 個・主張しないことがある（学術的な英語・GSE に触れない）
- [ ] 論文 3 との関係の判断が decisions.md にある
- [ ] 投稿先の検索語に原稿の文・数値・未公開の結果を入れていない。summary・notes を外部の LLM に送っていない

## 関連ドキュメント

- `.claude/skills/paper-write/SKILL.md`・`citation-ssot`・`attack-me`
- `experiments/20261130-per-person-power-stage1/conditions.md`（問い・読まないこと・D8）・`notes.md`
- `docs/literature/20261130-identifiability-vs-personalization-recorded-search.md`
- 論文 3: 枝 `docs/gse-paper3-per-person-learning` の `.steering/20261125-paper3-next-venue/`（判断 3〜12・`paper-write/venue-fit.md`）

## 運用メモ
- /reimagine 適用: No
- 理由: 実装の設計ではなく、投稿先の調べと主張の確定。設計の分岐（投稿先の推奨）は研究として強い方を選んで理由を書き、研究者に確かめる。
