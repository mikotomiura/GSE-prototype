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
- [x] design.md（案 1 → `design-v1.md`）
- [x] `/reimagine` で比べる → ハイブリッドを採用（判断 6・`design-comparison.md`）
- [x] conditions.md の値（Σ・門の閾値・種の番号・SEED）を書く（2026-11-30・G-GEAR・判断 7。書く前の試作の値は conditions.md の末尾に開示）

## 3. 取り置き
- [x] 数え方を conditions.md に書いてコミット（D9）
- [x] Mac か HP Z2 で人数だけ数える（ea2f3856・18 人・20 セッション以上 4 人）→ 段 1 では開けない（判断 8）
- [x] 土台 R の袋と P-RBAG（ea2f3856・875 件・真）
- [x] λ の目安（`run.sh anchor`・Mac・判断 21）

## 4. 事前登録と凍結
- [x] conditions.md（9a26604d・細部は「条件の後の変更」）
- [x] コード（d35d0a36）
- [x] attack-me（minor まで・round 3 は回さない・判断 10）→ 引き継ぎ `next-session-per-person-power-stage1-freeze.md`
  - [x] round 1（major・A1〜A20 を直した・判断 9）
  - [x] round 2（Codex を加えた・査読者 3 人 minor・Codex major・B1〜B15 を直した・判断 10）→ round 3 は回さない
- [x] selftest と変異の門（2026-11-30 G-GEAR・凍結するコード d3163812: 全部の selftest 緑 1,201 秒・変異 x1〜x12 ok）
- [x] 凍結（凍結の前の値を全部開示）: 凍結のコミット 0ed30750eb27e056c94d47d4731754687ec036b5・origin に push（2026-11-30T04:41:29Z・ls-remote で一致を確かめた）

## 5. 本計算と終わり方
- [x] 本計算・notes → 引き継ぎ `next-session-per-person-power-stage1-main-run.md`（G-GEAR は判断 11〜20・Mac は 21〜30）
  - [x] P の較正（4 水準とも ±10% 内）と P-PNULL（通った）・判断 11
  - [x] plan-p（判断 12・13: 147 本・167.8 時間・削り 0 段・欠け 0・2026-12-07 16:09 に終わった）: 2026-11-30T16:19+09:00 に Windows のタスク `GSE-stage1-plan-p`（包みは repo の外の `C:\wt\run-plan-p.sh`・ログは `results/p/run.log`）で起動した。再開は `schtasks /run /tn GSE-stage1-plan-p`。止めるのは `schtasks /end /tn GSE-stage1-plan-p`
  - [x] R: anchor（Mac）・calibrate-r・rnull・plan-r（HP Z2・版 2・判断 21〜25）
  - [x] report → notes（D8 の形）（判断 14・2026-12-15 G-GEAR）
- [x] `/finish-task`（code-reviewer・security-checker・/cross-review はコードの差分だけ）
- [x] PR は `exp/gse-per-person-weight-eye` へ（#452・2026-12-15 merge・b3b94ea8）

## 6. 行き先
- [x] 判断の材料 `next-step-options.md`（2026-12-15・G-GEAR）
- [x] 研究者が (a) 論文にするを選んだ（判断 15）
- [x] 次の引き継ぎ `.steering/_handoff/next-session-per-person-power-paper.md`（paper-write の Step 0〜1）
- [ ] HP Z2 の後ろからの回し手の環境の確かめ（判断 26〜30・`next-session-per-person-power-stage1-after-report.md` の HP Z2 節）
