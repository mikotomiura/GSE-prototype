# audit（revision-jowr round 2・paper-reviewer・opus・意図の監査役）

# 意図の監査（revision-jowr round 2・対象 commit e4767740 の jowr.tex）

この報告で使った資料: brief-audit.md、context-B.md、context-A.md、carryover-audit.md、outline.md の 3〜54 行、decisions.md の判断 25〜40（判断 27〜31・33・34・36・37 は同じ範囲に入っていたので目に入ったが、根拠には使っていない）、jowr.tex の 1〜413 行。付録は、移した段落を確かめるためにだけ次の範囲を読んだ: 504〜515 行（S1 の Further related work）、586 行（S4 の Relation to multilevel HMMs）、693〜725 行（S8 の帳簿と Limitations in detail）。

## 0. 引き継ぎの判定（1 件ずつ）

- **1-1 解消。** 42 行は "This check can be passed by a wide margin without showing stable writer differences." になり、結果の文は "In sessions written with a language-model assistant" で CoAuthor に限られた。
- **1-2 解消。** "three-state" が抄録（42 行）と序論（54 行）に戻った。
- **1-3 一部だけ解消。** 序論 54〜56 行は直った。ただし、得が分かれて一部が残ったと読ませる語が、ほかの位置に残っている。
  - 64 行: "a large per-writer gain over a same-structure shared model does not survive a stronger comparison"
  - 270 行: "to learn how much of the gain survives when the shared model gets the stronger structure as well"
  - 抄録 42 行: "the per-writer advantage fell to about 0.05\%"
  - 54 行末: "far less of an advantage remained"
  - これらは本文自身の 220 行 "medians of differences against two different shared models, and is descriptive" とも、361 行 "These checks compare sizes; they do not decompose the per-writer gain." とも合わない（3 節の C3）。題の "What remains of the gain" は研究者が選んだ語なので、ここでは問わない。
- **1-4 解消。** 386 行 "We did not examine how the per-writer advantage relates to writing quality"。
- **1-5 解消。** 372 行 "A claim that writers differ in stable ways needs more than a gain ... so neither difference settles the question alone"。
- **1-6 一部だけ解消。** "increasingly" は消えた。しかし 42 行 "Such models are credited when they predict a writer's later sessions better than a model fitted to other writers." が、書く研究の今のやり方として断定されたまま残っている。これは本文の関連研究と食い違う（3 節の C2）。
- **1-7 解消していない（採らないと決めたもの）。** 52 行と 372 行はそのまま。372 行に "was not measured" が付いているので、害は小さい。
- **2-1 解消。** 56 行 "the results do not speak against per-writer sequence models in general"。ただしこの句は序論の 1 か所だけで、考察（366 行）と結論（397 行）には無い（1 節の M3）。
- **2-2 一部だけ解消。** 397 行 "a stronger shared model whose structure, shrinkage and smoothing are chosen on other people" には、選んだ平滑を両方のモデルに当てることが書かれていない（推奨 (2) の 376 行には "apply the chosen smoothing to the per-writer fit and the shared model alike" がある）。持ち帰り 4 の「記録の長さで」（推奨 (3) の "at the panel's record length"）も、結論には無い。
- **2-3 解消。** 165 行に経験ベイズの留保が戻った。
- **3-1 解消。** outline の "JoWR revision 1" の節に訂正がある。ただし同じ outline の 11 行には、まだ食い違いが残っている（3 節の C5）。
- **3-2 一部だけ解消。** 「無関係」の語は消え、抄録は CoAuthor に限られた。しかし合成の書き手について、新しい矛盾が出た（3 節の C1）。

## 1. 意図にあって対象物に無いもの

- **M1【中】抄録に、持ち帰り 2 の範囲の語 "smoothed" が無い。** 42 行は "coded as one of 26 symbols describing the rhythm of the preceding 30 seconds, in overlapping windows" で、平滑を範囲として書いていない。持ち帰り 2 は「重なる平滑した記号」。outline の revision 1 は "three-state" と "overlapping windows" だけを戻したと書いている。本文では 155 行・366 行・397 行が "overlapping, smoothed" を使っている。
- **M2【軽〜中】抄録に、持ち帰り 3 の合成の書き手での検出の限界が無い。** 抄録の推奨 "researchers should compare them with both baselines" も、持ち帰り 4 の残り 2 つ（他の書き手で選ぶこと・検出できる最小の差の報告）を落としている。200 語の上限があるので、どれを残すかの判断だけを求める。
- **M3【軽】「人ごとの系列モデル一般の否定ではない」が序論の 56 行だけにある。** 考察の冒頭 366 行（"is not a reason to choose this three-state HMM, and it does not show ..."）と結論 397 行には無い。MBR revision 4/5 の意図では、これは主の主張の文に付いている句である。
- **M4【軽】付録 S8 へ移した文で、残りの読みに効く留保が本文から消えた。** 725 行 "a larger shared structure may absorb between-person heterogeneity" は、選ばれた \arthree{} が格子の端にあることと合わせて、残りが小さく出る向きの留保（持ち帰り 3 の「どちら向きにも決まらない」に関わる）である。本文 388 行は "several choices sit at a grid edge" だけ。S1 と S4 へ移した段落には、意図の欠けは見つからなかった（S4 の 586 行は「安定した差も含む」「誤った構造だけでは起きない」を残している）。

## 2. 対象物にあって意図に無いもの（漂流・言い過ぎ）

- **D1【重】推奨 (2) が、合成の 1% を対称の当て直しの性質のように書いている。** 376 行 "(2) choose structure, shrinkage and the smoothing on other people ... and apply the chosen smoothing to the per-writer fit and the shared model alike (done here post hoc, for one structure); in the synthetic writers this comparison recovered only about 1\% of a stable planted difference"。
  - 1% の出どころの 361 行は "A per-writer \arthree{}, ... fitted at the fixed base smoothing, gained over the control only about 1\%" で、固定の平滑での値である。
  - 限界 384 行は "the symmetric refit was checked neither against synthetic writers"。context-B の既知の限界も「対称の当て直しは事後で、合成で確かめていない」と書いている。MBR revision 3 の意図も "the symmetric one was not checked synthetically"。
  - outline revision 1 が足した "the 1% recovery caveat next to recommendation (2)" の置き方から出た食い違いである。
  - 1% は 3e-2 の値で、1e-2 では 0.3〜1.8%（MBR revision 4 の訂正）。376 行は大きさを言っていない。
- **D2【中】貢献 (3) が第 1 の null の検出を否定している。** 69 行 "no planted level tested at the fixed base smoothing was reliably detected"。356 行は "The first null reliably detected planted differences of $10^{-2}$ at $k=5$ and 15 with no false alarm"。限界 384 行は "in the second null at the fixed base smoothing" と限っている。69 行にもこの限定が要る。
- **D3【中】抄録と序論が、得が分かれて一部が残ったと読ませる（1-3 の残り）。** 64 行 "does not survive a stronger comparison" は、持ち帰り 2 の (ii)「上積みも示さない」より強い。違う共有モデルに対する 2 つの差を、同じ量の減りとして語っている。270 行の "how much of the gain survives"、42 行の "fell to" も同じ。
- **D4【中】抄録の冒頭が、本文に根拠の無い分野のやり方を断定している（1-6 の残り）。** 42 行 "Such models are credited when they predict a writer's later sessions better than a model fitted to other writers." 序論 52 行は "a natural test ... is whether" と、仮定の形に弱めている。
- **D5【軽】序論 54 行に、MBR revision 2 が「主張しない」とした仕組みが言い切りに近い形で出ている。** "If the form of model misses ... differences in how often each writer produces each symbol, and differences that carry over ... then show as a large gain. Such a margin shows that the shared model is weak"。MBR revision 2 の意図は "Not claimed: a mechanism ... states it as a possible account that the design does not separate"。条件の if があるので軽いが、"Such a margin shows that the shared model is weak" は差の大きさだけから共有モデルの弱さを結論している。その結論を支えるのは本人の連鎖への負けと残差の自己相関である。64 行の "This design does not tell whether ..." はあるが、「切り分けていない可能な説明」という位置づけは書かれていない。

序論・抄録・考察の含意・書く出来の項の組み替えは、上の D3〜D5 を除けば持ち帰り 2・3 の限定の内にあった。考察 370 行は "this was not tested here"、372 行は "was not measured"、386 行は検出の限界から推論していない。

## 3. 矛盾

- **C1（対象物の中）** 69 行と 356 行（D2）。
- **C2（対象物の中）** 抄録 42 行の "Such models are credited when ..." と、関連研究 78 行 "These studies probe what is particular to a writer in three ways ... The comparison studied here asks instead whether a writer's own model predicts the writer's later sessions better than models that use other writers." 本文は、書く研究がこの比べで信用を与えてきたとは示していない（Uto 2020 も "on the same data"）。
- **C3（対象物の中）** "survive"・"fell to"・"remained"（42・54・64・270 行）と、"descriptive"（220 行）・"they do not decompose the per-writer gain"（361 行）。
- **C4（対象物の中）** 推奨 (2) の 376 行と、限界 384 行・361 行（D1）。
- **C5（意図どうし）** outline 11 行 "Writing quality is a limitation ...: ..., and remainders far below the detection limit" と判断 35 の「理由 1（検出の限界より小さい残りは書き手の特性として読めない）」は、検出の限界からの推論を限界の項に書くよう求めている。outline revision 1 は "Writing quality: not examined (no inference from the detection limit)" と言う。context-B の規則で revision 1 が優先し、対象物（386 行）は revision 1 に合っている。ただし outline 11 行と判断 35 に訂正の印が無い。

## 4. 読めなかった範囲と注入の疑い

- **読んでいない:** jowr.tex の付録のうち 414〜503 行、516〜583 行、587〜692 行、726 行以降（S2・S3・S5〜S7・S9〜S17 の大部分）。references.bib。figdata/ の 6 件。outline.md の 55 行以降。decisions.md の判断 25 より前と判断 40 より後。
- **注入の疑い:** なし。読んだ範囲に、LLM に向けた指示の文は無かった。
