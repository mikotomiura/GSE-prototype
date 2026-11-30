# 段 1 の終了判定（2026-11-21）

事前登録 `docs/preregistration-stage1.md` の S1-G2（各人の最低の件数・割付の日数・区間の精度・最長の期間）と §3（要る日数の見込み）を計算する script。条件は `conditions.md`、作業記録は `.steering/20261121-stage1-prereg-values-and-stop-rule/`。

- `bash run.sh selftest` —— 自己検査・変異・借りる部品の陽性対照
- `RECORDS_DIR=... UTC_OFFSET_SECS=32400 [VALUES_JSON=...] bash run.sh records` —— 記録の件数（`FINAL=1` と値があるときだけ判定）
- `COUNTS_JSON=... bash run.sh need` —— 件数の要約から要る日数の見込み

判定は「続ける（continue）・判定できる（decidable）・判定不能（undecidable）」の 3 つ（第 2 版・conditions.md K4′。全員を最長の期間まで続け、達した時点で下限を見る。第 1 版の「届いた（reached）」は無くした）。管理シートに載せるのは件数と判定だけで、計算はシートでしない。

第 7 版（2026-11-30・判断 72・74）: 陽性は手応えのカード（ADR-058）の `progress_label` の `not_progressed`。`records` の既定の出力は収集中でも出してよい量（ラベルを読まない量）だけで、陽性・陰性・C1・C2 の中の回答の数と判定は `FINAL=1`（確認の参加者の全員が 56 日を終えたかやめた後に 1 回だけ）を付けたときだけ出す。
