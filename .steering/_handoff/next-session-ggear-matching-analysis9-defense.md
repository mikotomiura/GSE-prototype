# G-GEAR: 照合の論文 —— 分析 9（記録を出さない出し方）を回す

作成 2026-12-11（Mac・強める作業の判断 3）。枝 `docs/public-keystroke-matching-manuscript`。急ぎではない。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-ggear-matching-analysis9-defense.md を読んで、分析 9 を回して結果を push して。
```

## やること（記録と本文を読み直す・見込み 1 時間以内）

1. 枝を pull する。手順は `experiments/20261012-public-keystroke-matching/notes.md` の「探索的な分析の手順 その 5」（手順のコミット 2c2a12eb・台本 ec380235・レビューの直し 21f5f8b2）。
2. 本計算の venv（`~/.venvs/pkm-main`）で自己検査: `python -I scripts/selftest_defense.py` が PASS、`--mutants` で 5 つとも killed。
3. 回す（主のキャッシュは本計算のもの。陽性対照で 500 人の R0 の指標を照らす）:

```
python -I scripts/defense.py --source klicke --root raw/klicke/extracted/WritingTask \
  --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
  --compare-all results/main_all.json --workers 12 --out results/exploratory_defense.json
```

4. 陽性対照（3 行）がすべて ok・終了コード 0 なら、構造だけを確かめる（値は読まなくてよい）: 最上位のキーに書き手の一覧が無い・`samples` は `all` と `main500`・各セルの `writers` が整数。SHA-256・開始と終了の時刻（UTC）・コミット・並列数を notes.md の分析 9 の節の末尾に「実行の記録（分析 9）」として足し、出力と一緒にコミットして push する。

## 止まったとき
- 陽性対照が FAILED、`degenerate clipping interval`、`F1: M3 above the DP bound`、`non-finite` で止まったら、**直さずに**、出力の最後の 30 行を notes.md に貼らずに引き継ぎに書き、push して Mac に戻す（直すのは Mac の側。G-GEAR は回すだけ）。
- 時間が 3 時間を超えそうなら、`eps … done (… s)` の行の進み方を書いて止めてよい。

## 禁止
- 打鍵の記録・本文・キャッシュの中身を開かない・外部の LLM に送らない。出力の JSON は集計だけ。
- 既存の台本（run_main.py・utility.py・seeds.py など）を変えない（主のキャッシュの指紋が変わる）。原稿には触れない。
- `git add -A` を使わない。コミット前に `git branch --show-current`。
