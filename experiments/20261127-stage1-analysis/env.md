# 環境

- 機械: macOS 27.0（研究者の Mac・arm64）
- Python 3.14.4・numpy 2.5.2（`requirements.txt`）。venv は `~/gse-venvs/handmark-desk`（`PYTHON` で変えられる）
- 借りる部品（変えずに読み込む）: `experiments/20261103-stall-candidates-c1c2c6/candidates.py`（C0・C1・C2 の検出・C0 は gse-replay の onsets との一致を自己検査する）、`experiments/20261102-stall-decomposition/o1/build_o1.py`（gse-replay の中間）、`experiments/20261103-mhd-dryrun-v2/scripts/daysim.py`（`wfit`・`calib_w`・`circ_counts`）
- gse-replay: `src-tauri/target/debug/gse-replay`（`cargo build --bin gse-replay`・`REPLAY` で変えられる）。凍結のときのコミットで作る
- BLAS のスレッドは 1（run.sh）
