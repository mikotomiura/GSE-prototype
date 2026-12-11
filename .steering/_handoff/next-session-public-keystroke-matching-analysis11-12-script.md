# 次のセッション（Mac）: 照合の論文 —— 分析 11・12 の台本と自己検査（その後 /cross-review → G-GEAR）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`。前の引き継ぎ（`next-session-public-keystroke-matching-jedm-rewrite-body.md`）のやること 0 のうち、設計と手順の固定が済んだ。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-analysis11-12-script.md を読んで、照合の論文の分析 11・12 の台本と自己検査を書いて。
```

## 済んだこと（2026-12-12）
- 設計の比較（v1・初案を見せない別のエージェントの v2・Codex の codex-consult）→ 判断 10（v2 を土台に混ぜる・D の相手は同じ量の雑音なし・回帰は副で zCDP・成員推定は監査だけ）。fa0ae8d1。
- 判断 11（ε の格子は分析 9 と同じ・条件つき順位・攻撃者 M1/M2/M4/M4+・有用性は指標どうしの構造で合否）。手順は notes.md「探索的な分析の手順 その 7」に計算の前にコミット（a2292510）。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 9〜11、`design-threat-matched-comparison.md`。
2. `experiments/20261012-public-keystroke-matching/notes.md`「探索的な分析の手順 その 7」（これが仕様）。
3. `scripts/defense.py`（データの読み込み・陽性対照・`fold_constants`・`text_features`・攻撃者 M1/M2・`aggregate.resamples`・種の式・判定の関数を再利用する）と `selftest_defense.py`（変異の書き方）。

## やること
1. `scripts/defense_v2.py`（`--analysis 11|12`・`--source synthetic` の空回し）と `scripts/selftest_defense_v2.py`（手順の自己検査と変異）。`defense.py` は変えない。依存は requirements.txt の範囲（scikit-learn 1.5.2 の HistGradientBoostingRegressor で足りる）。
2. 実装で手順に無い決めごとが出たら、値を見る前に notes.md の「実装で決めたこと（分析 11・12）」に書く。
3. /cross-review（Claude と Codex・範囲は台本と自己検査だけ）→ 直し → G-GEAR への引き継ぎ（分析 9 の引き継ぎ `next-session-ggear-matching-analysis9-defense.md` の形）。
4. 結果が来たら design.md に要約し、C1（序論・抄録・withhold.tex・図）を書き直す。(c) の命題 1〜3 は計算なしで原稿へ（命題 2 は「点数は本文を持つ人が推定できる量」に弱め、合成の曲線を例に: N = 1,000 で ρ = 0.3・0.5・0.7 → 偶然の 1.80・2.61・3.47 倍・数値積分は `design-threat-matched-v1.md`）。今の withhold.tex は分析 9・10 を「標準的な仕組みの評価」として残す形に直す。
5. その後は前の引き継ぎのやること 1〜5（脅威の節を短く・記号を言葉に・手引き・preprint.tex・readability・一言・attack-me）。

## 守ること
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない（台本と原稿の diff は Codex に送ってよい）。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める（PR は研究者に確かめる）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
