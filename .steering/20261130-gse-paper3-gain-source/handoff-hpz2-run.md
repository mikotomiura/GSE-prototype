# HP Z2 での作業: 得の大きさを 2 つの見方で並べる計算（第 6 版）の本計算

> 作成: 2026-11-30（Mac のセッション）。一次は `experiments/20261130-gain-source/conditions.md`（第 6 版・凍結・D2・D6・D7）と `decisions.md`（判断 7・8）。この手順は回すだけで、コードと条件は直さない。赤・例外が出たらそこで止めて、出力をそのまま研究者に返す。

## 入口の文（HP Z2 の Claude Code に）

```
GSE-prototype の枝 exp/gse-per-person-gain-source の .steering/20261130-gse-paper3-gain-source/handoff-hpz2-run.md を読んで、その手順だけを行って。
```

## 前提

- 機械は第 2 の null（`experiments/20261113-null-from-shared`）と tau-extend の本計算を回した HP Z2・git-bash。Python 3.11.9・numpy 2.4.4（保存済みの W と tau-extend の書き手ごとの値を作った版。`run.sh` が版を照らし、違えば止まる）。`JOBS = 16`。
- Mac の門（selftest 15 本）と変異 n1〜n12 は Mac で今のコードを回して通し、`results/selftest.json`・`results/mutations/` にコミットした。`run.sh` は最初にそれが今のコードのハッシュで通っていることを照らす（HP Z2 では門を回さない）。
- 入力（`$DATA_DIR` の既定は `$HOME/gse-public-data`。どれも repo の外・開かない）:
  - CoAuthor の観測 `$DATA_DIR/landscape/coauthor_work_obs/`（tau-extend の manifest で照らす）
  - manifest `$DATA_DIR/transfer_coauthor_ml/input_manifest.json`（SHA-256 e0163f1b48e94273a9d2e30fe6e6c76de642eae82311a6ca7c125896a3d74406）
  - 第 2 の null の m0 `$DATA_DIR/landscape/null_from_shared_m0.npz`（SHA-256 a4fbe2d6ca127547c451e2887ea271d3f48277b3cf51990a1cd6d3eb14761fb4・α = 0.03 の鍵を使う）
  - tau-extend の書き手ごとの値 `$DATA_DIR/landscape/timeseries_tau_extend_writer_values.coauthor.json`（P-REPRO と P-G3 で照らす）
- 出るもの: repo の `results/` に集計だけ（`repro_w.json`・`plan.json`・`replicates/`〔合成の値〕・`f_status.json`・`summary.json`・`tables.md`・`readings.json`・`provenance.json`）。F の書き手ごとの実データの値は `$DATA_DIR/landscape/gain_source_writer_values.json`（repo の外）にだけ書かれる。
- 時間の見込み: P-REPRO-W 1 本と P・I の 40 本で約 6 時間（第 2 の null の実測 約 530 秒 / 本）、F が 1 時間前後（共有 hmm3 の当て直し 18 本と傾け）。最初の新しい複製の時間 × 40 が 24 時間を超えれば、駆動が自分で種 0〜4 に削る（D2）。

## 手順

1. 枝を取り出す（worktree が無ければ作る）:
   ```bash
   cd <GSE-prototype の本線のチェックアウト> && git fetch origin
   git worktree add ~/GSE-prototype-gain-source exp/gse-per-person-gain-source   # 既にあれば cd して git pull --ff-only
   cd ~/GSE-prototype-gain-source && git config core.autocrlf false && git status --short   # 何も出ないこと
   git log --oneline -1   # 「Mac の門と変異の結果」の commit（判断 8 の後）であること
   cd experiments/20261130-gain-source
   PY=<Python 3.11.9 のパス>
   "$PY" -I -X utf8 -c "import sys, numpy; print(sys.version.split()[0], numpy.__version__)"   # 3.11.9 2.4.4
   ```
2. 入力を照らす（3 つとも一致し、tau-extend の書き手ごとの値があること。違えば止める）:
   ```bash
   D=$HOME/gse-public-data
   sha256sum $D/transfer_coauthor_ml/input_manifest.json $D/landscape/null_from_shared_m0.npz
   # e0163f1b48e94273a9d2e30fe6e6c76de642eae82311a6ca7c125896a3d74406  input_manifest.json
   # a4fbe2d6ca127547c451e2887ea271d3f48277b3cf51990a1cd6d3eb14761fb4  null_from_shared_m0.npz
   ls -la $D/landscape/timeseries_tau_extend_writer_values.coauthor.json
   ```
3. 本計算（1 本で全部・途中から再開できる）:
   ```bash
   PYTHON="$PY" JOBS=16 INPUT_MANIFEST=$D/transfer_coauthor_ml/input_manifest.json \
   bash run.sh 2>&1 | tee ../../../gain-source-run.log
   ```
   最後が「済んだ: <run_id>」であること。途中の表示は複製の番号と秒だけで、値は出ない。
   - 「P-REPRO-W が外れた: S を止める（F は回す）」と出ても止めずに最後まで回す（D7）。終わったら `results/repro_w.json` の `leaves`・`mismatched`・`max_abs_diff` を研究者に返す。
   - 「F が門で止まった」と出ても最後まで回す。終わったら `results/f_status.json` の `stopped` と `P-REPRO`・`P-G3`・`P-TILTRUN` の中身を返す（GF の値は書かれていない）。
   - 終了コード 6（「種 0〜4 に削っても 24 時間を超える」）で止まったら、`results/plan.json` の `first_rep_seconds` を研究者に返す。
   - 「複製で例外: S を止める」と出たら最後まで回し、`results/plan.json` の `failed` を返す。例外が環境（メモリ・中断）によると研究者が判断したときだけ、同じ種で 1 回だけ回し直す（`run.sh` をもう一度。済んだ複製は使い回す）。
   - 中断したら同じ命令をもう一度回す（複製・`repro_w.json`・`f_status.json` は種とコードのハッシュを照らして使う）。
   - 他の所で止まったら、出力の最後の 30 行をそのまま返す。
   - 最後に「texcount が無い」と出たら、`readings.json` は Mac のセッションが作る（`summary.json` だけを読む）。そのままコミットへ進む。
4. コミットして push（集計値だけ。log は入れない）:
   ```bash
   cd ~/GSE-prototype-gain-source && git branch --show-current   # exp/gse-per-person-gain-source
   git status --short   # experiments/20261130-gain-source/results/ の下だけが変わっていること
   git add experiments/20261130-gain-source/results
   git commit -m "docs(experiments): 得の大きさを並べる計算の本計算を HP Z2 で回した（D7） [skip ci]"
   git pull --rebase && git push
   ```
   push の後、commit の番号と `results/provenance.json` の `run_id`・`git_head`・`git_dirty_paths`、`results/plan.json` の `seeds` と `first_rep_seconds` を研究者に返す。

## してはいけないこと

- コードと条件を直さない。許容（P-REPRO 相対 1e-9・P-REPRO-W 1e-12・P-G3 1e-12）を変えない。
- 出た値（`summary.json`・`readings.json`・`tables.md`・`replicates/`）を開いて読まない・解釈しない。notes・論文の文は Mac のセッションが書く。削りの判断は駆動が時間だけで行う。
- 書き手ごとの実データの値（`gain_source_writer_values.json`・tau-extend の書き手ごとの値）と m0 を開かない・repo に入れない・外部の LLM に送らない。
