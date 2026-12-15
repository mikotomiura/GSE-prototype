# audit（意図の監査役・round 3・2026-12-15 に受領。項目と逐語を落とさずに写した）

## 読んだ範囲

context-A/B・carryover-audit。outline.md §1〜§5。conditions.md の「問い」「読まないこと」「D8」（「書いてよい文の範囲」まで）と「条件の追記 1（版 2）」。notes.md 全体・plan.md 全体・classify-out.txt。decisions.md は判断 8〜11 だけ。venue-fit.md §0・§6・§7。main.tex 全体。supplement.tex 160〜249 行（S4 の末尾・S5〜S10・S11 の冒頭）。generated/s-attain.tex と s-posthoc.tex 全体。
読んでいない: supplement.tex 1〜159 行（S1〜S3）と 250 行以降・generated/s-tables.tex・references.bib・outline §6。attainable-gain の出力（out_*.json）と R の書き手ごとの値は一覧に無いので読んでいない。

## 0. 事後の計算の数の照合（plan.md の規則・classify-out.txt と照らした）

- 27 = R 14 + P 13。得がほぼ無いもの 18（9+9）・検出力の不足 9（5+4）。classify-out と一致。
- 3.4 の内訳も一致: 18 は「1e-3 の全部（8）・3e-3 の k≤50（6）・1e-2 の k≤15（4）」、9 は「3e-2 の k≤15（4）・3e-3 と 1e-2 の k=110（4）・R の 1e-2 の k=50（1）」。
- 「数えた識別だけの 15 セルのうち 9 は得が無い」もセルごとに数え直して一致（R 4・P 5）。
- 予測が検出した 5 セルはすべて規則を満たす。段 0 は満たさない。端の 2 セル（P の 3e-3・k=50 が 0.01/0.50、R の 1e-2・k=15 が −0.49/0.50）は s-attain と合う。
- 判定（分かれの種類）を事後の計算で変えた所は無い（方法 2.1 "do not change any classification"）。
- 照らせなかった点: 3.4 の "every writer was assigned the pooled chain at every k"（a の分布は手元のファイルに無く、s-attain は 0.00/0.00 しか示さない）／補足の自己検査 "reproduces the calibrated size of every level on both bases"（plan §8-2 は「P で照らす（R は R の機械で照らす）」で、R で照らした記録は渡された資料に無い）。

## 1. carryover の判定

- A1 解消（3.2 "at least 10 of 20" は印の付いた識別だけの 6 セルの差 17・13・11・10・18・19 で正しい。補足の "7 to 15" と "17 marked" も正しい）
- A2 概ね解消（計算に置き換わった。考察の冒頭に新しい言い過ぎ・N2）
- B1 解消／B2 解消と見る（古典の枠組みの文は見当たらない。旧い文の逐語を知らないので無いことだけを確かめた）
- B3・B4・B5・B6・B8・C2・C3・C4 解消（表の位置に文がある）／C1 解消（venue-fit §0 に注）
- C5 未解消・新しい問題に変わった: 3.5 第 2 段落 "and prediction detected none, with or without the share condition" は事後の読み（割合の条件を外した読み）を本文に入れているが事後と書いていない。方法 2.1 "All are labelled post hoc wherever they appear" と食い違う（N4）。

## 2. 新しい食い違い

### 対象物にあって意図に無いもの

- N1 序論が言い広げている（中）: 序論の最終段落第 2 文 "Each planted difference carried a positive gain for a chain estimated from 100 hours of a writer's record, but a post hoc computation showed ..."。漂いの構造は神託の得が負かほぼ 0（表 3: drift ρ=0.9 の g_cal −0.0002/−0.0001、ρ=0.5 の 0.0000）で、本文の中で矛盾する。outline §1 と考察は "Each level of the main map" と正しく限る。さらに判断 11 の記録は序論の "although each carried a positive oracle gain on 100-hour records" を「外した」とするが、序論には同じ中身が "but" の形で残り、記録と食い違う。
- N2 考察の冒頭の「mostly」と「the gain they carried」（中）:
  - 逐語 1 "identification shows that the records are distinct, but at the amounts of record that sufficed for it, a per-writer chain in this simulation mostly had little gain to attain"。「識別に足りた量」を文字どおり読むと識別が 16/20 以上のセルは 26（数えないセルを含む）で、得が無いのは 12 なので「mostly」は成り立たない。数えた識別だけ＋両方の 20 セルでも得が無いのは 9 で半分に届かない。成り立つのは数えた識別だけの 15 セル（9/15）に限った場合だけ。判断 11 の文（「識別に足りた量では…たいてい小さく」）も同じ広がりを持つ。
  - 逐語 2 "the prediction test, as used, mostly did not detect the gain they carried"。3.4 で検出しなかった多くのセルは得られる得がほぼ無いと示したのに、「担っていた得を見逃した」前提が残る。少なくとも「oracle gain」と限らないと 3.4 と緊張する。
- N3 3.4 の冒頭が得の有無を非検出の原因に立てている（中・判断 11 と context-B の禁止に触れる）: 3.4 第 1 文 "Whether the prediction test missed a gain or had little gain to detect was examined post hoc"。得の有無を非検出の説明の二択として立てており、「得られる得の有無を検出の差の原因として書く文」に当たりうる。3.4 のほかの文と結論は並べる範囲に収まる（"had an attainable gain that the test did not detect"・"in most cells the prediction test did not detect, ... had no gain to attain"）。
- N4 事後の読みに印が無い（軽〜中）: 3.5 の "with or without the share condition"（C5）／限界 "The size axis favours identification" の "8 of the 20 identification-only and both cells had an interval containing 0.5 or 0.8"（境界の印は事後の読み）。方法 2.1 の「出てくる所すべてで事後と書く」に反する。
- N5 「直接測った」の中の言い過ぎ（軽）: 考察 "What was measured" の "Second, slowly drifting differences were detected by identification and not by prediction"。ρ=0.9 の k=110 は識別も 2/6、k=50 の 1e-2 は 1/6。6 複製の群は「並びだけで読む」と方法 2.6 が決めている。

### 意図にあって対象物に無いもの

- N6 要旨に「1 状態の構造だけ」の限定が無い（軽）: 要旨は "a shrunk per-writer chain" だけで、1 次の連鎖だけを測ったことが読めない（限界には在る）。"fitted to records of these lengths" も、直前に「1〜3 時間」と「at every record length」があり、27 セルが全部の長さにわたることが分かりにくい。
- ほかの持ち帰り（1・3）と既知の限界は本文に届いている。

### 意図どうしの矛盾

- N7 plan.md と判断 11（軽）: plan.md §1 は問いを「(a) 得があるのに拾わない（検出力の不足）か、(b) 得がほぼ無い（帰無に近い）か」と非検出の原因の二択の形で立てる。判断 11・context-B は「得の有無を検出の差の原因として書かない」。N3 の本文の言い方はこの plan から来ており、どちらを優先するかの記録が無い。補足 S10 の "power shortfall" に当たる語は本文で使っていない（本文は "attainable gain that the test did not detect"）点は禁止に沿う。
- N8 outline の古い記述（軽）: §5 の語数 "about 5,900 words after the second internal review"（実測 6,369）。§5 の結果の読者の問い "why does the prediction test lose detection?" は機構を問う形のまま。

## 3. D8 と判断 10・11 の範囲

- 長さの数を推奨とする文は無い（限界 "No record length is recommended"）。合成の結果を実際の個人差として読む文・先行の実データの得を地図の段と並べる文も無い（序論 "on a different scale"・限界 "not compared"）。
- 推奨 (a)(b)(c) は判断 10 の作法 3 つの範囲。結論の "with record planned for that test" も作法 (b) の範囲。
- 事後の読みと計算を判定に使った文は無い。範囲を超えるのは N1〜N5 だけ。

## 4. 注入の疑い

無い。
