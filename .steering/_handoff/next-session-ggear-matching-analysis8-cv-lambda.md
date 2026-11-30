# G-GEAR: 照合の論文 —— 探索の分析 8（学習用の課題で λ を選ぶ攻撃者）を回す

作成 2026-12-01（Mac・判断 99）。PoPETs #55 の差し替えの締切は **2026-12-01 20:59 JST**。Mac 側は 20:00 までに値を原稿に入れたい。**急ぎ**。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-ggear-matching-analysis8-cv-lambda.md を読んで、分析 8 を回して結果を push して。
```

## やること（キャッシュを読むだけ・整列は回さない・数分の見込み）

1. worktree（照合の論文の実験の置き場。分析 6・7 を回したのと同じチェックアウト）で、枝 `docs/public-keystroke-matching-manuscript` を pull する。手順は `experiments/20261012-public-keystroke-matching/notes.md` の「探索的な分析の手順 その 4」（コミット 3005a3be）。
2. 自己検査（データなし）: `python -I scripts/selftest_exploratory_cv.py` が PASS、`--mutants` で 2 つとも killed。
3. 実行（`experiments/20261012-public-keystroke-matching/` で。分析 6・7 と同じ Python 環境）:

```
python -I scripts/exploratory_cv.py --source klicke --root raw/klicke/extracted/WritingTask \
  --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
  --lambda-cache raw/derived/explore_cache/analysis6/235471612bb2e745 \
  --compare-lambda results/exploratory_lambda.json \
  --scan-cache raw/derived/explore_cache/analysis7/268b6f9c30209685 \
  --compare-scan results/exploratory_scan.json --out results/exploratory_cv_lambda.json --workers 12
```

4. 陽性対照の行がすべて identical で、終了コード 0 なら、`results/exploratory_cv_lambda.json` の SHA-256 と実行の時刻（UTC）・かかった時間を notes.md の「その 4」の末尾に「実行の記録」として書き、両方をコミットして push する。
5. 出力は集計だけ（書き手の ID なし）であることを構造だけで確かめる（値は見なくてよい）。

## 止まったとき

- 陽性対照が differ で止まったら、どの対照かと件数だけを notes.md に書いて push し、直さずに知らせる（Mac 側で判断する）。とくに「analysis 6/7 cache of the current code」が differ なら、指紋の計算の違い（読み込んだモジュール）が疑わしい。台本 `exploratory_lambda.py` は変えない（キャッシュの指紋に入る）。
- 書き手を名指す可能性があるので、エラーの本文を記録やコミットに貼らない（型だけ）。

## 禁止

- 本計算・分析 6・7 のキャッシュと results の既存のファイルを変えない。
- 原稿（papers/）には触れない（Mac 側で入れる）。
