# 次のセッション（Mac）: 照合の論文 —— attack-me round 3（JEDM 版）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。前の引き継ぎ `next-session-public-keystroke-matching-attack-me-r2-fixes-part2.md` の続き。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-attack-me-r3.md を読んで、照合の論文（JEDM 版）の attack-me round 3 を回して。
```

## 済んだこと（2026-12-12）
- round 2 の直し 1〜7 を全部（eee5d7eb・分析 13 の eefdd4cf まで・23034155・b6941ffc・4cc272d8）。記録は `attack-me/manuscript-jedm/round-2/verdict.md` の 6、私が決めたことは decisions.md 判断 23・24。
- 研究者の判断（判断 25）: round 3 を回す。判断 23・24 はこのまま。
- 組版は誤り 0・未定義 0・overfull 12、抄録 300 語、preprint も誤り 0。readability（本文 9 節）10,304 語・40 語超 16・否定や限定が 2 つ以上 63（目標 40 は未達・既知の未決に入れる）。§8 は 2,755 語。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 22〜25、`tasklist.md`。
2. `attack-me/manuscript-jedm/round-2/verdict.md` 全体（とくに 4 と 6）、round 2 の `brief-*.md`・`carryover-*.md`・`context-*.md`（round 3 の依頼文の型）。
3. attack-me Skill（`.claude/skills/attack-me/SKILL.md`）。Codex を加える（feedback-attack-me-include-codex）。Codex には既知の未決を渡す（feedback-codex-gets-known-open-items）。

## やること
1. round 3 の対象は HEAD（4cc272d8 以降）の `manuscript-jedm/`。carryover に round 2 の指摘（A〜H・1 人だけの指摘）と直しの記録（verdict の 6）を入れ、閉じたかを各役に判定させる。
2. 既知の未決（Codex にも渡す）: 題の後半、主催者への通知、記録ごとの最悪の場合の本文への移設、回帰の DP の代替、プログラミングの記録、overfull 12、否定や限定の重なり（63）、匿名の repo の更新（予定）、表 4 の行は事前登録の主表なので減らさない。
3. 査読の結果を一次で裏取りし、verdict.md（判定・一致の表・直す順）を書く。判定の推移（major → major → ?）を添えて、直す一覧を研究者に AskUserQuestion（推奨と理由つき・日本語）。
4. その後 /cross-review（範囲は 4ac2b9af..HEAD の原稿と steering・Codex を含む）、匿名の repo の更新（判断 97 の手順・分析 9〜13。Force update の前に研究者に確かめる）。

## 組み方・守ること
- 組み方: `cd papers/keystroke-log-release-matching/manuscript-jedm && bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`。preprint は `bash build-preprint.sh <out-dir> /Users/johnd/paper-authors/keystroke-log-release-matching-preprint.tex`。表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`。読みやすさは `python3 -I .steering/20261020-public-keystroke-matching-manuscript/paper-write/readability.py papers/keystroke-log-release-matching/manuscript-jedm`。main.txt は pdftotext -layout で取り直す。
- 文献の番号: この枝の最後は V635（DPCopula）。足すときは全枝の最大を登録の直前に見直す。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。round 2 の `tmp/` は round 3 でも使う。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
