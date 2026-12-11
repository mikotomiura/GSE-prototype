# 次のセッション（Mac）: 照合の論文 —— JEDM 向けに書き直す（分析 9 の結果の後）

作成 2026-12-11。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`。前の引き継ぎ（`next-session-public-keystroke-matching-strengthen.md`）の続き。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-jedm-rewrite.md を読んで、照合の論文を JEDM 向けに書き直して。
```

## 前提（済んだこと）

- 投稿先は JEDM（判断 2）。表は `.steering/20261211-public-keystroke-matching-strengthen/venue-survey.md`。
- 防御の判定の基準と決める値（判断 3）。分析 9 の手順 2c2a12eb・台本 ec380235・/cross-review の直し 21f5f8b2（変異 5 つ killed）。
- JEDM 向けの構成（判断 4）: 寄与は C1 防御 → C2 事前登録の測定 → C3 手引き、題は公開の仕方を前に、匿名の版。構成案は `outline-jedm.md`。

## 先に読むもの

1. `.steering/20261211-public-keystroke-matching-strengthen/` の decisions.md（判断 1〜4）・tasklist.md・design.md・outline-jedm.md。
2. `experiments/20261012-public-keystroke-matching/notes.md` の「探索的な分析の手順 その 5」と「実行の記録（分析 9）」。
3. 分析 9 の結果 `experiments/20261012-public-keystroke-matching/results/exploratory_defense.json`（集計だけ）。

## やること

0'. **先に分析 10（判断 5）**: 分析 9 は済み（78faf510・要約は design.md・2026-12-12）。指標 1 つと点数だけを書き手単位の DP で出す形を足す。(a) 決める値を推奨つきで AskUserQuestion（10 指標それぞれか・ε の格子・同時区間のセルの数・判定の基準は分析 9 と同じ）、(b) notes.md に「探索的な分析の手順 その 6」を計算の前にコミット、(c) `defense.py` に足す（既存の出力が変わらないことを自己検査で確かめる・変異を足す）、(d) /cross-review、(e) G-GEAR への引き継ぎ（分析 9 は約 5.3 分）。結果が来たら design.md に要約し、構成（outline-jedm.md の C1）を結果に合わせて直す。
0. （済み）分析 9 の結果が push されているかを確かめる（`git fetch` してから `git log origin/docs/public-keystroke-matching-manuscript -- experiments/20261012-public-keystroke-matching/results/exploratory_defense.json`）。無ければ、研究者に G-GEAR で `.steering/_handoff/next-session-ggear-matching-analysis9-defense.md` を回すよう頼み、結果に依らない作業（2・3・4）から始める。G-GEAR で止まっていたら、引き継ぎに書かれた止まり方を Mac で直す。
1. 結果を読む: 照合の判定（ε × N）・全体の結論・有用性の D と判定・本文だけの攻撃者・陰性対照。値は design.md に要約し、研究者に結論の向きを報告する（有る・無いのどちらでも結果）。
2. JEDM の雛形（`2024_08_02_jedm-latex.zip`・submissions のページの Google Drive のリンク）を取り、原稿を移す。PoPETs の版は残す（新しい main を作るか、フォルダを分けるかは書く前に決める）。生成 AI の申告の節（雛形の文）を参考文献の前に置く。
3. 引用（citation-ssot・採番は全枝の最大を確かめてから。memory「枝をまたぐ文献の採番」）: Stinar et al. 2024（JEDM・10.5281/zenodo.11056083）、Yacobson et al.（2020・2021「De-identification is insufficient to protect student privacy」・未読）、必要なら Khalil & Ebner 2016。本文を読んで（有料なら無料の版を探す）から引く。
4. 書き直し: outline-jedm.md の節の骨組みと記号の言い換えに沿って。足すより移す。脅威の模式図 1 枚。結果の図は「有用性 × 偶然に対する倍率」に記録を出す形と出さない形を並べる。readability.py の前後の数を design.md に（目標は outline-jedm.md §4）。
5. 一言を作り直す（memory「尖りは客観的な棚卸しから組む」）。分析 9 の結果の後。
6. attack-me（Codex を含む・JEDM の範囲で E を回す）と /cross-review。

## 守ること

- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。原稿の diff は Codex に送ってよい（判断 83）。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める（PR は研究者に確かめる）。
- 匿名の複製（期限 2027-04-17）は投稿の版で作り直す。`results/main_a4_without_cpu_writer.json` を公開物に入れない（判断 96）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion で聞く。
