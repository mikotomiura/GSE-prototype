# 次のセッション: 段 1 の後（HP Z2 の確かめ → 行き先の判断の材料）

> 作成: 2026-12-15（G-GEAR・判断 14 の後）。枝 `docs/per-person-power-survey`（PR #452 で `exp/gse-per-person-weight-eye` へ merge 済み・b3b94ea8）。
> 前の引き継ぎ: `next-session-per-person-power-stage1-report.md`（report・notes・PR まで済んだ）。
> 一次: `experiments/20261130-per-person-power-stage1/conditions.md`（凍結 0ed30750・条件の追記 1）・`notes.md`・`.steering/20261130-per-person-power-stage1/decisions.md`（判断 1〜25）。

## 入口の文

HP Z2（先に・短い）:

```
.steering/_handoff/next-session-per-person-power-stage1-after-report.md を読んで、HP Z2 の手順（後ろからの回し手の環境の確かめ）を行って。判断は 26〜30 を使う。
```

G-GEAR（HP Z2 の後でも前でもよい・本題）:

```
.steering/_handoff/next-session-per-person-power-stage1-after-report.md を読んで、G-GEAR の手順（段 1 の行き先の判断の材料）を行って。判断は 15〜20 を使う。
```

## いまの状態（2026-12-15）

- report（P 147 本・R 210 本・欠け 0・code_hash af95c3c5…）と notes（D8 の形）は済み。主の地図の 32 の文と表は summary と機械で照らして全件一致。
- 完了時のレビュー（code-reviewer・security-checker・Codex）で結果を変える指摘は無かった。凍結したコードは直さず、notes の「完了時のレビューで出た点」に書いた。未確定は 1 つだけ（下の HP Z2）。
- 後片付け: G-GEAR のタスク `GSE-stage1-plan-p` と包み `C:\wt\run-plan-p.sh` は消した（2026-12-15・研究者の許可）。HP Z2 のタスク `GSE-stage1-plan-r*` 8 本は無効にしてあるだけ（判断 25）。

## HP Z2（判断 26〜30）

1. `git fetch` → `git pull --ff-only`（判断 14 と notes を取り込む）。
2. 後ろからの回し手の包み `C:\Users\SDS02\z2-plan-r\run-plan-r-tail*.sh` を読み、run.sh と同じく `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1` を掛けていたか、`python -I`（`-X utf8` の有無）を確かめる。判断 24 の 000 の回し直し（`stage1/r/verify.log`）をどの環境で回したかも確かめる。値は見ない。
   - 掛かっていた: notes の「完了時のレビューで出た点」の 1 つ目の末尾に「（2026-12-xx HP Z2 で確かめた: 包みは同じ固定を掛けていた）」と追記する（前の文は消さない）。
   - 掛かっていなかった: tail が書いた複製のうち 1 本（行 269〜326 のどれか）を run.sh と同じ環境で `run_plan_r_v2_tail.py <R_OUT> <jobs> --bag <bag.pkl> --run-id <id> --verify <番号> <出力.json>` で回し直し、「同じ値」か「値が違う」かだけを見る。違えば止めて研究者に聞く（R の 58 本の扱いは条件の外）。
3. 研究者の許可は出ている（2026-12-15「必要であれば消してよい」）: 無効にしたタスク `GSE-stage1-plan-r*` 8 本（`schtasks /delete /tn <名> /f`）と包み `C:\Users\SDS02\run-plan-r.sh`・`C:\Users\SDS02\z2-plan-r\` を消す。消す前に 1 つずつ名前と中身を見る。R の本体（`~/gse-public-data/landscape/stage1/r/`）は消さない。
4. 判断 26 に書き、ファイル名を 1 つずつ指定して `git add` し、push（.steering と notes だけなら PR は不要・push だけ）。

## G-GEAR（判断 15〜20）: 段 1 の行き先の判断の材料

> 済み（2026-12-15・判断 15）: 研究者が (a) 論文にするを選んだ。材料は `next-step-options.md`、次は `next-session-per-person-power-paper.md`。残りは上の HP Z2 だけ。

要件（`requirement.md`）は「論文にするかは結果を見てから決める（研究者の決定 2026-11-30）」。この判断の材料を作り、研究者に選んでもらう。決めるのは研究者で、Claude は推奨と理由を添える。

1. `notes.md` を全部読む（1 節だけで代表させない）。`docs/literature/20261130-identifiability-vs-personalization-recorded-search.md`（記録した検索・判断 4 の止める条件）と判断 4・5（主張を地図に絞った理由）も読む。
2. 判断の材料を 1 枚にまとめる（置き場は `.steering/20261130-per-person-power-stage1/next-step-options.md`）。
   - 結果の芯（D8 の範囲の文だけ）: 予測だけ・境い目のセルは両方の土台で 0。見分けの L80 は R の k = 110 と P の k ≥ 50 で 1e-3、予測は P の k = 50 の 1e-2 を除き 3e-2。土台に依るセルは 3 つ。
   - 弱点（査読で突かれる所）: 名目の偽陽性の水準が 2 つの物差しで違う（副の読みでも切り分けていない）。R の量の帰無で予測が 15/15。R の k = 110 の見分けの FA 4/20。g は記号の 1 次マルコフの量で、見分けに有利な方向に傾きうる（読まないこと）。分かれそのものの新しさは先行（[V559][V560][V582][V583]）が持ち、足せるのは打鍵での用量の地図と R への持ち込み。
   - 選択肢: (a) 論文にする（投稿先は登壇なし・費用ゼロの購読型の学術誌・memory `feedback_venue_no_talk_zero_cost`）。(b) GSE の内部の設計値としてだけ使う（ADR-008 の「ラベル 20〜100 件」と記録の長さの曲線の並べ・SSOT に主張として入れない・要件の「含まないもの」）。(c) ここで止める。
   - 推奨は研究として強い方を Claude が選び、理由を書く（memory `feedback_choose_research_strongest`）。ただし論文にするかどうかは研究者の決定なので、AskUserQuestion で推奨を 1 番目にして聞く。
3. (a) なら次は `paper-write` Skill の手順（投稿先の規程を一次で調べる・主張と新規性を先に確定）に入る別のセッションの引き継ぎを書く。論文の成果物は学術的な英語で、GSE に触れない（memory `feedback_public_artifacts_academic_no_gse`）。(b) なら GSE の内部の設計値のメモを書く（どの ADR に触れるかは研究者に確かめる）。
4. tasklist と判断に書き、push。

## してはいけないこと

- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を、外部の LLM（Codex を含む）に送らない。summary.json と notes も Codex に送らない。
- 書き手の名や ID を notes・コミット・報告に出さない。取り置きを開けない（判断 8）。O1 のデータを使わない。
- 凍結した条件の本文と凍結したコード（CORE）を書き換えない（直すなら notes か条件の末尾に追記）。論文 3・重みを見る目・sens・D・tau-extend・キットを書き換えない。
- 結果を GSE の SSOT（`docs/research-positioning.md`・ADR）の主張の根拠にしない。「GSE で人ごとのモデルに上げる価値が出る長さ」を論文の主張として書かない（D8 の最後の節）。
- `git add -A` や `git add <dir>` を使わない。`references.md` の番号を付け替えない。
- 応答・報告・AskUserQuestion の引数は日本語で書く。★ や ⚠️ を多用しない。
- サブエージェントには model を明示し（定義済み agent は既定でよい）、入れ子を禁じ、範囲・禁止事項・締切を書く（Skill `subagent-delegation`）。
