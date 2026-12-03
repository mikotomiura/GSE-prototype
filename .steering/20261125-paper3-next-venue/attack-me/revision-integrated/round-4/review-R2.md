# R2（個人化した行動モデルの実務・revision-integrated round 4・対象 310b1153）
推奨: minor
接地: Saeb 2017 "the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use." / "we can split the data based on time" / "Subject identification, which we know to be relatively easy, thus replaces disease recognition"、Aalbers 2023 "we compare against the MAEs of a “naive” but person-specific baseline model." / "for 89.3% (200/224) of participants, the person-specific baseline outperformed all nomothetic models" / "Confirmatory research is required to test the robustness of ..." / "our findings have constraints on generality"
評価: a3 b3 c3 d2 e3 f3。数の写しは S16 と一致（N の M・36.4/60.8・≈342/402・ar3・65%/59%・0.217/0.223・k=15 stable 8 of 10）。
引き継ぎ: 1 一部（要旨・結論・題では伝わらない）・2 解消・3 一部（凍結・再掲しない）・4 凍結・5 凍結・6 既知・7 解消（新しい穴 m2）・8 解消していない（凍結・三重になった）
- [minor] 359 行（新）"no word rests on the largest shrinkage" と 363 行（凍結）"Some of these words are not stable across seeds or rest on the largest shrinkage" が逐語で食い違って読める。解消: 「この節の最後の文の最大の縮みの句は当てはまらない（どのセルでも過半は選ばなかった）」と明示。自信 高
- [minor] "shrinkage" の 3 つの意味（358・370 行は得から残りへ、359 行は τ=10^6、表 174 行は歩み。表は考察の shrinkage を歩みと定義するが考察の新しい文は別の意味）。解消: 358・359・370 を "the ratio of the gain to the remainder" などに、表は歩みに限るか 1 行足す。自信 高
- [minor] 題・要旨（34 行）・結論（398 行）の thirtyfold が合成での限定なし。解消: 要旨の凍結の外の文と結論に「この大きさの縮みは安定な差を植えた合成でも出た（節 4.7）」の 1 句。題は残してよい。自信 中
- [minor] 節 4.7 第 1 段落が定義の前の語（tilt・control・two-stage remainder）を使い、問いに答えを返さない。持ち帰り（強い比べの残りはこの生成で植えた差をほぼ拾わないので、残りの小ささではなく検出の限界を報告せよ＝推奨 (3)）が読者任せ。解消: 頭に答えを 1 文、推奨 (3) へ 1 句、語を先に定義。自信 高
- [minor] S16 で AR3 がほとんど差を拾わない理由が書かれず、329 行の「most synthetic writers were given τ=10^6」と食い違って読める（S16 W の τ 内訳 58/112/0/0）。τ の列が HMM3 か AR3 か不明。解消: S16 に AR3 の τ の内訳、第 1 段落に鈍さが τ によるかを 1 句。自信 中
- [minor] 加筆が三重の報告（359 の数・363 の数と語・S16）。S12 の再掲（約 50 語）と 0 次の文は S16 へ移せる（約 −90 語）。自信 中
- [nit] "Of the reading words below" → "Of the synthetic-writer words below"。自信 高
深さ: 強い比べがなぜ鈍いか（AR3 と τ）を 1〜2 文言えるかにかかる。
読んでいない: main.tex 61〜154・180〜199・405 以降、references.bib、S1〜S15、figdata、kit README。注入の疑い: なし
