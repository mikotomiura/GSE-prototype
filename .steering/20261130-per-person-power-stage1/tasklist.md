# タスクリスト: 段 1（per-person-power-stage1）

## 0. 始める
- [x] fetch・枝の先端の確認（2026-11-30: 本枝 ccb04173・weight-eye f11d86c3・window-overlap f2c57cf2・論文 3 は b1fa91de まで進んでいた）
- [x] `.steering/20261130-per-person-power-stage1/` を作る
- [x] 研究者に確かめる 3 点 → decisions.md 判断 1〜3

## 1. de-risk: Q1 の記録した検索
- [x] `/literature-review` 1 ラウンド（打鍵の個人化・推薦・歩容・心理測定）→ `docs/literature/20261130-identifiability-vs-personalization-recorded-search.md`
- [x] 記録した検索の表（OpenAlex・arXiv・メインが API を直接叩いた 14 本）
- [x] references.md に [V582]〜[V584] を append（メインが直列）。check_citations は今回の追加で新しい違反なし。枝に元からある V の欠番（main の 388〜495・539〜553）の 1 件は残る
- [x] 止める条件の判定 → **当たった**（判断 4）。研究者の判断待ち

## 2. 設計
- [ ] design.md（生成器 2 種・差の種類・2 つの物差し・長さの格子 1〜20 時間・出力・計算の置き場と時間）
- [ ] `/reimagine` で比べる

## 3. 取り置き
- [ ] 数え方を conditions.md に書いてコミット
- [ ] Mac か HP Z2 で人数だけ数える

## 4. 事前登録と凍結
- [ ] conditions.md
- [ ] attack-me（minor まで）
- [ ] selftest と変異の門
- [ ] 凍結（凍結の前の値を全部開示）

## 5. 本計算と終わり方
- [ ] 本計算・notes
- [ ] `/finish-task`（code-reviewer・security-checker・/cross-review はコードの差分だけ）
- [ ] PR は `exp/gse-per-person-weight-eye` へ
