# G-GEAR: 照合の論文 —— 分析 14（回帰係数の雑音の引き直し）を回す

作成 2026-12-12（Mac・強める作業の判断 26 の 1）。枝 `docs/public-keystroke-matching-manuscript`。分析 9〜12 と同じ環境・同じキャッシュで回す。見込みは数分（準備と陽性対照が分析 11 と同じ・引き直しは軽い）。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-ggear-matching-analysis14-regression.md を読んで、分析 14 を回して結果を push して。
```

## やること

1. 枝を pull する。手順は `experiments/20261012-public-keystroke-matching/notes.md` の「探索的な分析の手順 その 9」（手順のコミット 031813fa）と「実装で決めたこと（分析 14）」（/cross-review の直しを含む。判定は割合の側）。台本は `scripts/regress14.py`（`defense_v2.py` は変えていない）。
2. 本計算の venv（`~/.venvs/pkm-main`）で自己検査（`experiments/20261012-public-keystroke-matching/` で）:
   - `python -I scripts/selftest_regress14.py` が PASS（34 項目・Mac で約 76 秒）。
   - `python -I scripts/selftest_regress14.py --mutants` で 4 つ（half_sens・no_sqrt55・reuse_r0・no_proj_base）とも killed（Mac で約 6 分）。
   - macOS では matmul の RuntimeWarning が出るが判定に関係しない。Windows で出なくても正常。
3. 入力の確かめ: `results/exploratory_defense_tau.json` の SHA-256 が `92332fc3bcf3192361bb7e841de3b6d896c610bf5f1bd0f752e36e16101927bf`（台本も確かめて、違えば止まる）。
4. 分析 14 を回す:

```
python -I scripts/regress14.py --source klicke --root raw/klicke/extracted/WritingTask \
  --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
  --compare-all results/main_all.json --tau results/exploratory_defense_tau.json --workers 12 \
  --out results/exploratory_regression_redraw.json
```

5. 分析 11 の陽性対照 4 行がすべて ok、`positive control ok`、`analysis 14 all done`・`analysis 14 main500 done`、終了コード 0 なら、構造だけを確かめる（値は読まなくてよい）:
   - 最上位の `analysis` が 14、`redraws` が 1000、`rho_grid` が 8 つ、`source` が `klicke`、`mutate` の鍵が無い。
   - `samples` は `all` と `main500`。それぞれ `rho` に 8 つの鍵、`monotone`（`median`・`q95`）、`rho_star`、`r0_position`（`0.1`・`0.5`）、`projection_effect_no_noise`、`min_eigenvalue_no_noise`・`condition_number_Rxx_no_noise`（各 4 課題）。
   - 書き手の ID・β・τ・r̃ の値が無い（鍵に `beta`・`tau`・`r_tilde` が無い）。
6. SHA-256・開始と終了の時刻（UTC）・コミット・並列数・`done` の行の秒を、notes.md の「探索的な分析の手順 その 9」の末尾（「実装で決めたこと（分析 14）」の後）に「実行の記録（分析 14）」として足し、出力と一緒にコミットして push する。他の結果の JSON は変えない。

## 止まったとき
- 陽性対照が FAILED（印字は名前だけ）、Python の例外、`the criterion was set for R = 1000` などで止まったら、**直さずに**、出力の最後の 30 行をこの引き継ぎの末尾に書き、push して Mac に戻す（直すのは Mac の側。G-GEAR は回すだけ）。

## 禁止
- 打鍵の記録・本文・キャッシュの中身を開かない・外部の LLM に送らない。出力の JSON は集計だけ。
- 既存の台本（run_main.py・utility.py・seeds.py・defense.py・defense_v2.py など）を変えない。原稿には触れない。
- `git add -A` を使わない。コミット前に `git branch --show-current`。
