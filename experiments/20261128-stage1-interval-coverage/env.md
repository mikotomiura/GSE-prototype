# 環境

- 機械: macOS 27.0（研究者の Mac・arm64）
- Python 3.14.4・numpy 2.5.2（`requirements.txt`）。venv は `~/gse-venvs/handmark-desk`（`PYTHON` で変えられる）
- 借りる部品（変えずに読み込む）: 判定は `experiments/20261127-stage1-analysis/scripts/judge.py`（解析と同じ関数）、生成は `experiments/20261127-stage1-required-stuck-rate/scripts/pooled.py` の `gen_person`（と、その中で使う `required_rate.py`・`daysim.py`）
- BLAS のスレッドは 1（run.sh）
