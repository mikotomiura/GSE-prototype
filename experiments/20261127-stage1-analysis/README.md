# 段 1 の確認の解析（2026-11-27）

事前登録 `docs/preregistration-stage1.md` の H1〜H3・S1-A3〜A7・S1-B1〜B6・S1-C4・S1-D3・D4・S1-E1〜E8・S1-F3・F9・F11・S1-J1〜J3 を計算する script。開け方は S1-G1 の 3 段。作業記録は `.steering/20261121-stage1-prereg-values-and-stop-rule/`（判断 67・68）。

- 条件: `conditions.md`（本文が一意に決めていなかった点・まだ実装していない点）・環境: `env.md`・入力: `data.md`
- `bash run.sh selftest` —— 合成の記録の自己検査と変異
- `CONFIG=... STAGE=a|b|c OUT=... [STAGE_A=...] [STAGE_B=...] bash run.sh stage` —— 確認の参加者の記録（凍結の後・S1-G1 の条件がそろってから）
- 判定の関数は `scripts/judge.py` の 1 か所（終了判定の script も S1-A3 の定義をここから読む）。
- 第 3 版（2026-11-30・判断 72〜76）: 陽性は手応えのカード（ADR-058）の `progress_label` の `not_progressed`。`records.py` が `progress_label` を読み、`judge.positive_main` が陽性を決める。段 b の出力は S1-E7 と H4b だけで、S1-E8 の当てはめと打鍵の量だけの床（S1-E3）は段 c（`conditions.md` C11）。
