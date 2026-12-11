# 次のセッション（Mac）: 照合の論文 —— 分析 10 の結果を読み、JEDM 向けに書き直す

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`。前の引き継ぎ（`next-session-public-keystroke-matching-jedm-rewrite.md`）の 0'（分析 10）が済んだので、その続き。やること 2〜6 は前の引き継ぎと同じなので、そちらも読む。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-analysis10-read-and-jedm.md を読んで、分析 10 の結果を読んでから照合の論文を JEDM 向けに書き直して。
```

## 前提（済んだこと・2026-12-12）

- 分析 10 の決める値（判断 6・4 問とも推奨）: 10 指標それぞれを別の形で評価・ε = 0.5〜16 の 8 点・同時区間は 10 指標で 1 つの族（照合 240・有用性 80 セル・2,000 回・保守的）・M3 と陰性対照だけ。
- 手順のコミット 12b62a8e（notes.md「探索的な分析の手順 その 6」）、台本 b2c5fd01（`defense.py --single`）、/cross-review の直し 461d5aed（変異 7 つ killed・分析 9 の合成の出力は前後で同一）。
- G-GEAR で回した: eb47578a（2026-12-11 17:20〜17:24 UTC・終了コード 0・陽性対照すべて ok）。出力 `experiments/20261012-public-keystroke-matching/results/exploratory_defense_single.json`。値はまだ誰も読んでいない。
- 合成の値（実データでない）の目安: 補正の相関が定まるのは ε ≥ 4、M3 は ε = 2 でも N = 1,000 で偶然の約 3 倍。両立は厳しい見込み（判断 6 に記録）。

## 先に読むもの

1. `.steering/20261211-public-keystroke-matching-strengthen/` の decisions.md（判断 1〜6）・tasklist.md・design.md（分析 9 の要約）・outline-jedm.md。
2. notes.md の「探索的な分析の手順 その 6」と、G-GEAR が足した「実行の記録（分析 10）」（eb47578a）。
3. 前の引き継ぎ `.steering/_handoff/next-session-public-keystroke-matching-jedm-rewrite.md` の「やること」2〜6 と「守ること」。

## やること

1. 分析 10 の結果を読む（集計の JSON だけ）: `samples.all`（主）と `main500` の `conclusion`・`compatible`、指標 × ε ごとの `matching_verdict`・`utility_verdict`・`both`、M3 の偶然に対する倍率、陰性対照、`d` と同時区間、`corrected_clipped_to_pm1`。design.md に「分析 10 の結果」として分析 9 の要約と同じ形で書き、研究者に結論の向きを報告する（両立する指標が有る・無いのどちらでも結果）。tasklist の 1f を閉じる。
2. 構成（outline-jedm.md の C1 防御）を分析 9・10 の結果に合わせて直す。結果の図は「有用性 × 偶然に対する倍率」に、記録を出す形・指標の組（分析 9）・指標 1 つ（分析 10）を並べる形を検討する。
3. 以下は前の引き継ぎの 2〜6 のとおり: JEDM の雛形に原稿を移す（PoPETs の版は残す・置き方は書く前に決める）→ 引用（Stinar 2024・Yacobson 2020/2021・採番は全枝の最大を確かめてから）→ 書き直し（足すより移す・脅威の模式図 1 枚・readability.py の前後の数）→ 一言の作り直し → attack-me（Codex を含む）と /cross-review。

## 守ること

- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。原稿の diff は Codex に送ってよい（判断 83）。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める（PR は研究者に確かめる）。
- 匿名の複製（期限 2027-04-17）は投稿の版で作り直す。`results/main_a4_without_cpu_writer.json` を公開物に入れない（判断 96）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion で聞く。文脈が 50% に近づいたら区切りで引き継ぎを書く。
