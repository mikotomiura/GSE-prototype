# context-A（査読者と監査役の両方に渡す）

## 対象物

- stage: prereg（事前登録の下書き・凍結の前）。対象物は commit 5d78f43b の時点のもの（round 1 の指摘を直した版。直したところは conditions.md の末尾の節「attack-me round 1 の後の変更」）。
- 対象物: `C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/conditions.md`（全体・381 行・30,023 字）。固定の根拠は、同じディレクトリの `SEED`・`run.sh`・`scripts/*.py`（14 本）。
- 位置づけ: 合成の個人差（差を仕込んだ書き手）で、2 つの既存の物差し（並べ替えによる「見分け」の検定 E1 と、人ごとのモデルの「予測の得」）の検出率と偽陽性率を、記録の長さ × 差の大きさ × 差の種類ごとに測る、シミュレーションによる検出力の研究。本計算の複製はまだ 1 本も回していない。門（V1）の selftest と変異だけを回した（値は conditions.md の末尾に開示）。取り置きの人数の数え（D9）と土台 R の袋の照らし（P-RBAG）は済んだ（`results/holdout_count.json`・`results/bag_info.json`）。
- 2 つの物差しのコード（E1 の `eye.py`、予測の tau-extend・sens・D のスクリプト、記号化のキット）は、先行の事前登録で凍結したもので、この研究では変えずに SHA-256 で固定して読み込む（D5）。それらの物差しの設計そのものの穴は、この研究の読みを変えるときだけ挙げる。
- 投稿先: 未定（論文の形にするかは結果の後に決める）。投稿規程は無いので、評価表 e は「投稿先未定」として点を付けない。

## 読んでよいファイルの一覧（これだけ）

対象物と固定の根拠:
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/conditions.md
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/SEED
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/run.sh
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/pinned7.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/base_p.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/base_r.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/transform.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/writers.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/oracle.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/rep.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/summarize.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/run_plan.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/count_holdout.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/selftest.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/check_mutations.py
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/scripts/anchor.py

門と数えの結果（集計だけ・ID は無い）:
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/results/selftest.json
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/results/selftest_quick.json
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/results/mutations/mutations.json
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/results/holdout_count.json
- C:/wt/per-person-power-survey/experiments/20261130-per-person-power-stage1/results/bag_info.json

固定して読み込む 2 つの物差しと記号化（D5 の表・変えない）:
- C:/wt/per-person-power-survey/experiments/20261126-per-person-weight-eye-v2/scripts/eye.py
- C:/wt/per-person-power-survey/experiments/20261126-per-person-weight-eye-v2/conditions.md   （E1 の作りと検出の規則の出どころ）
- C:/wt/per-person-power-survey/experiments/20261104-timeseries-tau-extend/scripts/hmm2.py
- C:/wt/per-person-power-survey/experiments/20261104-timeseries-tau-extend/scripts/data.py
- C:/wt/per-person-power-survey/experiments/20261104-timeseries-tau-extend/scripts/ml.py
- C:/wt/per-person-power-survey/experiments/20261104-timeseries-tau-extend/scripts/hmm_b.py
- C:/wt/per-person-power-survey/experiments/20261110-per-person-sensitivity/scripts/pinned.py
- C:/wt/per-person-power-survey/experiments/20261110-per-person-sensitivity/scripts/analysis.py
- C:/wt/per-person-power-survey/experiments/20261110-per-person-sensitivity/scripts/run_synth.py
- C:/wt/per-person-power-survey/experiments/20261110-per-person-sensitivity/scripts/synth.py
- C:/wt/per-person-power-survey/experiments/20261110-per-person-sensitivity/conditions.md   （予測の物差しの合成の感度の先行の条件）
- C:/wt/per-person-power-survey/experiments/20261112-sensitivity-ten-seeds/scripts/ten.py
- C:/wt/per-person-power-survey/experiments/20261112-sensitivity-ten-seeds/scripts/pinned5.py
- C:/wt/per-person-power-survey/experiments/20261112-sensitivity-ten-seeds/conditions.md   （予測の検出の規則 U・L80 の出どころ）
- C:/wt/per-person-power-survey/papers/per-person-learning/kit/symbols/symbolizer.py
- C:/wt/per-person-power-survey/papers/per-person-learning/kit/symbols/constants.json
- C:/wt/per-person-power-survey/papers/per-person-learning/kit/symbols/adapters/coauthor.py
- C:/wt/per-person-power-survey/papers/per-person-learning/kit/symbols/adapters/categories.py
- C:/wt/per-person-power-survey/papers/per-person-learning/manuscript/supplement.tex   （予測の物差しを使った公開済みの論文の補足。記録の形〔パネル 17 人 × 115 セッション〕と「Synthetic check」の出どころ）

入れていないもの: 実データ（CoAuthor のセッション・袋・取り置きの一覧）、キットのハッシュの表（セッション ID を含む）、作業記録と設計文書。

## 測った値

- conditions.md: 381 行・30,023 字（wc -m）。scripts/*.py 14 本と run.sh で 2,156 行。
- 複製の表（D6）の合計は 369 本（届かない段は回さないので減りうる）。
- 開示の値は conditions.md の末尾の 2 節（「条件を書く前に計算した値」「条件の後の変更」の最後の項）。
- 記録の注: `results/` の selftest と変異の JSON は round 1 の前のコードで回した記録のまま（round 1 の後のコードでは quick の selftest だけを回し、緑だった）。凍結するコードで全部を回し直してから凍結する（conditions.md V1 の最後の項）。

## 投稿規程

投稿先未定。規程の抜粋は無い（評価表 e は点を付けない）。
