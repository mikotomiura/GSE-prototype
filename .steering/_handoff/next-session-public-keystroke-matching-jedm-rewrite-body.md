# 次のセッション（Mac）: 照合の論文 —— JEDM 版の本文の書き直しの続き

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`。前の引き継ぎ（`next-session-public-keystroke-matching-analysis10-read-and-jedm.md`）のやること 1・2 と 3 の前半が済んだので、その続き。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-jedm-rewrite-body.md を読んで、照合の論文の JEDM 版の本文の書き直しを続けて。
```

## 前提（済んだこと・2026-12-12）

- 分析 10 の結果を読んだ（design.md「分析 10 の結果」・17b9b13a）。両立する (指標, ε) は 0、台本の結論は「示せない」。防げる ε（≤ 2）と有用性が合格する ε（≥ 12）は重ならない。
- 判断 7（研究者）: C1 を先頭のまま・JEDM 版は `papers/keystroke-log-release-matching/manuscript-jedm/` に複製（PoPETs の版 `manuscript/` は変えない）。
- 判断 8（私が決めた・研究者に報告済みか確かめる）: 記録を出さない出し方は独立の節 `sections/withhold.tex`、図は出さない形だけ、題は判断 4 の例のまま、Yacobson 2020 は引かない。
- JEDM の雛形: `~/.cache/jedm-template/2024_08_02_jedm-latex`（SHA-256 は BUILD.md）。ビルドは `bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`（誤り 0・はみ出し 12・約 56 頁）。抄録は 100〜300 語、匿名の版は任意（二重盲検）、生成 AI の申告は参考文献の前（雛形の文で始めた）。
- 引用: Stinar 2024（V630）・Yacobson 2021（V631）を登録（c8ad3bff）。V331〜V629 は他の枝が使用中の欠番。
- 表と図の座標は `make_tables.py` が JSON から作る（`defense-*.tex`）。値を手で打たない。
- 書き直した: 題・抄録（295 語）・序論（寄与 C1〜C3 の箇条）・関連研究に教育データの段・生成 AI の申告・新しい節と付録（`appendix-withhold.tex`）。

## 先に読むもの

1. `.steering/20261211-public-keystroke-matching-strengthen/` の decisions.md（判断 1〜8）・tasklist.md・design.md・outline-jedm.md（§3 節の骨組み・§4 記号の言い換え・目標の数）。
2. `manuscript-jedm/sections/introduction.tex` と `withhold.tex`（今の寄与の書き方）。

## やること

1. 残りの本文: 脅威の節（threat-model.tex・2,533 語）を短くして模式図 1 枚（公開物 ← 照合 → 手元の本文の候補 N 本）、記号を言葉の名前に（outline-jedm.md §4・本文は言葉、記号は表と付録だけ）、考察を公開する側への手引き（C3・判断の表 1 枚と出す前の検査）に、結論。`results.tex` の冒頭の答えの段と考察の冒頭は C1 に触れていないので足す。足すより移す（方法の細部・逸脱・探索 1〜8 は付録へ）。
2. `preprint.tex` に `withhold` と `appendix-withhold` を足し、題を合わせる。`\citeN` が natbib の版でも通るか確かめる。
3. readability.py の後の数を design.md に（9 節に加え withhold.tex を別に測る。目標は outline-jedm.md §4: 記号 15 種以下・40 語超 30 以下・否定や限定 40 以下）。
4. 一言の作り直し（memory「尖りは客観的な棚卸しから組む」）。
5. attack-me（Codex を含む・JEDM の範囲で E を回す）と /cross-review。

## 守ること

- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。原稿の diff は Codex に送ってよい（判断 83）。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める（PR は研究者に確かめる）。
- 匿名の複製（期限 2027-04-17）は投稿の版で作り直す。`results/main_a4_without_cpu_writer.json` を公開物に入れない（判断 96）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion で聞く。文脈が 50% に近づいたら区切りで引き継ぎを書く。
