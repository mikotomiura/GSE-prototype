# 次のセッション（Mac）: 段 1 の取り置きの人数を数え、土台 R の袋を作る

> 作成: 2026-11-30（G-GEAR のセッション）。枝 `docs/per-person-power-survey`。
> 対になる引き継ぎ: `next-session-per-person-power-stage1-freeze.md`（G-GEAR 側で attack-me と凍結を行う。この Mac の作業はそれと並べて行ってよい。同じ手順 3 をこちらに切り出した）。
> 機械: Mac（実データ `~/gse-public-data` がある機械）。HP Z2 でも同じ手順で回せる。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-stage1-mac-holdout-rbag.md を読んで、その手順を行って。
```

## なぜ Mac か

- G-GEAR には公開データ（CoAuthor の zip・メタデータ・取り置きの一覧 `landscape/holdout.json`）が無く、`run.sh` の `need_data` で止まる。
- 数えのコード（`scripts/count_holdout.py`）と袋のコード（`scripts/base_r.py`）は、条件（9a26604d）の後に d35d0a36 でコミット済み。D9 の「条件をコミットした後に数える」は満たしている。

## 手順

### 0. 準備

- worktree を作る（Mac の本体の作業ツリーには別の枝の未コミット作業があるかもしれないので、触らない）:
  ```
  git fetch origin
  git worktree add ~/wt/per-person-power-survey origin/docs/per-person-power-survey -b docs/per-person-power-survey
  ```
  既に同名の枝が Mac にあれば、`git -C ~/wt/per-person-power-survey pull --ff-only` で 36795b1d 以降に揃える。
- `experiments/20261130-per-person-power-stage1/` に入り、`cat SEED` が `2026113001` であること、`python3 -c "import numpy"` が通ることを確かめる。
- データの置き場: `DATA_DIR`（既定 `~/gse-public-data`）に `coauthor/raw/coauthor.zip`・`coauthor/raw/metadata_creative.csv`・`coauthor/raw/metadata_argumentative.csv`・`landscape/holdout.json` があること。SHA-256 は `run.sh` の `need_data` が landscape と同じ値で照らす（違えば止まる。止まったら値を直さず、研究者に知らせる）。
- `run.sh` は冒頭で `pinned7` を読み、論文 3・重みを見る目・sens・D・tau-extend・キットの SHA-256 を照らす。外れたら止まる。外れたファイルを書き換えず、どのファイルが外れたか（パスだけ）を報告する。

### 1. 取り置きの人数（D9）

```
bash run.sh count-holdout
```

- 出力: 標準出力の JSON 1 行と `results/holdout_count.json`（`holdout_writers`・`writers_ge_20_sessions`・`holdout_sha256`・`code_sha256`）。
- 確かめること: JSON のキーがこの 4 つだけで、ID・書き手ごとの数・分布が入っていないこと。`holdout_sha256` が landscape の記録の値と一致すること（landscape の `make_holdout.py` と同じ作り）。`code_sha256` が d35d0a36 の `count_holdout.py` の SHA-256 と一致すること。
- この人数で、確認の段の作りを決める（D9 の最後）。決めるのはこの Mac のセッションではない（下の「分担」）。

### 2. 土台 R の袋（D1・P-RBAG）

```
bash run.sh rbag
```

- 袋は repo の外（`~/gse-public-data/landscape/stage1/bag.pkl`）。`base_r.py` は袋の出力先が repo の中なら止まる。
- `results/bag_info.json` に件数（875 の見込み）・袋の SHA-256・セッション ID の並びの SHA-256・P-RBAG の真偽が入る。
- 止まる場合とその読み:
  - 「袋の照らしが外れた: メタデータに無いセッション…・取り置きの書き手のセッション…」→ 取り置きの書き手が袋に入っている。条件の D0 で止める決まり。直さずに研究者に知らせる。
  - P-RBAG が偽（キットの記号が表の `sha256_symbols` と 1 件でも違う）→ 同じく止めて知らせる。
- 回した時間を測っておく（R の較正と本計算の見積もりに使う）。

### 3. コミットと push

- コミットするのは `experiments/20261130-per-person-power-stage1/results/holdout_count.json` と `results/bag_info.json` の 2 つだけ。ファイルを名指しで `git add` する（`git add -A`・`git add <dir>` は使わない）。袋の `.pkl` は repo の外なので入らない（`git status` で確かめる）。
- コミットの前に、2 つの JSON を開いて ID や書き手ごとの値が無いことを目で確かめる。CR が混ざっていないことも確かめる（Mac なら通常は問題ない）。
- メッセージの例: `docs(experiment): 段 1 の取り置きの人数（D9）と土台 R の袋の照らし（P-RBAG）` ＋ `Refs: .steering/20261130-per-person-power-stage1/`。書き手の名や ID を書かない。
- push の前に `git pull --rebase`（G-GEAR が attack-me で conditions.md などを並行して直している）。触るファイルが違うので衝突しない見込み。衝突したら相手の変更を消さずに止めて知らせる。
- PR は出さない（G-GEAR 側の凍結と本計算の後に、`/finish-task` で `exp/gse-per-person-weight-eye` へまとめて出す）。

## 分担（並行のための決め）

- この Mac のセッションは `conditions.md`・`decisions.md`・`tasklist.md` を書き換えない（G-GEAR の attack-me が直しているので、番号と本文の衝突を避ける）。
- 結果は人数と真偽だけを報告に書く。確認の段の作りの条件の追記と、tasklist の更新は、G-GEAR の凍結のセッション（判断の番号は 8 から）で行う。
- R の較正（`calibrate-r`）・帰無の門（`rnull`）・本計算（`plan-r`）は、凍結の後。このセッションでは回さない。

## 報告に書くこと

- `holdout_writers` と `writers_ge_20_sessions` の 2 つの数（ID は出さない）。
- `holdout_sha256` が landscape と一致したか。
- 袋の件数・P-RBAG の真偽・袋を作るのにかかった時間。
- コミットの hash と push の結果。

## してはいけないこと

- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を、外部の LLM（Codex を含む）に送らない。
- 書き手の名や ID を、報告・コミット・ファイルに出さない。取り置きの一覧を印字しない。
- 袋や取り置きの中身を合成の段（selftest・較正）に持ち込まない。O1 のデータを使わない。
- 凍結の前に、本計算の複製を回さない。2 つの物差しの値（E1 の p・予測の主の量）を見ない。
- 論文 3・重みを見る目・sens・D・tau-extend・キット・`scripts/` を書き換えない（SHA-256 が外れたら止めて知らせる）。
- `git add -A` や `git add <dir>` を使わない。`references.md` を触らない。
- 応答・報告・AskUserQuestion の引数は日本語で書く。★ や ⚠️ を多用しない。
- サブエージェントを使うなら model を明示し、入れ子を禁じ、範囲・禁止事項・締切を書く。
