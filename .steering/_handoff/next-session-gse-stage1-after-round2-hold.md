# 次のセッション: 段 1 の事前登録は凍結を保留中（attack-me round 2 は major）。全体の直しの後にスライド

作成: 2026-11-28。worktree `/Users/johnd/GSE-prototype-prereg-values`・枝 `docs/stage1-prereg-values-and-stop-rule`（push していない・PR 未作成）。前の引き継ぎ `next-session-gse-stage1-attack-me-round1-fixes.md`（同じ worktree の `.steering/_handoff/`）の 1〜3 は済み、4（凍結）は研究者の指示で保留。

## ここまで

- 判断 69 の直しを入れた（ddeb42d7）。細部は判断 70。終了判定の script は第 6 版。
- 被覆の模擬（`experiments/20261128-stage1-interval-coverage/`・条件 f7a88092・結果 41c49d4f）: H1〜H3 とも帯 [0.90, 0.98] の外。S1-E5 に注記の値を書き、解析の出力にも注記を足した。
- attack-me round 2 は major（判断 71・`.steering/20261121-stage1-prereg-values-and-stop-rule/attack-me/prereg-stage1/round-2/verdict.md`）。直す一覧は verdict の 3。

## 研究者の指示（2026-11-28）

- 凍結は待つ。コンセプト（枝 `docs/gse-concept-field-companion`・worktree `~/GSE-prototype-wt-concept`）を含む全体の直しがまだだから。
- 全体の直しを決めた後に、研究設計と計画書を含めたスライドを作る。研究者が見てレビューし、議論する。

## やること（順に）

1. コンセプトを含む全体の直しを決める（研究者と）。段 1 の事前登録に響く点を拾う。
2. 研究設計と計画書を含むスライドを作る（図を主に・memory の feedback-slides-figure-first）。研究者のレビューと議論。
3. 議論の後に、round 2 の直し（verdict の 3）と全体の直しを事前登録に入れる。判定の推移（major → major）を見て round 3 を回すか研究者に問う。
4. 凍結は、その後。push・PR は研究者に確かめる。

## 守ること

- 本人の記録の中身・判定・推定・日ごとの値を出力しない。記録の集計を Codex に送らない（伏せた写しは `attack-me/prereg-stage1/scripts/mask_for_codex.py`）。
- gse-next（`~/Desktop/S1_実施用_macOS/`）を止めない。
