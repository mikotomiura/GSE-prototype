# 次のセッション（Mac）: 照合の論文 —— attack-me round 2 の直し（JEDM 版）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-attack-me-r2-fixes.md を読んで、照合の論文の attack-me round 2 の直しを進めて。
```

## 済んだこと（2026-12-12）
- round 1 の直し 1〜9: 1e37be29・d1acfa98・62db7add・dd636a87（直し 8）。記録は 872530b0・0bb4e7c3（判断 20・21）。
- round 2 の準備 87f8676e、round 2 の査読と verdict 199d8b75。判定 major（R1 major 軽い・R2 major・R3 major・E「直してから回す（直しは軽い）」・Codex major）。範囲の門 a〜c は E がすべて「通る」とした。
- 研究者の答え（判断 22・decisions.md に記録済み・未コミットなら最初にコミットする）: 見出しの数は「書き換え＋引き直しの計算」、題は過去形に、直す順 2〜7 は全部承認（表 4 の行を減らす案は見送り）。
- 本文 12,922 語（dd636a87）。組版は誤り 0・未定義 0・overfull 12。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 20〜22、`tasklist.md`。
2. `attack-me/manuscript-jedm/round-2/verdict.md`（一致の表 A〜H・1 人だけの指摘・直す順 1〜7）。細部は同じ dir の review-R1〜R3・review-E・audit・review-codex。

## やること
1. 題を過去形に（main.tex と preprint.tex の題・\title・PDF の情報）: "Linking Released Keystroke Logs to Texts Held by Others: Processing Did Not Prevent It, and What Can Be Released Instead"。
2. 分析 13（探索・引き直しの計算）:
   - 量: 分析 11 の公開（課題ごとの Kendall の τ・10 指標と 1 指標・ε の格子・全書き手と 500 人）で、雑音を多数回（例 1,000 回・本文の値は固定）引き直し、全 10 指標（と 1 指標の各公開）の 4 課題の平均の誤差がすべて 0.05・0.1 以内に入る割合と、最大誤差の分位（中央値・95%）。課題ごとの誤差（40 中いくつが 0.1 超）の分布も。
   - 順: 手順と期待（近似では ε = 1 で全 10 指標が 0.05 以内は約 2 割、ε = 2 で約 95%）を notes.md に書いてコミット → 台本（defense_v2.py の分析 11 の部分を再利用）と自己検査 → /cross-review → G-GEAR で回す（G-GEAR への引き継ぎを `_handoff/next-session-ggear-matching-analysis13-redraw.md` に書く）→ Mac で集計の JSON だけを読む。
   - 分析 13 の値を待たずに、見出しは中央値 D（ε = 1 で 0.020 [0.006, 0.050]）と課題ごとの但し書きに書き換えてよい。値が来たら「1 回の公開で全指標が 0.05 以内に入る割合」を §8.3 と表 7 に 1 句。
3. 直す順 2〜7（verdict.md の 4）。主な位置: 抄録 abstract.tex 8・12・16、introduction.tex 42・44・50、withhold.tex 39–46・142・147・212・265・273、discussion.tex 8・63・69・85、protocol.tex 20、conclusion.tex 14、appendix-withhold.tex 17・22・36・120。直した後に組み（誤り 0・未定義 0）、texcount・readability を測り直し（否定や限定が 2 つ以上の文は今 63・目標 40 以下）、図 4 と表 7 の頁を画像で見る。
   - Codex の先行例（DP の順位相関・copula の公開、PMC4232968）は citation-ssot で一次を読んでから関連研究に 1 文。文献の番号: 全枝の最大は V634（この枝）。登録の直前に全枝を見直す。
4. 直しを verdict.md の末尾に 1 行ずつ（コミットの ID つき）。判定の推移（major → major）を添えて round 3 を回すか研究者に問う（直しが見出しの数と保証の範囲に触れるので回すのが既定。費用は Opus 5 本と Codex 1 回）。
5. その後 /cross-review（範囲は 4ac2b9af..HEAD の原稿と steering。Codex を含む）、匿名の repo の更新（判断 97 の手順・分析 9〜13。Force update の前に研究者に確かめる）。

## 組み方・守ること
- 組み方: `cd papers/keystroke-log-release-matching/manuscript-jedm && bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`。preprint は `bash build-preprint.sh <out-dir> /Users/johnd/paper-authors/keystroke-log-release-matching-preprint.tex`。表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`。読みやすさは `python3 -I .steering/20261020-public-keystroke-matching-manuscript/paper-write/readability.py papers/keystroke-log-release-matching/manuscript-jedm`。main.txt は build.sh では書き直されないので pdftotext -layout で取り直す。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。
- round 2 の `tmp/`（接地の本文）は round 3 でも使う。attack-me を閉じたら消す。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
