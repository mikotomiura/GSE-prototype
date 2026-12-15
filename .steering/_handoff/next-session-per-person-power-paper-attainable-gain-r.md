# 次のセッション（HP Z2 か Mac）: 各 k で得られる得の土台 R → 論文に入れる → attack-me round 3

> 作成: 2026-12-15（G-GEAR）。枝 `docs/per-person-power-paper`。前の引き継ぎは `next-session-per-person-power-paper-attainable-gain.md`（計画・コード・P はこの枝で済んだ）。
> G-GEAR に土台 R の袋は無い（`~/gse-public-data/landscape/stage1/bag.pkl` が無いことを 12-15 に確かめた）。袋のある機械で始める。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-paper-attainable-gain-r.md を読んで、土台 R の「各 k で得られる得」を回し、P と合わせて論文に入れ、attack-me round 3 を回して。
```

## ここまでの状態（一次は下のファイル）

- 計画: `.steering/20261215-per-person-power-paper/attainable-gain/plan.md`（commit 323a3681・計算の前に固定）。読みの規則・a の格子・選び方・範囲の限定はここ。結果を見て動かさない。
- コード: 同じ dir の `attain.py`（凍結した oracle.py・writers.py・transform.py を import するだけ）と `classify.py`（読みの規則で主の地図のセルを分け、補足の表 `tab:s-attain` を書く）。
- 土台 P の結果: `out_P.json`（書き手ごとの値を含む）。自己検査はすべて通った（手計算・a = ∞ で 0・長い記録の全体で較正の g を相対誤差 0 で再現）。
  - 予測が検出しなかった P の 13 セル: 検出力の不足 4（3×10⁻³ と 10⁻² の k = 110、3×10⁻² の k = 5 と 15）・得られる得がほぼ無い 9（10⁻³ の全 k、3×10⁻³ の k ≤ 50、10⁻² の k ≤ 15）。検出した 3 セルはどれも規則を満たす。段 0 はどの k でも満たさない（(i) は全員が a = ∞）。
  - 3×10⁻³・k = 50 は中央値 1.05×10⁻⁵ > 0 だが正の割合がちょうど 0.50 で、規則（> 0.5）を満たさない。境界のセルとして書く。

## 手順

1. 袋の機械で枝を取る: `git fetch && git switch docs/per-person-power-paper`（worktree でもよい）。`git log --oneline -3` に計画と P のコミットがあることを確かめる。
2. 回す（約 10 分・16 並列。R は袋の読み込みが加わる）:
   ```
   cd .steering/20261215-per-person-power-paper/attainable-gain
   OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -I -X utf8 attain.py run R out_R.json --jobs 16 \
     --bag ~/gse-public-data/landscape/stage1/bag.pkl --writers-out ~/gse-public-data/landscape/stage1/attain_r_writers.json
   ```
   - 書き手ごとの値は repo の外（`--writers-out`）。`out_R.json` には集計だけが入る（書き手ごとの値を repo に入れない）。
   - 自己検査 2（較正の g の再現）が R でも通ることを確かめる（通らなければ止める。袋の SHA-256 を `summary.json` の `plans.R.bag_sha256` と照らす）。
3. 分ける: `python3 -I -X utf8 classify.py ../../../experiments/20261130-per-person-power-stage1/results/summary.json ../../../papers/per-person-power-map/manuscript/generated/s-attain.tex out_P.json out_R.json`。出力の数を文に写す（型・土台ごとに機械で数えた数だけを使う）。
4. 論文に入れる（`papers/per-person-power-map/manuscript/`）:
   - 結果 3.3 の後に 1 段落（事後と明記・計画のコミットを参照）。補足 S10 に `\input{generated/s-attain}`。方法 2.1 の事後の読みの一覧に足す。
   - 主張の文（要旨・序論・考察の冒頭）と限界の「The gain axis is defined on long records」を結果に合わせて書き直す。P の結果では、1〜3 時間（k ≤ 15）で得られる得があるのは 3×10⁻² だけ。R も同じ形なら、主張は「短い記録では、3×10⁻² を除き、縮めた 1 次の連鎖に得られる得がほぼ無く、予測の非検出の多くは得の小ささと合う。一方で 3×10⁻² の短い記録と 10⁻² 以下の長い記録には、得があるのに検出しないセルがある」の形になる。「検出力の不足」と「得の小ささ」を分けて書き、識別の側の結論（識別は得の無いセルでも検出した＝識別の陽性は得を意味しない）を考察に 1 文。
   - 範囲の限定（plan.md 第 7 節）を限界に: 1 状態だけ・池の大きさ・較正の書き手は複製の書き手ではない・検出の確率は測っていない。
   - 要旨は 250 語以内（今 245）。数え上げは補足へ。
5. ビルド（エラー・未定義・overfull 0）→ `paper-write/measure.py` → length-log → commit。
6. attack-me round 3（同じ立場・同じ接地の文献・`attack-me/manuscript-power-map/round-3/`）。round 2 の各役の指摘と扱いを carryover に書く（他の役の指摘は渡さない）。`tmp/` は round 2 から写す。回す前に判定の推移（round 1 major → round 2 major）を並べ、Step 5 の基準で回す理由を確かめる。
7. push（.steering と papers の原稿だけなら PR は後でよい）。

## 注意（前のセッションで踏んだもの）

- bash の heredoc・sed・`python -c` で LaTeX のバックスラッシュを含む置換をしない。LaTeX の編集は Edit か、Write で作った .py で行う。
- 表から数を写すときは、型・群・土台ごとに機械で数えてから文にする（round 2 の誤り）。
- sn-jnl の表を adjustbox や resizebox で包まない。pdflatex の標準出力を `<名>.out` に書かない。bst は雛形の `bst/sn-apacite.bst` などをビルドの dir に写す。
- `run_*.log` は .gitignore に当たる（コミットしない）。
- 応答・報告・AskUserQuestion の引数は日本語。★ や ⚠️ を多用しない。

## してはいけないこと

- 論文の成果物は学術的な英語で書き、GSE に触れない。記号や口語を使わない。outline の第 6 節は公開の前に消す。
- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を外部の LLM（Codex を含む）に送らない。summary.json・notes・未公開の結果の数を含む原稿と outline も Codex に送らない。検索語に原稿の文・数値・未公開の結果を入れない。
- 計画（plan.md）の読みの規則・閾値・a の格子を結果を見て変えない。変える必要が出たら逸脱として plan.md の末尾に追記し、両方の読みを並べる。
- 書いてよい文は D8 の範囲と研究者の答え（判断 10）まで。長さの数を推奨として書かない。合成の結果を実データの個人差の大きさとして読まない。事後の読みを分かれの種類の判定に使わない。
- 凍結した条件の本文とコードを書き換えない。取り置きを開けない。O1 のデータを使わない。
- `git add -A` や `git add <dir>` を使わない。`references.md` の番号を付け替えない（次の番号は V646）。
- サブエージェントには model を明示し、入れ子を禁じ、範囲・禁止事項・締切を書く。attack-me の役は `paper-reviewer`。
