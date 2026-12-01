# 次のセッション: 段 1 の本計算（凍結の後）

> 作成: 2026-11-30（G-GEAR のセッション）。枝 `docs/per-person-power-survey`。worktree は G-GEAR なら `C:\wt\per-person-power-survey`、Mac / HP Z2 なら新しく作る。
> 前の引き継ぎ: `next-session-per-person-power-stage1-freeze.md`（手順 1〜3 は済んだ。attack-me は round 2 で minor・研究者の承認で round 3 を回さずに凍結した）。
> 凍結: conditions.md は凍結のコミット 0ed30750（2026-11-30T04:41:29Z に origin へ push）で固定した。以後、条件を変えるときは末尾に追記を書き、別の版として扱う。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-stage1-main-run.md を読んで、<G-GEAR / Mac> の手順を行って。
```

## 並行の割り当て（判断の番号が衝突しないように）

- G-GEAR のセッション（土台 P）: 判断 11〜20。
- Mac か HP Z2 のセッション（土台 R・λ の目安）: 判断 21〜30。Mac のセッションは結果の JSON（集計だけ）と、その機械の判断だけをコミットする。notes の読み（D8）は G-GEAR のセッションが両方の結果を受け取ってから書く。
- 着手のときと push の前に `git fetch` して、相手の進み具合と番号を確かめる。

## G-GEAR（土台 P）

1. `cd experiments/20261130-per-person-power-stage1` で、`JOBS=16 PYTHON=python bash run.sh calibrate-p` → `results/p/calibration.json`（λ・g_cal・格子・区間・実効の散らばり。集計だけ）。較正が ±10% に入らなければ止めて研究者に聞く（D3・逸脱）。
2. `bash run.sh pnull` → `results/p/null_gate.json`。落ちたら止めて研究者に聞く（D7）。
3. `bash run.sh plan-p` → 最初の 1 本（主の陰性対照の種 0）の時間で見積もりと削りが決まる（`results/p/plan.json`）。見積もりと時間だけを見て、複製の値は見ない（D7）。
   - 見積もりは約 147 本 × 35〜40 分 ≒ 85〜100 時間。何日もかかるので、セッションを閉じても止まらない起動にする（研究者に `! nohup bash run.sh plan-p > results/p/run.log 2>&1 &` のように頼むか、Windows のタスクとして起動）。再開は同じコマンドでよい（plan.json を引き継ぐ・D7）。
   - 2026-11-30 の実際: 16:19 に Windows のタスク `GSE-stage1-plan-p` で起動した（包みは `C:\wt\run-plan-p.sh`・ログは `results/p/run.log`）。1 本目は 3,520 秒で、見積もりは 157 時間・削り 0 段（判断 11・12）。終わりの目安は 2026-12-07 前後。止まっていたら `schtasks /run /tn GSE-stage1-plan-p` で再開する。
4. 回し終えたら `bash run.sh report`（R の結果がまだなら `--partial` は使わず、R を待つ）。

## Mac か HP Z2（土台 R・λ の目安）

> 2026-12-01 の追記（判断 21）: Mac は anchor・calibrate-r・rnull まで済んだが、plan-r の 1 本目が 6,846 秒で、削りを全部当てても見積もりが 247.2 時間（予算 240）になり止まった。研究者の判断で、土台 R は **HP Z2 で袋から回し直す**（下の 1〜4 を HP Z2 で全部・JOBS は HP Z2 の論理コア数）。Mac の `results/anchor.json` はそのまま使い、anchor は回し直さない。Mac の較正と止まった plan.json は写さない。HP Z2 には `~/gse-public-data/coauthor/raw/`（アーカイブとメタデータ 2 本）と `~/gse-public-data/landscape/holdout.json` を置き、run.sh の SHA-256 の照らしを通すこと。袋の中身の SHA-256（bag_info の sha256・ファイル自体のハッシュではない）が b063b74a… でなければ止める。plan-r は何日もかかるので切り離して起動する。HP Z2 でも予算を超えたら研究者に聞く。

1. 袋は前の Mac のセッション（ea2f3856）で `~/gse-public-data/landscape/stage1/bag.pkl` に作った（SHA-256 b063b74a…・`results/bag_info.json`）。無いときだけ `DATA_DIR=~/gse-public-data bash run.sh rbag` で作り直す（base_r.py は変わっていないので同じ SHA-256 になるはず。違えば止める）。
2. `bash run.sh anchor` → `results/anchor.json`（書き手の間の標準偏差だけ）。
3. `bash run.sh calibrate-r` → `bash run.sh rnull`（落ちたら R を外して研究者に聞く・D8 の最後の節）→ `bash run.sh plan-r`。
4. repo に入れるのは `results/anchor.json`・`results/rnull_gate.json`・provenance と、R の複製の集計だけ（R の出力の本体は `~/gse-public-data/landscape/stage1/r` に残す）。

## 終わり方（G-GEAR）

- `bash run.sh report` → `results/summary.json`。notes.md に読みを D8 の形で書く（文の型・境い目・印・同じ順位の較正の副の読み・λ の目安の印は手で）。
- `/finish-task`（code-reviewer・security-checker・`/cross-review` はコードと条件の diff だけ）。PR は `exp/gse-per-person-weight-eye` へ（判断 3）。

## してはいけないこと

- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を、外部の LLM（Codex を含む）に送らない。
- 書き手の名や ID を notes・コミット・報告に出さない。
- 取り置きを開けない（判断 8）。O1 のデータを使わない。論文 3・重みを見る目・sens・D・tau-extend・キットを書き換えない。
- 凍結した条件の本文を書き換えない（変えるなら末尾に追記・別の版）。予算で止まった plan を主の解析として報告しない。
- `git add -A` や `git add <dir>` を使わない。`references.md` の番号を付け替えない。
- 応答・報告・AskUserQuestion の引数は日本語で書く。★ や ⚠️ を多用しない。
- サブエージェントには model を明示し、入れ子を禁じ、範囲・禁止事項・締切を書く。
