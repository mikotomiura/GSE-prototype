# G-GEAR: 照合の論文 —— 分析 10（指標 1 つと点数）を回す

作成 2026-12-12（Mac・強める作業の判断 5・6）。枝 `docs/public-keystroke-matching-manuscript`。急ぎではない。分析 9 と同じ環境・同じキャッシュで回す。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-ggear-matching-analysis10-single.md を読んで、分析 10 を回して結果を push して。
```

## やること（記録と本文を読み直す・見込み 30 分以内。分析 9 は約 5.3 分）

1. 枝を pull する。手順は `experiments/20261012-public-keystroke-matching/notes.md` の「探索的な分析の手順 その 6」（手順のコミット 12b62a8e・/cross-review の直しは notes の「実装で決めたこと（分析 10 の値を見る前）」）。台本は分析 9 と同じ `scripts/defense.py` に `--single` を足したもの。
2. 本計算の venv（`~/.venvs/pkm-main`）で自己検査: `python -I scripts/selftest_defense.py` が PASS、`--mutants` で 7 つ（half_noise・const_from_eval・c_sens_g・nanmean・train_scale・per_measure_family・no_noise）とも killed。
3. 回す（`experiments/20261012-public-keystroke-matching/` で。分析 9 のコマンドに `--single` を足し、出力の名前を変えたもの）:

```
python -I scripts/defense.py --source klicke --root raw/klicke/extracted/WritingTask \
  --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
  --compare-all results/main_all.json --workers 12 --single --out results/exploratory_defense_single.json
```

4. 陽性対照（4 行）がすべて ok・終了コード 0 なら、構造だけを確かめる（値は読まなくてよい）: 最上位のキーに書き手の一覧が無い・`samples` は `all` と `main500`・各 `samples.*.measures` に 10 の指標・`writers` の葉がすべて整数・`parameters.bonferroni_cells` が `{"matching": 240, "utility": 80}`。SHA-256・開始と終了の時刻（UTC）・コミット・並列数・`single eps … done` の行の秒を、notes.md の「探索的な分析の手順 その 6」の末尾に「実行の記録（分析 10）」として足し、出力と一緒にコミットして push する。
5. 分析 9 の出力 `results/exploratory_defense.json` は変えない（`--single` を付けずに回し直さない）。

## 止まったとき
- 陽性対照が FAILED、`degenerate clipping interval`、`F1: M3 above the DP bound`、`non-finite` で止まったら、**直さずに**、出力の最後の 30 行を notes.md に貼らずに引き継ぎに書き、push して Mac に戻す（直すのは Mac の側。G-GEAR は回すだけ）。
- 時間が 2 時間を超えそうなら、`single eps … done (… s)` の行の進み方を書いて止めてよい。

## 禁止
- 打鍵の記録・本文・キャッシュの中身を開かない・外部の LLM に送らない。出力の JSON は集計だけ。
- 既存の台本（run_main.py・utility.py・seeds.py など）を変えない（主のキャッシュの指紋が変わる）。原稿には触れない。
- `git add -A` を使わない。コミット前に `git branch --show-current`。
