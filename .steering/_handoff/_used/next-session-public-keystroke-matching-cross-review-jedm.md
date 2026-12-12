# 次のセッション（Mac）: 照合の論文 —— /cross-review（JEDM 版）と匿名の repo の更新

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。前の引き継ぎ `next-session-public-keystroke-matching-round4-E.md`（`_used/` へ移した）の続き。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-cross-review-jedm.md を読んで、照合の論文（JEDM 版）の /cross-review と匿名の repo の更新を進めて。
```

## 済んだこと（2026-12-12）
- attack-me round 4（E だけ・Codex つき）: major（E「直してから回す」・Codex major）。記録は `.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-4/verdict.md`（92e21fd9）。
- 研究者の判断（判断 30）: 回帰は言い方で答える（共線を外す計算は足さない）・直す一覧は全部・日本語の翻訳ログは付録 C へ・直した後はメインの確かめで閉じる。
- 直し（48822d6f・push 済み）: 本文 12,504 語・抄録 299 語・0 errors・overfull 12・75 頁。preprint も 0 errors（49 頁）。直しとメインの確かめの記録は verdict の 6。attack-me はこれで閉じた。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 28〜30、`tasklist.md` の 4。
2. round 4 の `verdict.md`（特に 4 の「未解消のまま」と 6）。

## やること（順に）
1. /cross-review（範囲 4ac2b9af..HEAD の原稿 `papers/keystroke-log-release-matching/manuscript-jedm/` と steering。Codex を含む。memory: 毎回 Codex）。Codex には既知の未決（verdict の 4 の「未解消のまま」）を渡す。指摘を直したら判断として記録。
2. /cross-review の後に round 3 と round 4 の `tmp/` を消す（attack-me Skill の記録の節）。
3. 匿名の repo の更新（判断 97 の手順・分析 9〜14。Force update の前に研究者に確かめる）。

## 組み方・守ること
- 組み方: `cd papers/keystroke-log-release-matching/manuscript-jedm && bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`。preprint は `bash build-preprint.sh ~/.cache/jedm-preprint /Users/johnd/paper-authors/keystroke-log-release-matching-preprint.tex`。readability は `python3 -I .steering/20261020-public-keystroke-matching-manuscript/paper-write/readability.py papers/keystroke-log-release-matching/manuscript-jedm`。本文の語数は `texcount -sum -q -1` を本文の 10 節に当てた和。抄録は 300 以下。
- 文献の番号: この枝の最後は V635。足すときは全枝の最大を登録の直前に見直す。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
