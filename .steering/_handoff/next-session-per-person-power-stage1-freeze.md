# 次のセッション: 段 1 の条件を attack-me で攻めて凍結し、本計算に入る

> 作成: 2026-11-30（G-GEAR のセッション）。枝 `docs/per-person-power-survey`。worktree は G-GEAR なら `C:\wt\per-person-power-survey`、Mac / HP Z2 なら新しく作る。
> 前の引き継ぎ: `next-session-per-person-power-stage1-conditions.md`（手順 1・3・4 の合成の部分は済んだ。手順 2 と 5 が残る）。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-stage1-freeze.md を読んで、その手順を行って。
```

## ここまでの状態（一次で確かめる場所）

- 条件: `experiments/20261130-per-person-power-stage1/conditions.md`（9a26604d でコードより前にコミット。その後の細部は末尾の「条件の後の変更」）。SEED 2026113001。
- 判断 7（`decisions.md`）: design.md から変えた 11 点（神託は g(λ) − g(0)・λ ≤ 2 で届かない段は回さない・時間の構造は安定の λ・R の長い記録は復元抽出・など）。
- コード: d35d0a36 の `scripts/`（pinned7・base_p・base_r・transform・writers・oracle・rep・summarize・run_plan・count_holdout・selftest・check_mutations）と `run.sh`。
- G-GEAR の門（2026-11-30）: quick の selftest は緑。変異 x1〜x10 は名指しの門が赤で、ほかの赤は ALSO の一覧（x7 の P-PLANT0・x8 の P-MATCH）と一致。全部の selftest（P-CENTER・P-CAL・P-POS を含む）の結果は `results/selftest.json`（このセッションの終わりの記録は tasklist と下の「未決」）。
- 凍結の前に計算した値: conditions.md の末尾「条件を書く前に計算した値」に 1〜3、4（当てはめの時間）は追記。selftest の P-CENTER・P-CAL・P-POS の値も凍結の前の値として開示に足す。

## 手順

### 1. attack-me（stage `prereg`・凍結の前）

- 対象物は `conditions.md` と、固定の根拠の `scripts/*.py`・`run.sh`・`SEED`。記録は `.steering/20261130-per-person-power-stage1/attack-me/prereg-stage1/round-1/`。
- 立場の案: R1 打鍵の記録の手法（keystroke logging・writing process）、R2 個人化と推薦・照合の側（見分けと予測の得の違い）、R3 シミュレーションの検出力と事前登録の方法論（simulation study の報告の作法・ADEMP など）。接地は OA の論文だけ。
- 持ち帰ってほしいこと（context-B）は判断 5 の主張（検出力の地図）と、[V559][V560][V582][V583] を先行として引くこと。
- minor 以下になるまで round を重ねる。直すたびに selftest と変異を回し直す。
- 凍結の前に計算した値をすべて開示する（試作・P-CENTER・P-CAL・P-POS・帰無の門を凍結の前に回したならそれも）。

### 2. 凍結

- conditions.md の凍結のコミットの hash と push の記録で凍結の時点を示す（重みを見る目 v2 の追記 1 と同じ作法）。

### 3. 取り置きの人数と袋（Mac か HP Z2・凍結と並べてよい）

- Mac 向けに切り出した: `next-session-per-person-power-stage1-mac-holdout-rbag.md`。Mac のセッションは結果の JSON 2 つだけをコミットし、条件の追記・decisions・tasklist はこちらのセッションで行う（判断の番号は 8 から）。

- `bash run.sh count-holdout` → `results/holdout_count.json`（人数だけ）。D9 のとおり。ID は出さない。
- `bash run.sh rbag` → 袋は repo の外、`results/bag_info.json` に件数と SHA-256 と P-RBAG の真偽。
- 確認の段の作りは人数を見てから条件の追記で決める。

### 4. 本計算（凍結の後）

- G-GEAR: `bash run.sh calibrate-p` → `pnull` → `plan-p`（最初の 1 本で見積もりと削り）。
- Mac か HP Z2: `calibrate-r` → `rnull`（落ちたら R を外して研究者に聞く）→ `plan-r`。
- `report` で集計を `results/summary.json` に。notes.md に読みを D8 の形で書く。

### 5. 終わり方

- `/finish-task`（code-reviewer・security-checker・`/cross-review` はコードと条件の diff だけ）。PR は `exp/gse-per-person-weight-eye` へ（判断 3）。

## 未決（このセッションで決めなかったこと）

- 1 複製の時間: 試作（conditions.md の開示 4）では、全員の共有の ar3 が 1,867 秒で、1 複製は約 35〜40 分の見込み（G-GEAR・JOBS 16）。P の 97 本で約 60 時間、R の 172 本で約 100 時間で、D7 の予算（土台ごとに 240 時間）には収まる見込み。削りが入るかは最初の 1 本の実測で決まる。
- 本計算の機械の割り振り（R を Mac と HP Z2 のどちらで回すか）。

## してはいけないこと

- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を、外部の LLM（Codex を含む）に送らない。attack-me の査読者役にも渡さない。
- 書き手の名や ID を notes・コミット・報告に出さない。
- 凍結の前に本計算の複製を回さない。凍結の前に 2 つの物差しの値（E1 の p・予測の主の量）を合成の複製で見ない（selftest の P-POS と帰無の門は門としてだけ見て、開示する）。
- O1 のデータを使わない。論文 3・重みを見る目・sens・D・tau-extend・キットを書き換えない。
- `git add -A` や `git add <dir>` を使わない。`references.md` の番号を付け替えない（この枝の V は [V584] まで）。
- 応答・報告・AskUserQuestion の引数は日本語で書く。★ や ⚠️ を多用しない。
- サブエージェントには model を明示し、入れ子を禁じ、範囲・禁止事項・締切を書く（paper-reviewer は定義の model）。
