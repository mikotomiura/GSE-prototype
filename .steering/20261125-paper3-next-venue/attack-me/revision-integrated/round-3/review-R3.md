# R3（評価の偏りと個人への推論・revision-integrated round 3・対象 f1ef5084）
推奨: major
接地: Varma & Simon 2006 "all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop" / "With "null" and "non null" ... data, we also tested a nested CV procedure" / "The total bias ... is what must be kept in mind when interpreting error estimates"、Liu & Meng 2016 "The degree of individualization should therefore scale with the reliability of our model" / "Our original estimates for the selected markers likely overstate their impact" / "the matching has no value added"
引き継ぎ: M1 一部（貢献 (1) の finding に歩みの not supported が残る）・M2 解消・M3 一部（留保の句が 52・226・335・337・354・368 行）・M4 解消（使い方が M-A）・m1 解消・m2 一部（4.6 の τ の選び場所が読めない）・m3 解消・N1 解消
評価: a2 b3 c3 d2 e3 f4
- [major] M-A S16 の合成が題・考察・結論の says little / vanishes の読みと食い違い、最も情報のある数が本文に無い（398 行・368 行・740 行・ar3 0.009/0.011・N 5.8e-5）。比は差の不在を診断しない。解消: 凍結の外に 1〜2 文（N でほぼ 0・W で比 36〜61・比は差の不在を示さない）。題・考察の第 1 文・結論を弱める（考察の第 1 文は凍結し直し）。自信 中
- [major] M-B 節 4.7 は読みを宣言的に放棄し、深さへの答えになっていない（361 行・659 行）。解消: 問いを 1 つ（同じ構造の得は何に反応する量か）にし、N/I/W の数・0 次 0.217/0.223・GF>0 を本文に。置けないなら S16 へ移し 2 文の要約。自信 中
- [major] M-C 凍結の文 "rest on the largest shrinkage" が S16 と食い違う（705 行 "In no cell did most writers choose the largest shrinkage"・744 行 (ii)）。解消: 凍結の外に 1 文。自信 高
- [minor] m-A 傾けの比をばらつきなしで語る（φ の区間・GF>0）。自信 高
- [minor] m-B 考察の第 1 文の根拠（thirtyfold）が貢献 (1)（own chain）と違う。自信 中
- [minor] m-C 4.6 の留保句の繰り返しと事後の 2 節の長さ。自信 中
- [minor] m-D S14〜S16 のコード未公開。自信 高
- [minor] m-E 要旨の "Two further checks..." が中身ゼロ・"built to mimic the real smoothing effect" は 2.4 倍のずれと合わない（mimic は凍結の外）。自信 中
- [nit] 4.7 の見出しと最初の段（shuffle の確かめ）・4.5 の "given τ=10^6" と S16 の "No writer chose 10^6" の区別
- [nit] figdata の CSV 名の一覧のずれ
読んでいない: S1〜S15、references.bib、figdata、kit README、Liu & Meng は一部。注入の疑い: なし
