# 環境

- 機械: macOS・arm64（研究者の Mac）
- Rust: rustc 1.98.1 (48a229cea 2026-09-01)。`gse-mirror-desk` は `src-tauri/Cargo.lock` のまま（debug）。刺激は本番と同じ `MirrorStage`
- Python: Python 3.14.4・numpy 2.5.2（`experiments/20261115-handmark-leak-desk/requirements.txt` の venv `~/gse-venvs/handmark-desk` を共用）
- HMM: 使わない（M1〜M6 は打鍵の時刻と鏡の段だけ）。M7・M8 で使うときに刻む
- スレッド: BLAS の並列は 1（run.sh）
