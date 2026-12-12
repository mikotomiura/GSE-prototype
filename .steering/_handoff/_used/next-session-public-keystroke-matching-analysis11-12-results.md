# 次のセッション（Mac）: 照合の論文 —— 分析 11・12 の結果を読んで C1 を書き直す

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`。G-GEAR が分析 11・12 を回して push した後に始める（`.steering/_handoff/next-session-ggear-matching-analysis11-12.md`）。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-analysis11-12-results.md を読んで、分析 11・12 の結果を読んで design.md に要約し、C1 を書き直して。
```

## 済んだこと（2026-12-12）
- 分析 11・12 の台本の /cross-review（Claude と Codex）。直したものと却下は notes.md「実装で決めたこと（分析 11・12）」の /cross-review の記録。自己検査 PASS（37 項目）・変異 6 つ killed。
- 判断 13（研究者）: 合成 1 で M4+ は偶然の 1.33 倍になる（公開する側の F̂ の推定の誤差が、分位点を知る攻撃者に漏れる）。自己検査の区間の検査は M1・M2・M4 だけにし、論文では形 P の限界として書く。

## 先に読むもの
1. まず `git pull` し、G-GEAR の「実行の記録（分析 11・12）」（notes.md）があるか確かめる。無ければ G-GEAR の引き継ぎの末尾（止まったときの記録）を見る。
2. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 9〜13 と tasklist.md。
3. `_used/next-session-public-keystroke-matching-analysis11-12-script.md` のやること 4・5。

## やること
1. `results/exploratory_defense_tau.json` と `results/exploratory_defense_pit.json` の集計を読む（事前の仮説: A_10 は ε ≥ 1 で合格、A_1 は ε ≥ 0.25 で合格、P は M1・M2 には防げ、M4・M4+ を含めると N = 1,000 は判定不能）。合成 1 の M4+ の漏れが実データでどれだけ出るか（P の M4+ の当たり・`u_decile_shares`・距離相関）も見る。design.md に要約する。
2. 前の引き継ぎのやること 4・5: C1（序論・抄録・withhold.tex・図）を書き直す。(c) の命題 1〜3 を原稿へ。分析 9・10 は「標準的な仕組みの評価」として残す。その後は脅威の節・記号・手引き・preprint.tex・readability・一言・attack-me。

## 守ること
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める（PR は研究者に確かめる）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
