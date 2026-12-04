# 引き継ぎ: S14〜S16 のコードと集計の値を公開 repo へ入れ、TMLR の補足の匿名 ZIP を作る（2026-12-04 →次のセッション）

作業場所: `~/GSE-prototype-paper3`（worktree・枝 `docs/gse-paper3-per-person-learning`）。TMLR 版は `papers/per-person-learning/manuscript/tmlr.tex`（`paper-write/to_tmlr.py` で main.tex と supplement.tex から生成・判断 11）。

## 研究者が決めたこと（聞き直さない・2026-12-04）
- 公開は点検してから行う。点検の前に push しない。公開 repo は GitHub の per-person-keystroke-models と Zenodo 24395569。
- プレプリントは投稿と同じ時期に新しい版（[preprint] の版・投稿先は書かない）。今は出さない。
- attack-me は回さない。

## 次にすること
1. S14（重みを見る目）・S15（窓の歩み・枝 exp/gse-per-person-window-overlap）・S16（gain-source・`~/GSE-prototype-gain-source` 枝 exp/gse-per-person-gain-source）のコードと集計の値を集める。書き手ごとの値を出さない（Data availability の約束）。`archive-publish-leak-channels` の記憶（コミットのメッセージ・派生値・図・作者メール）に沿って点検する。
2. 公開 repo に入れ、Zenodo を新しい版に。README と Zenodo に投稿先と状態を書かない。
3. Code availability の文（main.tex の宣言・凍結の句）を現在形にする。逸脱として decisions に記録し、to_tmlr.py の置き換え（"anon code links"）の旧い文も合わせて直し、tmlr.tex を作り直す。
4. 匿名の ZIP（TMLR の補足・100MB まで）: 公開 repo の写しから著者名・URL・git の履歴を除いたもの。中身を grep で確かめる。
5. 終えたら tasklist の「S14〜S16 のコードと集計の値を公開 repo へ」を閉じる。

## 守ること
- 実データの書き手ごとの値・打鍵の中身を開かない・repo に入れない・外部の LLM に送らない。
- PR を開かない（push まで）。`.codex/budget.json` はこの worktree でコミットしない。
