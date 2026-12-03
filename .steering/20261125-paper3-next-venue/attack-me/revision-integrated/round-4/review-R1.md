# R1（系列モデルの方法論・revision-integrated round 4・対象 310b1153）
推奨: minor
接地: Singer 2014 "the complexity of higher order models grows faster than their utility" / "choosing the model with the highest likelihood is biased towards models with more parameters. ..."、Pohle 2017 "When neglecting these features in the formulation of an HMM, then additional states may be able to capture this ignored data structure" / "it is probably not possible to design a one-size-fits-all formal selection method"、Monaco 2018 "a Monte Carlo goodness of fit test is performed" / "parameter smoothing, which acts as a kind of regularization and avoids overfitting"
評価: a4 b4 c3 d3 e4 f4。S16 からの写しは照らした範囲で誤りなし（5.8e-5/5.2e-5・36.4/60.8・340/400・0.009/0.011・0.65/0.59・区間・0.217/0.223・0.188/0.165）。
引き継ぎ: M1 解消（本文の限定として。題は得の事実を言うだけで足りる）・M2 一部（凍結の語 "at least half as large" と区間のつなぎが無い）・m1 一部（問いに答えていない）・m2 解消（359 と 363 行の見え方は残る）・m3 既知・m4 凍結・n1 凍結・n2 解消。
- [minor] "shrinkage" が節 4.7 で 3 つ目の意味（358 見出し・359・370 行は得と残りの比、359 行 "largest shrinkage" は τ、表 163・174 行は τ と歩み）。解消: 凍結の外の 3 か所を "the gain-to-remainder ratio" などに、または表に 1 行。自信 高
- [minor] 第 1 段落が確かめの説明（361 行）の前に数を出す。"two-stage remainder" が未定義（359・370 行だけ）。解消: 第 1 段落を凍結の第 2・第 3 段落の後へ移して締めにし、冒頭は問いと earlier check だけ。"remainder" に揃える。自信 中（段落の順の入れ替えを凍結の置き場の規則が許すかは著者の判断）
- [minor] 凍結の語 "at least half as large"（363 行）と区間 [−0.23, 0.81] のつなぎが無い。解消: 凍結の外に「語は点の中央値の帯で、区間はどの帯も支えない」の 1 句。自信 高
- [minor] 節 4.7 が立てた問い（何に反応するか）に答えていない。材料（N≈0・実データ 0.188・0 次 0.217・残り 5.5e-4）はそろっている。Pohle の基準で、仮説として 1 文（例: 得は合成では差のある時にだけ現れ、実データでは 0 次の得より小さい。得が頻度の差に反応し文脈を持つ共有モデルがそれを吸うことと矛盾しないが検定していない）。数の一部を S16 へ移して相殺。自信 中
- [nit] "Of the reading words below" に種を持たない傾けの語も入る → "Of the words for the synthetic writers below"。自信 高
- [nit] 359 行 "no word rests on the largest shrinkage" と 363 行の凍結の選言。規則による選言である旨の注。自信 中
- [nit] "Gain" の範囲（表 169 行は HMM3 に固定）と 359 行の 0 次・AR3 の "gained"。自信 中
著者の問い: 題は残してよい。+293 語は限定は見合うが第 1 段落の数が多い。数の約半分を S16 へ移せば増分は 150 語前後。
読んでいない: main.tex 59–153・179–325、S1〜S15（S15 末尾と S16 は読んだ）、references.bib、figdata、kit README。注入の疑い: なし。注: tmp/sources の Grep の出力に許可の外の aalbers・liumeng・mensh の行が出たが根拠に使っていない。
