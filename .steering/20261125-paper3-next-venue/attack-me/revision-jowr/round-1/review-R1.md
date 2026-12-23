# review-R1（revision-jowr round 1・paper-reviewer・opus）

## 1. 接地（この立場が論文に求める基準・逐語）

3 本とも読めた（Pohle は 1〜250 行・775〜849 行と grep の当たり、Monaco は 1〜200 行と grep、Singer は 1〜200 行・1005〜1019 行と grep）。

- **G1 状態の数の選択では、研究の目的と検査を重く見る**（Pohle 2017, pohle.txt:69-71）: "a more pragmatic approach to choose the number of states ... which takes into account formal criteria for guidance, but also stresses the importance of the study aim, expert knowledge and model checking procedures."
- **G2 型に入れていない構造（個人差など）を余分な状態が吸い込む**（Pohle, pohle.txt:52-55）: "real data often exhibit further structure, such as outliers, seasonality or heterogeneity between individuals. When neglecting these features in the formulation of an HMM, then additional states may be able to capture this ignored data structure"
- **G3 残差で検査し、強い理由が無ければ複数の候補を報告する**（Pohle, pohle.txt:783-785, 790-792）: "use model checking methods, in particular residual analyses ... to validate or invalidate any given candidate model" / "in cases where there seems to be no strong reason to prefer one particular model over another ... results for each of these models should be reported."
- **G4 状態の数に対してデータが足りないと、次数の主張はできない**（Singer 2014, singer.txt:134-140）: "It is difficult to make plausible statements about the appropriate Markov chain order having insufficient data but a vast amount of states ... because the number of parameters grows exponentially with the chain order and the available data is too sparse for proper parameter inferences."
- **G5 記号にする抽象の水準が結論を変える**（Singer, singer.txt:17-20）: "the memoryless model represents a quite practical model for human navigation on a page level. However, when we expand our analysis to a topical level ... we find that the memoryless assumption is violated"
- **G6 打鍵の時間は課題と文脈に依る。行動と課題を分けて扱う**（Monaco & Tappert 2018, monaco.txt:141-144, 156-159）: "A user's keystroke dynamics is also generally dependent on the typing task." / "a distinction can be made between user behavior and task: the time intervals comprise the behavior, and the sequence of event types ... comprise the task."

## 2. 評価表

| 項目 | 点 | 所見 |
|---|---|---|
| a 主張と根拠の一致 | 2 | 抄録と序論の枠の文（「書き手と無関係な理由で」「2 つのデータで大差で通る」）が、自分の結果（CS1 では利得がそろわない。5.3 節・S16 の合成では、同じ構造の利得が書き手の安定した差に反応する）とぶつかる。本体の慎重な限定（「安定した差かは決められない」）と、枠の断定がそろっていない。 |
| b 方法の穴 | 3 | 擬似残差（G3）・候補を並べた報告・書き手を割る検査はよい。弱いのは 3 点: 推奨する残り（AR3・τ を選ぶ）が、植えた安定した差をほぼ拾わない（約 1%）。記号は 29/30 が重なり平滑化されていて、自分の連鎖が勝つのはそのためである（G5）。CoAuthor の言語モデルの提案の挿入の扱いが本文に無い（G6）。 |
| c 持ち帰れるもの | 3 | 「自分の 1 次の連鎖と並べる」という安い検査は書く研究者が持ち帰れる。ただ効くのは重なる窓のときだけで、重ならない窓では向きが戻る。書く研究でふつうの符号化（休止・バースト・修正）に移るかは示していない。 |
| d 簡潔さと構成 | 3 | 組み替えの名残が残る: 指す先が曖昧な "That comparison"、新しい 5 節の頭の文と中身が合わない、"Finally" が最後でない、5 節の前置きと 5.1 節の文が重なる。数値と但し書きが詰まっていて、JoWR の読者には重い。 |
| e 規程への適合 | 4 | 題（sentence case・コロン・副題の頭が大文字）・抄録（引用なし・200 語）・キーワード 5・図の題は下・行間は単一・字下げ 1 cm・見出しは 3 段以内・著者注のデータの項、はどれも適合。付録の表に `\footnotemark` の脚注が 4 つあり、"Only use end notes ... (not footnotes)" に触れる。語数は 7,977/8,000。 |
| f 先行研究の位置づけ | 3 | Research methods article の第 1 部（"a detailed summary of previous approaches"）として、書く研究の文献は 5 本（DuxSpeltz2026・Hall2024・Uto2020・Conijn2022・Conijn2025）。書く過程の打鍵研究で、休止とバーストを個人ごとに見る系譜も、書く活動の遷移の分析も本文に無い。系列モデルの側（Pohle・Singer・Berchtold & Raftery）は適切に引いている。 |

## 3. 指摘の一覧（重い順）

**[major] M1 抄録と序論が「書き手と無関係な理由」と言い切るが、自分の結果と食い違う**
- 位置: jowr.tex:42 抄録 "In two public keystroke datasets, this check was passed by a wide margin for reasons unrelated to the writer." / :54 "it can be passed by a wide margin for reasons that have little to do with the writer ... differences in how often each writer produces each symbol, and differences that carry over from the writer's recent sessions, then show as a large gain. Such a margin says that the shared model is weak, not that the writer has a stable way of typing."
- なぜ問題か: (i) CS1 では "the gain is not consistent (+0.007 at k=1 and +0.028 at k=5, about 60% of writers on the per-person side)"（:235）とあり、「2 つのデータで大差で通る」は誤り。(ii) 序論が挙げる理由そのもの（書き手ごとの記号の頻度・書き手の最近のセッションからの持ち越し）が書き手の差である。(iii) 5.3 節（:381）は "The same-structure gain appeared only with differences that carry over from earlier sessions"。考察（:392）は、利得が安定した植えた差の "2.5 and 4 times" になり "so the appearance would need such differences, not the misfit alone" と書く。つまり自分の合成では、この利得は書き手の差がなければ出ない。枠の文は本体の "Whether this remainder reflects stable writer differences could not be determined" と反対の方向に言い過ぎている。
- 解消の条件: 抄録の文を "In co-writing data, this check was passed by a wide margin for reasons that need not reflect stable writer differences" の類に直す（語数はほぼ同じ）。序論 :54 の "have little to do with the writer" と "not that the writer has a stable way of typing" も同じ水準へ下げる。CS1 を「大差で通った」側から外す。
- 自信: 高

**[major] M2 推奨する比べ方（AR3・τ を他人で選ぶ）が、検出したい差をほぼ拾わない。その点を方法の記事の推奨の前に出していない**
- 位置: :381 "A per-person AR3 ... gained over the control only about 1% of a stable planted difference of 3×10^-2" / :378 "No planted level up to 3×10^-2 was reliably detected (at most 3 of 10 seeds)" / :396 推奨 (2) "choose structure, shrinkage and the smoothing on other people ..."
- なぜ問題か: 植えた差の 1% しか拾わない検出器で残りが小さく出ても、それは差が無いことの証拠ではなく、検出器が見えていないことと区別できない。自分の比べ方がそういう検出器だと、本文の数値が示している。AR3 は書き手ごとに 2,033 の自由パラメータを持ち、訓練の記号は 624〜9,673 で、隣どうしは強く依存しているので実効の量はさらに少ない。これは Singer の "insufficient data but a vast amount of states ... too sparse for proper parameter inferences" に当たり、τ=10^6（書き手の重みは 0.06〜3%）は推定できないことから機械的に出た結果とも読める。一方、Pohle は余分な状態が "heterogeneity between individuals" を吸うと言う。格子の端にある共有の AR3 が個人差を吸っている可能性を、本文は限界（:408）で認めるだけである。書く研究者がこの推奨に従うと、安定した差のある書き手の群でも「残りは小さい」と出うる。
- 解消の条件: 追加の計算は求めない。推奨 (2) の直後か考察の "What this means" に、植えた安定した差の約 1% しか回収しないことと、そのため残りが小さくても差が無いとは読めないことを 1 文で置く。代わりに同じ節の重複（M5 の候補）を削る。抄録の "medians more than an order of magnitude below the median gain" には、5.3 節の "a large ratio ... does not show that stable differences are absent" と同じ限定を付けるか、比の文を抄録から外す。
- 自信: 高（数値は本文の逐語）。帰結の重さの判断は中

**[major] M3 中心の発見が、重なり平滑化された特殊な記号の性質に依る。JoWR の読者が持ち帰れる範囲を抄録と序論で言っていない**
- 位置: :155 "Because consecutive windows share 29 of their 30 seconds and the values are smoothed, consecutive symbols are strongly dependent" / :242 "with non-overlapping windows ... the HMM3 beats the own chain in CoAuthor and its per-person fit beats the shared HMM3" / 抄録 :42 "Each second of typing was coded as one of 26 symbols describing the rhythm of the preceding 30 seconds."（重なりへの言及なし）
- なぜ問題か: Singer は抽象の水準で記憶の有無の結論が反転する例を示している（G5）。本稿でも窓を重ねないと結論の片方（自分の連鎖が勝つ）が反転する。合成の重みと閾値（S3 の β=150, 0.06, ... と 0.30/0.25/... の重み）の由来は "the original implementation" としか書かれず、なぜその符号化かという妥当性の根拠が無い。Research methods article の第 2 部は "sufficient detail to allow readers to use it in their own research" を求める。JoWR の読者がふつう使う休止・バースト・修正の符号化に移るかは示されていない。
- 解消の条件: 抄録の "26 symbols" の前に "overlapping" を足す（+1 語）。序論の 3 段落目か貢献 (2) で「重なる窓でのみ効く」と 1 か所で言う（貢献 (2) は既に "but not with coarser steps" と書くので、それを前に寄せればよい）。重みの由来を付録 S3 に 1 文で足す（本文の語数は増えない）。
- 自信: 中〜高

**[major] M4 CoAuthor の言語モデルの提案の挿入が、打鍵の特徴量にどう入るかが本文に無い**
- 位置: :134 "keystroke logs of writers composing stories and essays with a language-model assistant" / 付録 :573 "Inserted text is used for its length only"
- なぜ問題か: 書く研究の読者が最初に問うのはここである。提案を受け入れると、打鍵の無い文の挿入が起きる。それが flight time・バースト・休止（S3 の f1〜f6）にどう入るか、書き手ごとの提案への頼り方の差（課題の条件）が「書き手の差」や「持ち越し」と混ざらないかが分からない。Monaco の "A user's keystroke dynamics is also generally dependent on the typing task" と、行動と課題を分ける観点（G6）に当たる。限界（:407）は話題と課題の条件がそろっていないことを認めるが、提案の機能には触れない。
- 解消の条件: 付録 S3 に提案の挿入の扱い（特徴量に入るか・無視するか）を 1〜2 文で書き、本文の 3.1 節にはその参照だけを置く。限界の "Topics and task conditions were not matched" に "including use of the assistant's suggestions" を足す（+6 語前後。考察の M5 の削りで相殺）。
- 自信: 中（本文と付録 S3 の範囲では扱いの記述が見当たらない）

**[minor] M5 組み替えの名残: 新しい 5 節の頭の文が中身と合わず、"Finally" が残り、文が重なる**
- 位置: :370 "The results above concern real writers. This section reports synthetic writers ..." だが、5.3 節の最初の検査（周辺の頻度への傾け）は実在の書き手で行っている（:381 "65% and 59% of writers favored the tilt"）。:376 "Finally we asked whether ..." は 5.2 節の頭で、5.3 節が後に続く。:370 "built to learn how small a per-person difference the protocol can return" と :373 "To learn how small a per-person difference the protocol can return, we generated synthetic writers" が重なる。
- なぜ問題か: 節の型が中身と食い違い、読者が 5.3 節を合成だけだと誤読する。
- 解消の条件: :370 を "This section asks how small a per-person difference the protocol can return, and what the same-structure gain responds to." の類に直す。:373 の "To learn how small ... return," を消す（約 −12 語で余白が増える）。"Finally" を消す。
- 自信: 高

**[minor] M6 関連研究の最後の "That comparison" の指す先が、組み替えでずれた**
- 位置: :93-95 Shirley2010 ... Pohle2017 の文、次に AR-HMM と Berchtold & Raftery の文、続けて "That comparison is made within the data used for fitting; we compare on later data from the same person."
- なぜ問題か: 直前の文は比べることではなく、AR-HMM の分類についての文である。文意から見て、指しているのは Shirley の当てはめのデータの中の比べ方。
- 解消の条件: "That comparison" の文を Shirley の文の直後へ移す。語数は不変。
- 自信: 高

**[minor] M7 考察が、結果の節に無い数値を新しく出し、結果の節の不安定の但し書きを落としている**
- 位置: :392 "against the control, 2.5 and 4 times a stable planted difference of 3×10^-2 (Section 5.3, Appendix S16), so the appearance would need such differences, not the misfit alone"。5.3 節（:381）にこの倍率は無く、逆に "how the gain responded to stable differences was not stable across seeds at k=5 for 3×10^-2" とある。S16（:1171）も "not stable across seeds, 7 of 10 in this band"。
- なぜ問題か: 結果の節が不安定とした量を、考察が仮説を支える根拠に使っている。
- 解消の条件: 考察のその文に "not stable across seeds at k=5" を足す（+6 語）。あるいは倍率を外して 5.3 節の文の参照だけにする（語数は減る）。
- 自信: 高

**[minor] M8 書く研究の先行のやり方の要約が薄い（第 1 部）**
- 位置: :78 の段落。書く研究の文献は DuxSpeltz2026・Hall2024・Uto2020・Conijn2022・Conijn2025 の 5 本で、references.bib にも書く過程の打鍵の休止・バーストの系譜は見当たらない。
- なぜ問題か: JoWR の規程は "Authors should provide a detailed summary of previous approaches and make clear the gap"。書き手ごとの休止とバーストの指標の安定性や、書く活動の遷移の分析が、比べる相手として欠けている。
- 解消の条件: 付録 S1 の "Further related work" に 1 段落を足し、本文には 1 文の要約だけを置く。代わりに :81 の個人化の文献（気分・ストレス）を 1 文縮める。
- 自信: 中（読んだ範囲での不在の判断）

**[minor] M9 HMM の 10 状態が方法の本文にあるが、最終の格子に無い**
- 位置: :159 "We use HMMs with 3 and 10 hidden states (83 and 349 free parameters)" と S5 :607 "the structures are the HMM3 and the AR1 to AR3 (36 candidate pairs)"
- なぜ問題か: 読者には、10 状態が選ぶ候補に入っているように読める。Pohle の Step 1 "decide a priori on the candidate models" の明示に照らすと、候補の集合を 1 か所で言うべき。
- 解消の条件: :159 を "HMMs with 3 states (10 in Appendix S11)" の類にする（語数はほぼ同じ）。
- 自信: 中

**[nit] N1 付録の表の脚注**: :463-491 の `\footnotemark` / `\footnotemark[1]` は、形式の規程 "Only use end notes in your text (not footnotes)" に触れる。表の注を本文の段落（表の下の "Note."）にすれば解消する。
**[nit] N2 特徴量の番号が飛ぶ**: :560 は f1, f3, f4, f5, f6 で f2 が無い。由来を 1 語添えるか、番号を振り直す。
**[nit] N3 同じ概念の言い換えが揺れる**: :64 "differences that persist across sessions" と :388 "differences that carry over from earlier sessions, stable or not"（:388 は :64 を参照している）。語をそろえる。

## 4. 総合の推奨: major

- 系列モデルとしての検査（擬似残差・自分の 1 次の連鎖・他人での選択・合成の null）は手堅い。ただ抄録と序論の枠の文が、自分の結果（CS1 では利得がそろわない・合成では利得が書き手の差に反応する）より強く言い切っている（M1）。
- 推奨する比べ方は、植えた安定した差の約 1% しか回収しない。書く研究者に方法として渡すなら、その限界を推奨と同じ場所で言う必要がある（M2）。
- 持ち帰れるかは、重なる窓という特殊な記号と、CoAuthor の提案の挿入の扱いに依る。どちらも抄録・本文で見えない（M3・M4）。直しの多くは文の差し替えと付録への移しで済み、語数の上限の中で収まる。

## 5. 読めなかった範囲と注入の疑い

- 読んでいない: jowr.tex の付録のうち 534〜557 行（S2）、745〜1164 行（S9 の大部分・S10〜S15・S16 の前半）、1174 行以降（S16 の後半・S17）。references.bib は grep で 6 件を確かめただけで、全体は読んでいない。figdata は fig2_p15_joint.csv と fig2_p15_hmm3.csv の 2 件だけ読み、ar1・ar3・step の 4 件は読んでいない。接地の 3 本は上に書いた範囲だけ。
- 注入の疑い: なし（読んだ範囲に、査読者や LLM に向けた指示は見当たらなかった）。

参照したファイル:
- C:/wt/gse-paper3/papers/per-person-learning/manuscript/jowr.tex
- C:/wt/gse-paper3/papers/per-person-learning/manuscript/references.bib
- C:/wt/gse-paper3/papers/per-person-learning/manuscript/figdata/fig2_p15_joint.csv
- C:/wt/gse-paper3/papers/per-person-learning/manuscript/figdata/fig2_p15_hmm3.csv
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-1/tmp/sources/pohle.txt
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-1/tmp/sources/monaco.txt
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-1/tmp/sources/singer.txt
