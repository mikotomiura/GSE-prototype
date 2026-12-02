# 入力

- KLiCKe [V264]: `~/gse-public-data/klicke/work/w*.json`（4,992 セッション・1 人 1 セッション）。作り方と出典・利用条件は `experiments/20261101-klicke-early-stall-trigger/data.md`。使うのは `keys` の時刻と `observed_intervals` だけ（キーの種類は使わない）。
- CS1 2019 年版 [V243]: `~/gse-public-data/cs1/work2019/u*.json`・`units.json`（課題 → 書き手の通し番号）。作り方と承諾は `experiments/20261104-cs1-landscape/`。取っておいた書き手（holdout）は作るときに読み飛ばしてあり、ここでも開かない。使うのは `keys` の時刻と `blocks` だけ。
- 中間（区間・状態の列）は `~/gse-public-data/mirror-desk/`（repo の外）。results/ には集計だけを置く。
- 記録を外部の LLM（Codex を含む）に送らない。本人の記録は使わない（M7・M8 は後で）。

## 本人の記録（版 3・M7・M8）

- 置き場・選び方・割付の表・区間指定削除の台帳は `experiments/20261115-handmark-leak-desk/data.md` と同じ（段 1 の記録・表の SHA-256 `e19e51c9…20da`）。使うのは 2026-12-01 の日まで。
- 回したら、写しの番号と SHA-256 の一覧（`results/records/inputs_<回>.json`）をここから指す。元のファイル名は残さない。
