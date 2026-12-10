# データ

- 窓の元: 本人（研究者）の O1 の記録 `~/Documents/GSE-sessions/gse_o1_*.ndjson` のうち、過去の版（v0.1.40〜0.1.49・腕が無い・2026-10-01 以降）。`experiments/20261211-s1-gap-distributions/`（枝 `docs/s1-prereg-adr060`）の過去の群と同じ本。repo の外・コミットしない。
- 1 日の機会の数: 新しい版（v0.1.54 以上）の記録の、日ごとの無作為の層の `probe_arm` の行の数（腕を問わない）。5〜7 日の記録の後に数え、整数の配列の JSON のファイルを作り、そのパスを `NDAY_JSON` で渡す（記録を待つ値・conditions.md M2）。
- 中間の窓の元 `~/.cache/gse-s1-power/pool.json`（0600）には時刻が入る。コミットしない・外へ出さない。
- 生ログ・時刻列・集計を外部の LLM に送らない（data-privacy）。
