# 編集者 E の判定（revision-jowr round 4・対象 e6e9ef9a）

## 1. 接地
- B1（JoWR aims）: "Evidence for the contribution of the method, making clear what kinds of writing-research questions it will help answer. Authors should provide a detailed summary of previous approaches and make clear the gap that the new method will fill."
- B2: "A precise description of the method giving sufficient detail to allow readers to use it in their own research." / "(3) Illustrative findings ... do not necessarily need to test strong hypotheses."
- B3（submissions）: "... where findings fail to make a contribution to understanding that extends beyond the specific context in which data were collected."・"Please restrict your paper to 8000 words in length, excluding tables, references, and abstract"・抄録 "interpretable without reference to the body of the paper, should not include citations, and should not exceed 200 words"
- B4（Mensh & Kording 2017 Rule 1）: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."
- B5（Rule 2・Rule 4）: "Define technical terms clearly because readers can become frustrated when they encounter a word that they don't understand." / "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"
- B6（Rule 6）: "The last paragraph of the introduction is special: it compactly summarizes the results, which fill the gap you just established. ... it is somewhat more specific about the results, and it only briefly previews the conclusion"

## 2. 1 文
言える（同じ構造の共有モデルに大きく勝つ〔perplexity 約 17% 低い〕が本人の 1 次連鎖に負け、強い共有モデルに対して残る差は約 0.05〜0.5%。得を安定した違いの証拠として読む前に 2 つの比べと検出の限界を報告すべき）。迷った所: (a) 序論 61 行の UB の文が強めるか弱めるかを言わない（M1）、(b) 抄録 "In programming-course data, the shared model itself was selected." の意味。

## 3. 引き継ぎ
F1 ほぼ解消（序論は新しい穴＝M1）・F2 一部解消（7,792・余り 208・目安にあと 92）・F3 解消・F4 未解消（m2）・F5 解消・F6 一部解消（抄録の perplexity が未定義＝m3）・F7 解消・F8 解消。
UB は貢献を半分強め半分ぼかした: own chain の点検が 8/8 で手続きを強めた。大きな同じ構造の得は UB で現れず、「大きな得は CoAuthor でだけ示された」という範囲の限定が最初の 2 頁から伝わらない。

## 4. 指摘
- M1（moderate）序論 61「in the two cells where it exceeded ten times the remainder it was smaller than the difference between the per-writer fit's two starting points (Section~\ref{sec:res-ub}).」は未定義の概念（判定の規則・開始点）で書かれ、意味を言わない。4.5（339）"differed in the training objective by medians of 0.045 and 0.071 ... more than the median gains" も含意を言わない。直し: 序論は「own chain の点検は全セルで再現したが、1〜2 回の訓練では大きな得は現れず、大きな得は CoAuthor でだけ示された」の 1 文に。開始点の細部は 4.5 に置き、含意を 1 句。
- M2（moderate）抄録 "In programming-course data, the shared model itself was selected."・60 行 "In programming data (CS1), the shared model itself is chosen." が手続きの長所か範囲の限界か分からない。直し: 抄録の CS1 の文を意味で（差が無いときは共有モデルを選ぶ・境界の例）。序論 60〜61 にデータごとの役割を 1 文。
- m1（minor）付録へ移せる候補: 304〜307 行 4.4 の同じ倍率の段落（S9）・309 行 data swap の段落（約 110 語）・339 行のキーボードと joint choice の文（S18）・386 行 Uto 2020 と Monaco 2018（74・398 と重なる）・390 と 410 の推奨の列挙の重複。
- m2（minor）繰り返し: 未決（抄録・56・384・388・397・410）・"does not speak against" 56・382・"for overlapping, smoothed rhythm symbols" 60・145・382・410・"large ratio does not show absence" 377・390・410・探索の地位 抄録・62・210・401・410・"evidence about writers in neither direction" 220・339・384。
- m3（minor）抄録の "perplexity" が抄録で定義されていない。
- m4（minor）339 行が 3.5 の規則（中身は 5 節で分かる）に依る。4.5 を 5 節の後へ動かすか規則を 1 句で言い直す。

## 5. 判定
査読に回す（回す前に M1・M2 の文の直しを推奨）。round 3 の止めた理由は解消。7,792 語で余り 208。3 部は読み取れる。残るのは序論の UB の文の未定義語・データの役割・繰り返し。

## 6. 読めなかった範囲・注入
付録・references.bib・figdata は読んでいない。mensh は 76〜255 行まで。注入なし。
