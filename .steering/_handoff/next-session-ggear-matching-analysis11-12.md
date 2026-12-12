# G-GEAR: 照合の論文 —— 分析 11（順位相関の中央の DP）と分析 12（条件つき順位）を回す

作成 2026-12-12（Mac・強める作業の判断 10〜12）。枝 `docs/public-keystroke-matching-manuscript`。急ぎではない。分析 9・10 と同じ環境・同じキャッシュで回す。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-ggear-matching-analysis11-12.md を読んで、分析 11 と 12 を回して結果を push して。
```

## やること（記録と本文を読み直す・見込み: 分析 11 は数分〜十数分、分析 12 は 1〜数時間）

1. 枝を pull する。手順は `experiments/20261012-public-keystroke-matching/notes.md` の「探索的な分析の手順 その 7」（手順のコミット a2292510）と「実装で決めたこと（分析 11・12）」（/cross-review の直しを含む）。台本は `scripts/defense_v2.py`（分析 9・10 の `defense.py` は変えていない）。
2. 本計算の venv（`~/.venvs/pkm-main`・scikit-learn 1.5.2・threadpoolctl 3.7.0 は `requirements.txt` にある）で自己検査（`experiments/20261012-public-keystroke-matching/` で）:
   - `python -I scripts/selftest_defense_v2.py` が PASS（37 項目・Mac で約 3 分）。合成 1 の M4+ の行は「reported, not checked」で、1 倍より上でも正常（研究者の判断・notes の /cross-review の記録）。
   - `python -I scripts/selftest_defense_v2.py --mutants` で 6 つ（half_sens・no_split・fill_missing・in_sample・train_on_eval・no_hetero）とも killed。
3. 分析 11 を回す:

```
python -I scripts/defense_v2.py --analysis 11 --source klicke --root raw/klicke/extracted/WritingTask \
  --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
  --compare-all results/main_all.json --workers 12 --out results/exploratory_defense_tau.json
```

4. 分析 12 を回す（`--analysis 12` と出力の名前だけが違う）:

```
python -I scripts/defense_v2.py --analysis 12 --source klicke --root raw/klicke/extracted/WritingTask \
  --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
  --compare-all results/main_all.json --workers 12 --out results/exploratory_defense_pit.json
```

   - 所要の見込み: 合成の 160 人で分析 11 は約 40 秒、分析 12 は約 2 分（6 並列）。実データ（約 5,000 人）では、分析 12 の勾配ブースティングの当てはめが約 3,300 回（公開する側 2,380・攻撃者 960）。`analysis 12 per-writer work done (… s)` の行が出れば残りは集計だけ。
5. どちらも陽性対照（4 行）がすべて ok・終了コード 0 なら、構造だけを確かめる（値は読まなくてよい）:
   - 共通: 最上位のキーに書き手の一覧が無い。`samples` は `all` と `main500`。
   - 分析 11: 各 `samples.*.forms` に 12 のセル（`A_10(…)` と `A_1(…)` × ε 6 つ）。`parameters.bonferroni_cells` が `{"utility": 12}`。
   - 分析 12: 各 `samples.*.matching` に `P|10`・`P|100`・`P|1000`・`X(inf)|10`・`X(inf)|100`・`X(inf)|1000`。`parameters.bonferroni_cells` が `{"matching": 6, "utility": 1}`。最上位のキーは `preprocessing` と `missing_values` を含み、`preprocessing` のキーは `one_minus_r2`・`distance_correlation`・`u_decile_shares` だけ。
   - 配列の長さの最大（分析 11 は 6、分析 12 は 19 以下のはず）。
6. SHA-256・開始と終了の時刻（UTC）・コミット・並列数・`analysis 11 … done` / `analysis 12 … done` の行の秒を、notes.md の「探索的な分析の手順 その 7」の末尾（「実装で決めたこと（分析 11・12）」の後）に「実行の記録（分析 11・12）」として足し、出力 2 つと一緒にコミットして push する。分析 9・10 の出力（`results/exploratory_defense.json`・`results/exploratory_defense_single.json`）は変えない。

## 止まったとき
- 陽性対照が FAILED、`a resample crosses prompts`、`non-finite` で止まったら（あるいは Python の例外で落ちたら）、**直さずに**、出力の最後の 30 行を notes.md に貼らずにこの引き継ぎの末尾に書き、push して Mac に戻す（直すのは Mac の側。G-GEAR は回すだけ）。
- 分析 12 が 6 時間を超えそうなら、印字の進み方（`analysis 12 per-writer work done` が出たか）を書いて止めてよい。分析 11 の結果だけ先にコミットしてよい。

## 禁止
- 打鍵の記録・本文・キャッシュの中身を開かない・外部の LLM に送らない。出力の JSON は集計だけ。
- 既存の台本（run_main.py・utility.py・seeds.py・defense.py など）を変えない（主のキャッシュの指紋が変わる）。原稿には触れない。
- `git add -A` を使わない。コミット前に `git branch --show-current`。
