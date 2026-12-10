# 設計: 節 K の見込みの模擬（2026-12-11）

## 置き場
- 実験 `experiments/20261211-s1-arms-power-sim/`（この worktree・枝 `feature/s1-freeze-tools-2`）。解析の script（同じ枝の `experiments/20261204-stage1-arms-analysis/scripts/analysis.py`）を import して使い回すため、同じ枝に置く。
- 事前登録の文は枝 `docs/s1-prereg-adr060`（worktree `/Users/johnd/GSE-prototype-s1-prereg-adr060`）。

## 模擬の形（条件は conditions.md の M1〜M8）
- 窓の元: 過去の版の記録を analysis.py の `read_records`・`missing_intervals`・`intervention_spans` で読み、60 秒の格子の時刻ごとに窓の作業の打鍵の列と欠けの印を持つ（~/.cache の 0600・コミットしない）。
- 1 人: 56 日（前期 28・on 14・off 14）。日ごとに元の日を復元抽出し、1 日の機会の数（記録を待つ値・感度に Poisson 4・6.3・8）だけ、空けと上限を満たす時刻を取る。腕は 1/3 ずつ。
- 潜在の結果を全部作り、真の効果 Δ_true を出す（被覆を測るため）。(a) はカードの区間の押下を消し τ 遅らせる（判断 2）。しおりは (c) と (b) を同じ一様乱数で結ぶ。
- 解析: 腕のくじだけを K 回引き直す（結果は動かさない）。Δ・p・反転は numpy で書き直し、自己検査で analysis.py と一致を縛る。判定は `analysis.judge_k`（n_k ＝ 0 で呼び、n_K は後から当て直す）。
- 決めるもの: n_K と K（M7 の規則・効果の向きを見ない）。δ は決めてある（判断 1・3）。

## テスト
- 自己検査（合成のデータだけ）: 止まりの式・(a) の窓の変形・空けと上限・numpy と analysis.py の一致（30 例）・(b) ≥ (c)・鋭い帰無で真の差 0・決定性・小さな模擬で偽の判定と被覆。変異で落ちること。
- 記録では回さない（条件の固定の後）。時間は合成の窓の元で測る。
