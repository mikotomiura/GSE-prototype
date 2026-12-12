# 次のセッション（Mac）: 照合の論文 —— 分析 11・12 の台本の /cross-review と G-GEAR への引き継ぎ

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`。前の引き継ぎ（`_used/next-session-public-keystroke-matching-analysis11-12-script.md`）のやること 1・2 が済んだ。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-analysis11-12-cross-review.md を読んで、照合の論文の分析 11・12 の台本を /cross-review して、G-GEAR への引き継ぎを書いて。
```

## 済んだこと（2026-12-12）
- `experiments/20261012-public-keystroke-matching/scripts/defense_v2.py`（`--analysis 11|12`・`--source synthetic` で空回し）と `scripts/selftest_defense_v2.py`（PASS・変異 6 つ: half_sens・no_split・fill_missing・in_sample・train_on_eval・no_hetero）。`defense.py` は変えていない。
- 判断 12（研究者）: 分析 12 の出版する側の分位点の勾配ブースティングは `learning_rate=0.05`・`min_samples_leaf=100`（既定では x が本文と独立でも u の端の十分位が 0.16）。
- 手順に無かった細部は notes.md「実装で決めたこと（分析 11・12）」（値を見る前）。

## 先に読むもの
1. notes.md「探索的な分析の手順 その 7」と「実装で決めたこと（分析 11・12）」。
2. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 10〜12。
3. 分析 10 の /cross-review の記録（notes.md の分析 10 の「実装で決めたこと」）と G-GEAR の引き継ぎの形 `.steering/_handoff/next-session-ggear-matching-analysis10-single.md`。

## やること
1. /cross-review（Claude と Codex・範囲は `defense_v2.py` と `selftest_defense_v2.py` と notes.md の差分だけ・Codex は本線のチェックアウトの wrapper から回す）。見てほしい点: 分析 11 の数え上げの行列の S と雑音の `draw`、感度 2(n − 1) の監査、分析 12 の交差の当てはめの漏れ（u・u*・M4+ の特徴・攻撃者の学習の対）、M4 の外れ値の残差と分散の頭、判定の規則とセルの数、出力に書き手ごとの値が無いこと。
2. 直したら自己検査と変異を回し直し、notes.md に /cross-review の記録（直したもの・却下と理由）を足す。
3. G-GEAR への引き継ぎ（分析 10 と同じ形）: 自己検査 → `--analysis 11` → `--analysis 12`（コマンドは `defense_v2.py` の docstring の形・出力は `results/exploratory_defense_tau.json` と `results/exploratory_defense_pit.json`）。止まる条件: 陽性対照の FAILED・`a resample crosses prompts`・`non-finite`。所要の見込み: 合成の 160 人で分析 11 は約 40 秒、分析 12 は約 2 分（6 並列）。実データ（約 5,000 人）では分析 12 の勾配ブースティングの当てはめが約 2,900 回。
4. 結果が来たら前の引き継ぎのやること 4・5（design.md に要約・C1 の書き直し・(c) の命題・withhold.tex の直し・その後の構成）。

## 守ること
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない（台本と原稿の diff は Codex に送ってよい）。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める（PR は研究者に確かめる）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
