# 段 1: 合成の個人差で、見分けと予測の 2 つの物差しの検出力を測る

## 背景

- 論文 3（`papers/per-person-learning/`）は、他の人で選んだ強い共有モデルに対する人ごとの得が CoAuthor で約 5×10⁻⁴ nats/記号と小さく、合成の書き手に仕込んだ 3×10⁻² までの差を確実には検出できなかった。
- 重みを見る目 v2（`experiments/20261126-per-person-weight-eye-v2/`）は、同じ CoAuthor で書き手を強く見分ける（k = 5 で p = 0.0005・AUC_v の中央値 1.0）。
- 2 つの物差しが同じ仕込んだ差に対してどこで分かれるかは、まだ測っていない。GSE にとっては、どれだけ記録を集めれば人ごとのモデルに上げる価値が出るかの設計値になる。ADR-008 の「ラベル 20〜100 件」の見込みを、記録の長さの曲線で置き換えられる。
- 研究者の決定（2026-11-30）: GSE の補足の研究の 1 つとして始める。論文 3 の改訂には入れない。論文にするかは結果を見てから決める。
- 引き継ぎ: `.steering/_handoff/next-session-per-person-power-stage1.md`。

## ゴール

1 人あたりの記録の長さ × 仕込んだ差の大きさ × 差の種類ごとに、見分けの物差し（重みを見る目 v2 の E1）と予測の物差し（論文 3 の、他の人で選んだ強い共有モデルに対する人ごとの得）の検出力と偽陽性率を出す。そのうえで、2 つの物差しが分かれる領域を地図にする。

## スコープ

### 含むもの
- de-risk: Q1 の残りの分野（打鍵の個人化・推薦・歩容）の記録した検索（`/literature-review` 1 ラウンド）
- キー押下のレベルの生成器（少なくとも 2 種類）。論文 3 の記号化キットにそのまま通す
- 2 つの物差しを読み込んで呼ぶ。どちらも変えない
- 事前登録（`conditions.md`）・attack-me・凍結・selftest と変異の門・本計算
- 取り置き（論文 3 の 3 割）の人数の数え方を先にコミットする（数えるのは Mac か HP Z2）

### 含まないもの
- O1 のデータ（ADR-039 D1〜D3。研究者の決定 2026-11-30・decisions.md 判断 1）
- 段 2（昇格と停止の方策を研究として作ること。gate 判定で no-go）
- 論文 3 と重みを見る目 v1・v2 の書き換え
- GSE の SSOT（`research-positioning.md`・ADR）への主張の反映

## 受け入れ条件

- [ ] 記録した検索の表（検索式・日付・件数・題を読んだ数・抄録を読んだ数）が literature カードにあり、止める条件（同じ記録で両方を測り、ずれを主題にした先行）の判定が書かれている
- [ ] design.md と `/reimagine` の比較があり、採った案の理由が decisions.md にある
- [ ] `conditions.md` が attack-me で minor 以下になってから凍結され、凍結の前に計算した値が全部開示されている
- [ ] selftest と変異の門が緑（陰性対照を含む）
- [ ] 本計算の結果（長さ × 差 × 種類ごとの 2 つの物差しの検出力と偽陽性率）が `experiments/` の notes にある
- [ ] 書き手の ID・打鍵の中身が notes・コミット・外部の LLM に出ていない

## 関連ドキュメント

- `docs/literature/20261130-per-person-power-and-promotion-policy.md`（gate 判定）
- `docs/literature/20261123-weight-eye-positioning.md`
- `experiments/20261126-per-person-weight-eye-v2/notes.md`
- `papers/per-person-learning/`（論文 3・Limitations の「Synthetic check」）
- `experiments/20261110-per-person-sensitivity/`（selftest と変異の門の先例）
- `docs/adr/ADR-039-research-use-and-release.md` D1〜D3

## 運用メモ
- /reimagine 適用: Yes
- 理由: 生成器の作りが結論を左右する（引き継ぎ 手順 2）
