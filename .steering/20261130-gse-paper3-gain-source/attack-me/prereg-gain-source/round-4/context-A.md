# context-A（prereg-gain-source round 4・stage prereg）

## 対象物

得の出どころを確かめる 2 つの計算の条件（事前登録の下書き・凍結の前）。commit b4bda001（第 4 版）（枝 exp/gse-per-person-gain-source）。コードと計算はまだ無い。第 1〜3 版からの変更は round 1〜3 の査読を受けたもの。この条件は、論文 3（per-person-learning）の本文の主張「同じ構造の比べの得の大半は、その比べの産物」（貢献 (1)・考察の第 1 文）を確かめるために書かれた。F は実データ（CoAuthor）で頻度へ傾けた共有 hmm3 を作り、S は前の試験（第 2 の null）の保存された合成の出力を読み直し、セッションごとの違いを入れた新しい合成を作る。

## 読んでよいファイルの一覧（これだけ）

| ファイル | 印 | 役割 |
|---|---|---|
| /Users/johnd/GSE-prototype-gain-source/experiments/20261130-gain-source/conditions.md | 本体 | 対象物 |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261130-gain-source/SEED | 固定の根拠 | 乱数の種 |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261104-timeseries-tau-extend/conditions.md | 固定の根拠 | 主の解析の条件（τ の格子・選び・評価） |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261104-timeseries-tau-extend/scripts/ml.py | 固定の根拠 | 読み込んで使う当てはめ・選び・評価の部品 |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261104-timeseries-tau-extend/scripts/hmm2.py | 固定の根拠 | HMM の当てはめ（K = 1 を使う） |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261104-timeseries-tau-extend/scripts/data.py | 固定の根拠 | データの読み込みと単位の分け方 |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261130-gain-source/scripts/pins.json | 固定の根拠 | 保存済みの複製 35 本の SHA-256 |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261110-per-person-sensitivity/scripts/synth.py | 固定の根拠 | 合成の生成（draw_D・writer_model・build） |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261110-per-person-sensitivity/scripts/run_synth.py | 固定の根拠 | 合成の当てはめの手順（run_rep） |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261113-null-from-shared/results/calibration.json | 固定の根拠 | λ の較正 |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261113-null-from-shared/conditions.md | 固定の根拠 | 第 2 の null の条件（R3 の入力の作り） |
| /Users/johnd/GSE-prototype-gain-source/experiments/20261113-null-from-shared/notes.md | 固定の根拠 | 第 2 の null の結果（集計値） |
| /Users/johnd/GSE-prototype-paper3/papers/per-person-learning/manuscript/main.tex | 文脈 | 論文 3 の本文（commit 9fd7d9ad。確かめたい主張は 52 行の貢献 (1)・361 行の考察の第 1 文・326〜335 行の節 4.5・4.6） |
| /Users/johnd/GSE-prototype-paper3/papers/per-person-learning/manuscript/supplement.tex | 文脈 | 論文 3 の補足（S10 第 2 の null・S12 並べ替え・S13 平滑なし） |

## 測った値

- 対象物の conditions.md は 第 4 版。tau-extend の conditions.md 101 行・第 2 の null の conditions.md 133 行・notes.md 57 行。
- 計算の見積もり（対象物の D6）: HP Z2 で新しい合成 40 本が約 6 時間、F は数十分。

## 規程

事前登録は repo への commit で凍結する内部の登録で、登録所の書式の規程は無い。論文 3 の投稿先の規程は今回の対象ではない。
