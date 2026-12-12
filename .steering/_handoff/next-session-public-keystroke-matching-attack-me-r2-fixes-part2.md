# 次のセッション（Mac）: 照合の論文 —— attack-me round 2 の直し その 2（JEDM 版）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。前の引き継ぎ `next-session-public-keystroke-matching-attack-me-r2-fixes.md` の続き。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-attack-me-r2-fixes-part2.md を読んで、照合の論文の attack-me round 2 の直しの残り（直す順 5〜7）を進めて。
```

## 済んだこと（2026-12-12）
- 題を過去形に（eee5d7eb）。
- 分析 13（雑音の引き直し）: 手順 f31ba62d → 台本と自己検査 ad3b5936 → /cross-review（Claude と Codex・指摘 8 件を直した）053de0ec → Mac で実行 eefdd4cf。集計の JSON だけで計算できたので G-GEAR は使っていない（判断 23 の 1）。値: 全員・10 指標で全指標が 0.05 以内に入る公開は ε = 1 で 21%・ε = 2 で 92%、0.1 以内は ε = 1 で 93%。課題ごとの誤差 0.1 超が 0 件の公開は ε = 2 で 51%・ε = 4 で 99%（本文の「ε = 2 から 0 件」は 1 回の引きだった）。
- 直す順 2・3・4（23034155・b6941ffc）。中身は verdict.md の「6. 直しの記録」、私が決めたことは decisions.md 判断 23。
- 組版は誤り 0・未定義 0・overfull 12。抄録 300 語（texcount）。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 22・23、`tasklist.md`。
2. `attack-me/manuscript-jedm/round-2/verdict.md` の 4（直す順）と 6（直しの記録）。

## やること
1. 直す順 5（移す・まとめる）: §9 冒頭の段（discussion.tex 7〜12）を消すか 2 文に、§6.7 の 8 件の列挙と §6.8 の登録の段を付録・データの節へ、§8.2 の判定の規則の細部・§8.3 の回帰の条件・distance correlation を付録 G へ。C2 はまだ 14 行（目標 5〜7 行）。表 4 の行は減らさない。
2. 直す順 6（新しさ）: related.tex の "WHAT IS NEW." に §8 の新しさを 1 文（約 1,200 人で保てる・125 人で保てない・得点で 4.4 → 31.2 倍）。Codex の先行例（DP の順位相関・copula の公開、PMC4232968）は citation-ssot で一次を読んでから関連研究に 1 文。文献の番号は全枝の最大を登録の直前に見直す（前回の時点で V634・この枝）。
3. 直す順 7（小さな直し・verdict の 4 の 7 から、済んでいないもの）: 図 4 の題（ε = 0.5 から → ε = 1 の数に揃える・withhold.tex の fig:withhold-tau）、R-DP の値（48.8%）を §7.2 の探索の段に 1 文、§6 の状態の文（protocol.tex 20）に §8 の 4 分析＋分析 13、分析 12 の「コーパスの値を見る前」の言い直し、22 倍の下端（14 倍）と computable の定義、2/N は周辺区間と明記・§7.2 の 2/N の読みを「事前登録の攻撃者に対して」に、未定義の語（R-burst・δ・zCDP・distance correlation・quantile gradient boosting）に 1 句、表 6 の判定の記号 M と攻撃者 M1・M2・M4 の衝突、命題 1 を集計に当てる文、§8 冒頭の「計算の前」に課題ごとの数え方の時刻の但し書き（3-E）、付録の分析の順の段（appendix-withhold.tex の commits の列）に分析 13（f31ba62d・eefdd4cf）。済み: 出す前の検査の「判定できない」と課題 1 つの代わり、writers の students、harm (b)。
4. 組み（誤り 0・未定義 0）、texcount・readability の測り直し（否定や限定が 2 つ以上の文は前回 63・目標 40 以下）、図 4・表 7・付録の新しい表（tab:withhold-redraw）の頁を画像で見る。
5. verdict.md の 6 に 5〜7 の行を足す。判定の推移（major → major）を添えて round 3 を回すか研究者に AskUserQuestion（直しが見出しの数と保証の範囲に触れたので回すのが既定。費用は Opus 5 本と Codex 1 回）。判断 23 の報告も同じ問いで。
6. その後 /cross-review（範囲は 4ac2b9af..HEAD の原稿と steering・Codex を含む）、匿名の repo の更新（判断 97 の手順・分析 9〜13。Force update の前に研究者に確かめる）。

## 組み方・守ること
- 組み方: `cd papers/keystroke-log-release-matching/manuscript-jedm && bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`。preprint は `bash build-preprint.sh <out-dir> /Users/johnd/paper-authors/keystroke-log-release-matching-preprint.tex`。表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`（分析 13 の表 defense-redraw.tex も出る）。読みやすさは `python3 -I .steering/20261020-public-keystroke-matching-manuscript/paper-write/readability.py papers/keystroke-log-release-matching/manuscript-jedm`。main.txt は pdftotext -layout で取り直す。抄録は texcount で 300 語以下。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。round 2 の `tmp/` は round 3 でも使う。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
