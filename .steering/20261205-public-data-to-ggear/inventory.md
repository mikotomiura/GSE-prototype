# `~/gse-public-data` の一覧（2026-12-05・Mac）

- 大きさは Mac の `du -sh`。合わせて約 17 GB（venv を除くと約 14.9 GB・14,778 ファイル）。
- 出どころと条件は repo の記録から写した。各行の根拠のパスは、枝を書いていない限り `origin/main`。
- 枝の略: findings = `origin/docs/public-data-findings-paper`、paper2 = `origin/docs/gse-paper2-stall-shape`、s1 = `origin/feature/s1-v050`。
- データの中身は開いていない。

## A. 元のデータ

| 名前・大きさ | 出どころ | 条件 | 取り直せるか | 使う実験 |
|---|---|---|---|---|
| `assistments` 155M | ASSISTments 2009-2010 skill builder。Google ドライブの id `0B2X0QD6q79ZJUFU1cjYtdGhVNjg`（`raw/orig.bin`）と `1NNXHFRxcArrU0ZJSb9BIL56vmUt5FhlE`（`raw/skill_builder_corrected.csv`）。`experiments/20261127-assistments-matched-negatives/conditions.md:7`（findings） | 2009 版の利用条件の文は記録に無い | 元: 取り直せる。`work-*`: 同じ実験の `run*.sh` で作り直せる（DKVMN の重みの学習は遅い） | `experiments/20261127-assistments-matched-negatives/` |
| `assistments2017` 523M | ASSISTments 2017 の競技のデータ。申し込みで得た。`SHA256SUMS` あり。`.steering/20261105-public-data-findings-paper/decisions.md:584-588`（findings・判断 70） | ASSISTments TestBed の Terms of Use for Data: 学生を特定しない・第三者に渡さない・商用に使わない。行ごとのデータを外部の LLM（Codex を含む）に送らない（同 :588） | 公開の取り直しは無い（申し込みが要る）。研究者の機械の間で写す | `experiments/20261130-kt-permutation-null/`・findings |
| `coauthor` 48M | CoAuthor v1.0（https://coauthor.stanford.edu・Google ドライブ経由）。`experiments/20261031-coauthor-pre-request-signal/conditions.md:15` | データの利用許諾の文は無い。再配布しない（`.steering/20261031-gse-public-data-fit-ai-request/decisions.md:11`） | 取り直せる | 同じ実験・landscape |
| `cs1` 3.8G | Harvard Dataverse。2019 年版 doi:10.7910/DVN/6BPCXN、2021 年版 doi:10.7910/DVN/BVOF7S。SHA-256 は `.steering/20261104-cs1-landscape/data.md` | 著者の承諾（2026-11-04）。守ること: `keystrokes.csv` だけ・集計だけを出す・再配布しない・外部の LLM に見せない（`.steering/20261104-cs1-landscape/decisions.md`） | 元: 同じ API で取り直せる（`run.sh` が SHA-256 で止める）。派生（`work*`）: 作り直せる。holdout の json は分け方が再現しないかもしれないので写す | `experiments/20261104-cs1-landscape/`・`experiments/20261107-stall-shape-multiverse/`（paper2） |
| `dux` 304M | Zenodo 7778612。`experiments/20261102-stall-decomposition/extend/conditions.md:17` | CC BY 4.0 | 取り直せる | `experiments/20261102-stall-decomposition/` |
| `klicke` 1.7G | KLiCKe（GitHub `terryyutian/KLiCKe-Corpus` の README から Google ドライブ、id `120FkdzVlVBsyYQdvwLhlcLToTDRDStb_`）。`experiments/20261101-klicke-early-stall-trigger/data.md:3-8` | 自由に使ってよいが、研究で使うなら出典を書く（Inputlog の頁） | 元: 取り直せる。`work/`: `run.sh` で作り直せる（`gse-replay` が要る）。`bin/gse-replay` は macOS 用なので写さない | klicke・landscape・`experiments/20261202-mirror-desk/`（s1） |
| `swell` 378M | SWELL-KW、DANS doi:10.17026/dans-x55-69zp。`extend/conditions.md:23` | CC BY-NC-SA 4.0 | 取り直せる | `experiments/20261102-stall-decomposition/extend/` |
| `dkvmn` 61M | git clone `jennyzhang0215/DKVMN`、コミット `96c2834a…` | 許諾の表示なし。GSE の repo にコードを写さない | clone で取り直せる | assistments-matched-negatives |
| `mozannar` 10M | git clone `microsoft/coderec_programming_states`、コミット `f24f92e3…` | MIT | clone で取り直せる | `experiments/20261127-mozannar-matched-negatives/` |
| `tutortrace` 225M | git clone `divadbaroon/TutorTrace_dataset_and_benchmark`、枝 `uist`、コミット `894ccf53…` | 許諾は未確認（datasheet が "[TO CONFIRM: license]"）。著者の返事まで値を出さない | clone で取り直せる | `experiments/20261127-tutortrace-matched-negatives/` |

## B. 途中の生成物

| 名前・大きさ | 元と作り方 | 注意 |
|---|---|---|
| `extend` 28M | dux・swell から `experiments/20261102-stall-decomposition/` | `holdout.json` は写す |
| `landscape` 292M | coauthor・cs1・klicke から `experiments/20261102-public-data-landscape/` など | どの script がどのファイルを書いたかは追っていない |
| `transfer_coauthor_ml` 186M | 2026-11-04 に HP Z2 へ送った束（元のデータを含まない）。`.steering/20261104-gse-coauthor-ml-improve/decisions.md:112` | 送り方の前例 |
| `kt` 5.3G | assistments・assistments2017 から pyKT 0.0.38 の前処理と重み。`experiments/20261130-kt-permutation-null/`（seed 20261127） | 学習は遅いので写す |
| `paper2_work` 889M | cs1 から `experiments/20261107-stall-shape-multiverse/` の `prep.py` 以降（paper2） | |
| `mirror-desk` 118M | klicke・cs1 の `work` から `experiments/20261202-mirror-desk/run.sh`（s1） | |

## C. venv（写さない・Windows で作り直す）

| 名前 | Python | 版の固定 |
|---|---|---|
| `venv-dkvmn` | 3.11 | 固定の一覧は無い（DKVMN の要求から作る） |
| `venv-findings1` | 3.14 | `experiments/20261105-findings-paper1-prefreeze/` の `requirements-confirm.txt`。`OMP_NUM_THREADS=1` |
| `venv-kt` | 3.11 | `kt/requirements-venv-kt.txt`。pyKT の `datasets/data_loader.py` の 1 行を CPU 用に直している |
| `venv-mozannar` | 3.9 | `experiments/20261127-mozannar-matched-negatives/conditions.md:8` |
| `venv-paper2` | 3.14 | `experiments/20261107-stall-shape-multiverse/env.md` |
| `venv-tutortrace` | 3.14 | `experiments/20261127-assistments-matched-negatives/conditions.md:8` |

## 再現について
- これまでの数は Mac（macOS・arm64）で出した。Windows で回し直すと値が少しずれうる。過去の結果は Mac で出したことを残し、これからの計算は G-GEAR の環境（lockfile・seed）を記録の基準にする。
