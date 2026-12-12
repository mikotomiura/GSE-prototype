# 次のセッション（Mac）: 照合の論文 —— attack-me と /cross-review（JEDM）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（227d921d まで push 済み・PR なし）。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-attack-me.md を読んで、照合の論文の attack-me（Codex を含む）と /cross-review を進めて。
```

## 済んだこと（2026-12-12・eaf5b8fe〜227d921d）
- 手引き（C3）: 考察の takeaways を研究の問いごとの出し方に組み直し、判断の表（表 7）を 1 枚。序論の C3・考察の冒頭と限界・結論に C1。
- 脅威の節を約 1,300 語にし模式図 1 枚。元の全文は付録 A（`appendix-threat.tex`）。
- `preprint.tex` に withhold と appendix-withhold と appendix-threat。`\Description`・`\citeN` を preprint で定義。年の無いウェブページ 4 件は year = 2026（acmtrans は n.d. の点を落とす）。
- 本文の記号を言葉の名前に（表の列は記号のまま）。結果の「contribution C1」を C2 に直した。
- 40 語を超える文 80 → 4（Sonnet 4 本・数字と数式とキーの一致を台本で照合）。数は design.md「読みやすさの後の数」。
- 棚卸し（初案を渡さない Opus）→ 抄録などの言い回しを数に合わせた（every form・in the median）→ 題（判断 16）: "Linking Released Keystroke Logs to Texts Held by Others: Processing Does Not Prevent It, and What Can Be Released Instead"。
- 組版: 本稿は誤り 0・未定義 0・はみ出し 12、preprint は誤り 0・はみ出し 2。抄録 295 語。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 9〜16、`tasklist.md`。
2. `.claude/skills/attack-me/SKILL.md`（GSE 本線にある。Codex を毎回加える・既知の未決を Codex に渡す・判定の推移を見て止める）。
3. 棚卸しで出た「懐疑的な読者の言うこと」（下）を、attack-me の Codex に既知の未決として渡すかの材料に。

## 棚卸しが挙げた弱点（未対応・attack-me の前に知っておく）
- 序論・抄録で探索的な C1 を登録した C2 より前に置いている（判断 15 で研究者が選んだ順。蒸し返さない。査読者が突けば既知の論点として扱う）。
- 「processing did not prevent the link」は登録の結果として書いているが、登録に合否の基準は無い（protocol.tex 13 行「No pass or fail criterion is set」）。
- 22 倍は総文字数だけの攻撃者で届く点推定（区間 1.4〜3.4%）。
- A9 の比べる相手は雑音なしの順位相関（生の Pearson と中央値 0.056・最大 0.18 違う）。
- 否定や限定が 2 つ以上の文は 68（目標 40 以下・tasklist の 2 の残り）。

## やること
1. （任意）否定や限定の重なりを減らす（68 → 40 以下）。やるなら数字・数式・キーの照合台本（前回は scratchpad に置いた。消えていれば作り直す: 前後のファイルで数字・`$..$`・`\cite/\ref/\label` の Counter を比べる）を通す。
2. attack-me（`papers` の型・Codex を含む）。対象は `manuscript-jedm/` の本稿（main.pdf を pdftotext にしたものでよい）。
3. 指摘を一次で裏取り → 直す → 判定の推移を見て止める。
4. /cross-review（diff は 4ac2b9af..HEAD の原稿と steering）。
5. tasklist の 4 を閉じる。PR を出すかは研究者に AskUserQuestion。

## 組み方
`bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`。preprint は `bash build-preprint.sh <out> <作者ファイル>`（作者ファイルは repo の外に \ppauthor・\ppaffiliation・\ppemail・\pporcid を定義した仮のものでよい）。表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`。読みやすさは `python3 -I .steering/20261020-public-keystroke-matching-manuscript/paper-write/readability.py papers/keystroke-log-release-matching/manuscript-jedm`（withhold.tex は BODY の外なので別に測る）。図と表を変えたら pdftoppm で画像にして自分で見る。

## 守ること
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める（PR は研究者に確かめる）。
- PoPETs 版（`manuscript/`）は変えない。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
