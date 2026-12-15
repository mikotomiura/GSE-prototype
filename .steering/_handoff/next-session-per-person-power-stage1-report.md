# 次のセッション: 段 1 の report と notes（plan-r が終わった後）

> 作成: 2026-12-10（G-GEAR のセッション・判断 23 を取り込んで直した）。枝 `docs/per-person-power-survey`。
> 前の引き継ぎ: `next-session-per-person-power-stage1-main-run.md`（P は判断 11〜13 で終わった・R は判断 21〜23 で HP Z2 が plan-r-v2 を回している）。
> 条件: `experiments/20261130-per-person-power-stage1/conditions.md`（凍結 0ed30750・末尾に「条件の追記 1（版 2）」= R の予算の上限と削りを外した・判断 23）。読みの形は D8（「## D8 読みの形」の節・版 2 でも変わらない）。

## 入口の文

HP Z2（plan-r が終わったら・先に行う）:

```
.steering/_handoff/next-session-per-person-power-stage1-report.md を読んで、HP Z2 の手順（plan-r-v2 の確かめと report）を行って。判断は 24〜30 を使う。
```

G-GEAR（HP Z2 が summary.json を push した後）:

```
.steering/_handoff/next-session-per-person-power-stage1-report.md を読んで、G-GEAR の手順（notes・/finish-task・PR）を行って。判断は 14〜20 を使う。
```

## いまの状態（2026-12-10）

- 土台 P: plan-p は 147 本すべて終わった（167.8 時間・削り 0 段・欠け 0・判断 13）。`results/p/plan.json`・`results/p/replicates/`（合成だけ）・provenance は repo にある。
- 土台 R: HP Z2 で plan-r を 2026-12-03 13:25 に起動（判断 22）。重い水準のせいで版 1 の予算では 12/13 ごろに止まる見込みになり、2026-12-09 に条件の追記 1（版 2）で予算の上限と削りを外し、`bash run.sh plan-r-v2` で 112 本を引き継いで再開した（判断 23）。210 本を最後まで回し、終わりの目安は 2026-12-16 前後。見張りのタスク `GSE-stage1-plan-r-watch`・包み `C:\Users\SDS02\run-plan-r.sh`（repo の外）。出力の本体は HP Z2 の `~/gse-public-data/landscape/stage1/r/`（repo の外）。
- Mac の止まった plan-r（stopped = budget・判断 21）は使わない。

## HP Z2（判断 24〜30）

report は HP Z2 で回す。R の複製は HP Z2 にしかなく（repo の外）、P の複製は repo にあるので、R の出力を機械の外へ動かさずに済む。

1. `git fetch` して `git pull --ff-only`（P の結果 2e9e3d55 以降を取り込む）。判断の番号の進み具合を確かめる。
2. plan-r-v2 の終わりを確かめる: `~/gse-public-data/landscape/stage1/r/run.log` の末尾に `rc=0`、`plan.json` の `stopped` が無い・`budget_hours` が 10,000・`cuts_applied` が 0・`kept` が 210・`failed` が空か・`replicates/` の本数・`runs` に版 1 と版 2 の両方。見積もりと時間だけを見て、複製の値は見ない。
   - 欠けがあれば report は止まる（`--partial` は逸脱）。止まったら研究者に聞く。
3. `cd experiments/20261130-per-person-power-stage1 && JOBS=<コア数> PYTHON=python bash run.sh report` → `results/summary.json` と `results/provenance_report.json`。
   - report は `results/p`（repo）と R_OUT（既定 `$DATA_DIR/landscape/stage1/r`）を読み、`results/anchor.json` を添える。
4. summary.json に書き手の ID やセッション ID が入っていないことを確かめる（`grep -E "worker|session" results/summary.json` が空、など。summary は複製の単位の集計だけのはず）。
5. repo に入れるのは `results/summary.json`・`results/provenance_report.json`・`results/provenance_run_r.json` と、判断（23〜）・tasklist だけ。R の `plan.json`・`replicates/`・較正の本体は repo の外に残す。ファイル名を 1 つずつ指定して `git add` し、push する。
6. 後片付け: plan-r と見張りのタスク（`GSE-stage1-plan-r`・`GSE-stage1-plan-r-watch`）と包み `C:\Users\SDS02\run-plan-r.sh` を消す（研究者の確認の後）。

## G-GEAR（判断 14〜20）

1. `git fetch` → `git pull --ff-only`（HP Z2 の summary.json を取り込む）。provenance_report の code_hash が af95c3c5… であることを確かめる。
2. `experiments/20261130-per-person-power-stage1/notes.md` を新しく書く。D8 の形に従い、summary の数を見て手で書く:
   - 主の地図: 土台 × k × 段ごとの DR（区間・MCSE）と FA、L80（無ければ「無し」・回していない段の下は「不明」）。
   - 分かれる領域: 「見分けだけ」「予測だけ」「両方」「境い目」と印。D8 の文の型（n_s 種中 n 種・FA a/n_f）で。同じ順位の較正の副の読みも同じ型で並べる。
   - 打鍵の面（R・安定）の L80 と届かない段の文。時間の構造（R・混ぜ）は g_cal を添える。量の帰無（P の FA_vol）。頑健性（P・k = 50）。
   - λ の目安の印（`anchor.json` の書き手の間の標準偏差と、較正の実効の散らばりの比べ・D3）。
   - 逸脱と記録: 条件の追記 1（版 2）で R の予算の上限と削りを外したこと（理由・決めたときに見ていたのは時間だけ・版 1 の規則のもとでは R が止まっていた試算・判断 23）、Mac の plan-r が予算で止まり HP Z2 で回し直したこと（判断 21・22・機械の違いの並べ）、P の較正の非単調な格子と g* = 0.03 の符号の分かれ・下限の割合 0.158（判断 11）、見込みと実際の時間の差（判断 12・22）、判断 13 のコミットで `git add <dir>`（replicates）を使ったこと（中身は 147 本と 3 ファイルだけと確かめた）。
   - 書いてよい文の範囲は D8 の最後の節まで。「GSE で人ごとのモデルに上げる価値が出る長さ」を主張として書かない。
3. notes の読みを attack-me に回すかは任意（凍結の対象ではない）。回すなら R の書き手ごとの値を渡さない。
4. `/finish-task`: code-reviewer と security-checker を並列（model を明示・入れ子禁止・範囲と締切）。`/cross-review` はコードと条件の diff だけに限る（`scripts/run-codex-review.sh -- <paths>`・結果や notes・summary は Codex に送らない）。PR は `exp/gse-per-person-weight-eye` へ（判断 3）。
5. 後片付け: G-GEAR のタスク `GSE-stage1-plan-p`（`schtasks /delete /tn GSE-stage1-plan-p /f`）と包み `C:\wt\run-plan-p.sh` を消す（研究者の確認の後）。

## してはいけないこと

- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を、外部の LLM（Codex を含む）に送らない。summary.json と notes も Codex に送らない。
- 書き手の名や ID を notes・コミット・報告に出さない。
- 取り置きを開けない（判断 8）。O1 のデータを使わない。論文 3・重みを見る目・sens・D・tau-extend・キットを書き換えない。
- 凍結した条件の本文を書き換えない（変えるなら末尾に追記・別の版）。予算で止まった plan を主の解析として報告しない。`--partial` を断りなく使わない。
- `git add -A` や `git add <dir>` を使わない（判断 13 で 1 度踏んだ）。`references.md` の番号を付け替えない。
- 応答・報告・AskUserQuestion の引数は日本語で書く。★ や ⚠️ を多用しない。
- サブエージェントには model を明示し、入れ子を禁じ、範囲・禁止事項・締切を書く。

## 残り（2026-12-15 G-GEAR の判断 14 の後）

G-GEAR の手順 1〜4（report・notes・/finish-task・PR）は済んだ。PR は merge していない。

HP Z2（判断 26〜）:

1. 後ろからの回し手の包み `C:\Users\SDS02\z2-plan-r\run-plan-r-tail*.sh` が、run.sh と同じく `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1` を掛けていたかを読む（値は見ない）。判断 24 の 000 の回し直し（`verify.log`）をどの環境で回したかも確かめる。
   - 掛かっていた: notes の「完了時のレビューで出た点」の 1 つ目を「確かめた」に直し、判断 26 に書いて push。PR を merge してよい。
   - 掛かっていなかった: tail が書いた複製（行 269〜326 のどれか 1 本）を run.sh と同じ環境で `run_plan_r_v2_tail.py … --verify <番号> <出力>` で回し直し、同じ値かを見る（複製の値そのものは見ず、一致・不一致だけ）。違えば研究者に聞く。
2. 後片付け（研究者の確認の後）: 無効にしたタスク `GSE-stage1-plan-r*` の 8 本と包みを消す。

G-GEAR の後片付け（研究者の確認の後）: `schtasks /delete /tn GSE-stage1-plan-p /f` と `C:\wt\run-plan-p.sh`。

> 2026-12-15 追記: PR #452 は研究者の許可で merge 済み。この節の続きは `next-session-per-person-power-stage1-after-report.md`。
