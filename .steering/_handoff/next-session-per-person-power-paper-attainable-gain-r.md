# 次のセッション（HP Z2 か Mac）: 各 k で得られる得の土台 R を回して push するだけ

> 作成: 2026-12-15（G-GEAR）。枝 `docs/per-person-power-paper`。前の引き継ぎは `next-session-per-person-power-paper-attainable-gain.md`（計画・コード・P はこの枝で済んだ）。
> G-GEAR に土台 R の袋は無い（`~/gse-public-data/landscape/stage1/bag.pkl` が無いことを 12-15 に確かめた）ので、袋のある機械で回す。
> **このセッションの範囲は R の計算・分け・コミット・push まで。** 論文への反映と attack-me round 3 は G-GEAR の元のセッションで続ける（研究者の決定・12-15）。原稿（`papers/`）は触らない。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-paper-attainable-gain-r.md を読んで、土台 R の「各 k で得られる得」を回し、分けてコミットし push して止まって。
```

## ここまでの状態

- 計画: `.steering/20261215-per-person-power-paper/attainable-gain/plan.md`（commit 323a3681・計算の前に固定）。読みの規則・a の格子・選び方はここ。結果を見て動かさない。
- コード: 同じ dir の `attain.py`（凍結した oracle.py・writers.py・transform.py を import するだけ）と `classify.py`（読みの規則で主の地図のセルを分け、補足の表を書く）。
- 土台 P は済み（`out_P.json`・自己検査はすべて通った）。所要は G-GEAR の 16 並列で 521 秒（うち 350 秒ほどは P の合成のセッションを作る時間で、R には無い）。R は数分〜10 分前後の見込み。

## 手順

1. 枝を取る: `git fetch && git switch docs/per-person-power-paper`（worktree でもよい）。`git log --oneline -3` に 276ee2f1（P と引き継ぎ）があることを確かめる。
2. 回す:
   ```
   cd .steering/20261215-per-person-power-paper/attainable-gain
   OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -I -X utf8 attain.py run R out_R.json --jobs 16 \
     --bag ~/gse-public-data/landscape/stage1/bag.pkl --writers-out ~/gse-public-data/landscape/stage1/attain_r_writers.json > run_R.log 2>&1
   ```
   - `--jobs` はその機械のコア数に合わせる。
   - 書き手ごとの値は repo の外（`--writers-out`）。`out_R.json` には集計だけが入る。
   - 自己検査（a = ∞ で 0・長い記録の全体で較正の g を相対誤差 1e-9 以下で再現）はコードの中の assert で、外れると止まる。止まったら直さずに止まり、ログを残して研究者に報告する。
   - `out_R.json` の `bag_sha256` が `experiments/20261130-per-person-power-stage1/results/summary.json` の `plans.R.bag_sha256` と一致することを確かめる。
3. 分ける:
   ```
   python3 -I -X utf8 classify.py ../../../experiments/20261130-per-person-power-stage1/results/summary.json s-attain.tex out_P.json out_R.json
   ```
   標準出力（土台ごとの「検出力の不足」と「得られる得がほぼ無い」のセルの一覧）を `attainable-gain/classify-out.txt` に保存する。
4. tasklist の「土台 R を回す」に印を付け、結果の数を 1 行書く。
5. コミット（明示的に並べる・`git add -A` や `git add <dir>` は使わない）:
   `out_R.json`・`s-attain.tex`・`classify-out.txt`・`tasklist.md`。`run_R.log` は .gitignore に当たる（コミットしない）。
6. push して止まる。報告は「自己検査の結果・袋の SHA-256 の一致・classify の出力・コミットの番号」だけ。

## してはいけないこと

- 原稿（`papers/`）・計画（plan.md）・コード（attain.py・classify.py）を書き換えない。計画の規則や閾値を結果を見て変えない。
- 書き手ごとの R の値・袋の中身を repo に入れない。外部の LLM（Codex を含む）に送らない。
- 凍結した条件の本文とコードを書き換えない。取り置きを開けない。O1 のデータを使わない。
- 応答・報告は日本語。★ や ⚠️ を多用しない。
