# G-GEAR: 照合の論文 —— 分析 8 の追補（族と λ を組で選ぶ Acv）を回す

作成 2026-12-01（Mac・判断 99）。PoPETs #55 の差し替えの締切は **2026-12-01 20:59 JST**。**急ぎ**。分析 8 を回したのと同じ手順・同じコマンド。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-ggear-matching-analysis8b-joint.md を読んで、分析 8 の追補を回して結果を push して。
```

## やること（キャッシュを読むだけ・約 1 分）

1. 枝 `docs/public-keystroke-matching-manuscript` を pull する。手順は `experiments/20261012-public-keystroke-matching/notes.md` の「分析 8 の追補」（コミット 2344fa1b）。
2. 自己検査: `python -I scripts/selftest_exploratory_cv.py` が PASS、`--mutants` で 2 つとも killed。
3. 分析 8 と**同じコマンド**で回す（出力は同じ `results/exploratory_cv_lambda.json` を上書きする。既存の分析 8 の値は変わらないはず）:

```
python -I scripts/exploratory_cv.py --source klicke --root raw/klicke/extracted/WritingTask \
  --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
  --lambda-cache raw/derived/explore_cache/analysis6/235471612bb2e745 \
  --compare-lambda results/exploratory_lambda.json \
  --scan-cache raw/derived/explore_cache/analysis7/268b6f9c30209685 \
  --compare-scan results/exploratory_scan.json --out results/exploratory_cv_lambda.json --workers 12
```

4. 陽性対照がすべて identical・終了コード 0 なら、**前の出力と `cells`・`strongest`・`chosen_lambda` が同じであること**を構造の比較で確かめ（値は見なくてよい。`git diff` で増えたのが `chosen_joint`・`joint_note`・`joint_cells` だけであることを見る）、新しい SHA-256 と時刻を notes.md の「実行の記録（分析 8）」に 1 行足して、両方をコミットして push する。

## 止まったとき・禁止
- 分析 8 の引き継ぎ（`next-session-ggear-matching-analysis8-cv-lambda.md`）と同じ。既存の台本 `exploratory_lambda.py` は変えない。原稿には触れない。
