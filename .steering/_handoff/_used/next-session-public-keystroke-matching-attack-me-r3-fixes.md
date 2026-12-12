# 次のセッション（Mac）: 照合の論文 —— attack-me round 3 の直し（JEDM 版）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。前の引き継ぎ `next-session-public-keystroke-matching-attack-me-r3.md` の続き。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-attack-me-r3-fixes.md を読んで、照合の論文（JEDM 版）の round 3 の直しを進めて。
```

## 済んだこと（2026-12-12）
- round 3 を回した（資料 36e2cbef・査読と verdict 397538b8）。判定は major（R1〜R3 はそろって minor・E「直してから回す」・Codex major。major は E の規則による）。推移は major → major → major（R1〜R3 は major → major → minor）。
- 研究者の判断は decisions.md 判断 26（5 問すべて推奨を選んだ）。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 22〜26、`tasklist.md`。
2. `attack-me/manuscript-jedm/round-3/verdict.md` 全体（とくに 2 の表 A〜J と 1 人だけの指摘、4 の直す順、6 の研究者の判断）。各指摘の逐語は同じ dir の `review-*.md`・`audit.md`・`review-codex.md`。
3. 分析 14 の前に: `experiments/20261012-public-keystroke-matching/notes.md` の分析 13 の手順の節（型）、`scripts/defense_v2.py` 235–250 行（回帰の zCDP・betas・tau_matrix）、`results/exploratory_defense_tau.json` の `regression_zcdp`。

## やること（順に）
1. 分析 14（判断 26 の 1）: 回帰係数の引き直し。数えるもの = (i) 雑音なしで射影だけを通した係数と雑音なしの係数の差（射影の影響）、(ii) ρ の格子（例 0.05〜2）ごとに雑音を多数回引き直したときの、係数の差の中央値の分布、(iii) ρ に対する単調性。判定の基準（例: 差の中央値が 0.1 以内に入る割合）は計算の前に notes.md にコミットする。雑音なしの 11×11 の τ 行列（課題ごと）は集計の JSON に無いので、G-GEAR でキャッシュから回す。手順 → 台本と自己検査（変異つき）→ /cross-review（Codex を含む）→ G-GEAR への引き継ぎ（`_handoff/next-session-ggear-matching-analysis14-regression.md`・相対パスでファイル名まで報告する）→ Mac で集計の JSON を読む。G-GEAR の結果を待つ間に 2〜4 を進める。
2. A・C（判断 26 の 2）: 抄録で事前登録で測ったこと（14 倍以上〔下端〕）と後から決めた 2 倍の線を分ける。§9.3 の手順を独立の小節にし（序論の C3 から節番号で指す）、段 2 に罰則を他の課題で選ぶ整列と部分の整列を加え、記録と書き手ごとの値で攻撃者を分け、R4(8) N = 10 の例を 1 文。抄録の句を「試せるが、見落としうる」に。抄録は 300 語の上限なので、足す分は他を削る。
3. 直す順 2〜6（verdict の 4）と図 2 の参照線（長さの攻撃者と 2/N。make_tables.py の図の座標）。移す案を先にし、足す案には同じ節で削る箇所を添える。本文 13,058 語から減らすのが目標。
4. 抄録・C2・結論の回帰の文は、分析 14 の結果が出るまで「別の公開物（zCDP・δ）で、基準は置かなかった」と分かる言い方に限る。結果が出たら残すか外すかを研究者に AskUserQuestion。
5. 測り直し（組版・語数・readability・図 2・図 3・表 6・表 7 を画像で見る）と verdict の 6 に直しの記録。判定の推移を並べて、次の round を回すか閉じるかを研究者に問う（R1〜R3 が minor なので、メインの確かめで閉じる案を推奨）。
6. その後 /cross-review（範囲は 4ac2b9af..HEAD の原稿と steering・Codex を含む）、匿名の repo の更新（判断 97 の手順・分析 9〜14。Force update の前に研究者に確かめる）。

## 組み方・守ること
- 組み方: `cd papers/keystroke-log-release-matching/manuscript-jedm && bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`。preprint は `bash build-preprint.sh <out-dir> /Users/johnd/paper-authors/keystroke-log-release-matching-preprint.tex`。表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`。読みやすさは `python3 -I .steering/20261020-public-keystroke-matching-manuscript/paper-write/readability.py papers/keystroke-log-release-matching/manuscript-jedm`。本文の語数は `texcount -sum -q -1` を本文の 10 節に当てた和（round 3 の 13,058 と同じ定義）。
- 文献の番号: この枝の最後は V635（DPCopula）。足すときは全枝の最大を登録の直前に見直す。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。round 3 の `tmp/`（接地の本文）は閉じるまで消さない。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
