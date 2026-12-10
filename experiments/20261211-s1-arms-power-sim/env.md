# 環境

- Python 3.14.4（`python3 -I`）と numpy 2.5.2（引き直しの内側だけ）。解析の script `experiments/20261204-stage1-arms-analysis/scripts/analysis.py`（`ANALYSIS_VERSION` s1-kr-2）を import する。macOS（Darwin 27.0.0）・10 CPU。
- 乱数: `SEED`（20261211）。場面と回ごとに `random.Random(f"{SEED}:{場面}:{回}")`、引き直しはその乱数から作った numpy の種。
- 版: `SIM_VERSION` ＝ s1-power-1。
