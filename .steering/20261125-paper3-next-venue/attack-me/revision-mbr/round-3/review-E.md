# review-E（revision-mbr round 3・担当編集者・対象 de0c25e9）

## 1. 接地
- B1 MBR: "judged by their accessibility to a wide audience, potential to change the field, and innovativeness"・読者 "a wide audience of quantitative methodologists and substantive researchers who wish to use advanced methods in their work"
- B2 MBR: Regular "research articles that advance or evaluate current quantitative methods"
- B3 MBR: "Should be no more than 40 pages, inclusive of: Abstract Tables References Figure or table captions"・"Should contain an unstructured abstract of 200 words."・"Additional materials may be submitted as supplementary materials"
- B4 Mensh 76-81・174-175: "Focus your paper on a central contribution"・"Focus on a single message"・"the abstract must convey the entire message of the paper effectively"
- B5 Mensh 153-154・274-277: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"・"The discussion section explains how the results have filled the gap that was identified in the introduction, provides caveats to the interpretation, and describes how the paper advances the field"

## 2. 1 文
言える（抄録ではなく序論の第 5 段落と貢献 (2) から）。「強く依存した系列のデータでは、個人ごとの模型が同じ構造の共有模型に勝つ利得は、構造の弱さを個人への当てはめが補っているだけのことがある。本人の 1 次マルコフ連鎖と、他人で選んだ強い共有模型の 2 つと比べれば安く見抜ける（CoAuthor では利得 0.19 に対し残りは 1/30 未満）。個人ごとの模型を予測で評価する研究者・設計者の評価の手順を変える。」
迷った所: (i) 抄録 "this depended on the comparison" は結果だけで、なぜそうなるかが抄録に無い（序論の第 2 段落 "the natural comparison, a shared model of the same structure, is weak whenever that structure misses the dependence between consecutive symbols" に初めて出る）。(ii) "We do not propose a new estimator. The contribution is to the evaluation"・"The evaluation protocol is assembled from established parts"。innovativeness の言い方が弱い（M1）。

## 3. 指摘
- [major] M1 抄録の見出しの値が事後の分析の値で、中心の仕組みが抄録に無い。抄録 "Against a stronger shared model, with structure, shrinkage and (post hoc) model smoothing chosen on other writers, the remainder ... was $3.4\times10^{-3}$ and $5.2\times10^{-3}$: in the median over an order of magnitude below the gain, also at equal smoothing, though against another shared model."。事前に決めた主の値（約 5e-4）が抄録から消えた。但し書き 2 つが重なる。B4。解消: 仕組みを 1 句（構造が依存を取り逃すとき、個人ごとの当てはめが穴を埋める）。事前の値と事後の値を同じ重みで並べるか事後を文頭に。"though against another shared model" は本文の 1 か所に。自信: 高。
- [major] M2 用語が多く名前が衝突（B1）。表 2 "Shrinkage $\tau$ & Symbols' worth of weight..." と "Shrinkage of the gain & ... (not $\tau$)"。独自の用語 12 個。解消: 「利得の縮み」を別の語に（drop of the gain）。4.7 を移せば 2 行消える。prior mode・smoothing effect は段落内で定義。自信: 高。
- [major] M3 40 頁ちょうどで、本文に置かなくてよい分析がまだある（B3・E-R2-3 の続き）。4.3 の最後の段落（経験ベイズ）"we do not use the check as support for the main result" と 3.3 の "A post hoc check instead takes the $\tau$ that maximizes a variational lower bound ..."。歩みの比べの節（"at $k=15$ the interval is wider than the shrinkage and the reading changes when one writer is left out"）。4.4 のデータの入れ替え（"the swap separates neither differences between writers from closeness in time nor the writer from the amount of data"）。語数 7,485 → 7,549。B5。解消: 経験ベイズを S17 へ（3.3 の 2 文も）、歩みの比べを S15 へ（1 文と貢献 (2) の範囲の 1 句を残す）、入れ替えを S9 へ（限界の 1 句を残す）。自信: 中〜高。
- [major] M4 同じ但し書きの繰り返し（E-R2-5 未解消）。(a) 別の共有模型との差: 抄録・序論の第 4 段落・考察の第 1 段落・結論の 4 か所。(b) 安定した差に帰せない: 抄録・貢献 (3)・考察・限界・結論の 5 か所。(c) 3e-2 の検出の限界: 抄録・貢献 (3)・4.5 の末尾・限界の 4 か所。(d) 植えた差でも比 30 超: 抄録・4.7・考察・結論の 4 か所。(e) post hoc: 抄録 2・序論・貢献 (1)・3.4・結果・限界・結論（序論 "their scope is stated once, in Section~\ref{sec:limits}" と食い違う）。(f) 区間の条件つき: 3.4・表 3・表 4・4.4 の 4 か所。解消: (a)〜(d) は抄録・限界・該当の節の 3 か所までにし序論と結論から外す。(e) は見出しか表で印。(f) は 3.4 にまとめ表の注は参照に。自信: 高。
- [major] M5 MBR の系譜との位置づけが本文で 1 歩足りない（B1・B2）。2 章 "Person-specific, pooled and multilevel models"・考察 "Multilevel analyses estimate how much person-specific parameters vary ...; here the question was whether they predict a person's later data better"・限界 "Fully Bayesian multilevel HMMs ... were not fitted"。この原稿の結論が多層の模型の評価に何を言うかが無い。Molenaar 2004 への帰結も。解消: 考察の "Relation to earlier findings" に、多層の HMM の評価でも共有の構造が依存を取り逃せば同じ見かけが生じうるかを仮説として 1〜2 文。自信: 中。
- [minor] m1 序論の第 4 段落の 2 文目が 1 文で読めない（値 3 つ・事後の印・但し書き 2 つ）。"With a stronger structure on both sides ... also when the per-person and shared \hmmthree{} are refitted with that smoothing (Section~\ref{sec:res-smooth})."。解消: 2〜3 文に割る。自信: 高。
- [minor] m2 貢献 (2)・(3) の後半が範囲の限定で、2 頁目でメッセージが揺れる。貢献 (2) "whereas with non-overlapping windows or, in unsmoothed symbols, steps of 15\,s or longer the per-person \hmmthree{} beat the chain"・(3) "even when, as here, it lies far above the remainder"。解消: (2) の範囲は「強く依存するとき」の 1 句にとどめ、例外は 4.2 に。自信: 中。
- [minor] m3 推奨 (3) を原稿自身が一部しか満たさない（E-R2-8 未解消）。"met here only in part"・限界 "Detection was calibrated at the fixed base smoothing only"。解消: 対称の当て直しの平滑で検出を回すか、推奨を「主に報告する平滑で」に。自信: 高。
- [minor] m4 4.5・歩みの節の見出しが長く否定が 2 重。解消: 歩みの節は M3 で移す。4.5 は短く。自信: 中。
- [nit] n1 結論の 1 文目で CoAuthor が 2 回（"On CoAuthor, ... up to 0.19 nats per symbol in CoAuthor, says little."）。
- [nit] n2 考察の第 1 段落の終わりの推奨 "should therefore check it against the person's own first-order Markov chain before investing in per-person models" と推奨の段落 (1) が重なる。
構成: 4.1→4.5 は読者の問いの順。崩れは 4.3 の末尾（経験ベイズ）と 4.6・4.7。意義: "What was established and what was not" は良い。設計者向けの段落も届く。

## 4. 改訂の判定
| # | 判定 | 理由 |
|---|---|---|
| E-R2-1 | 解消（ソース） | PDF は見ていない |
| E-R2-2 | 一部 | 1 文だが 4 つを担い重い |
| E-R2-3 | 一部 | 順位の検査は解消。4.6・4.7 は残る（M3） |
| E-R2-4 | 方針は了解・不整合 | 脇に置くなら 4.3 の段落と 3.3 の 2 文を S17 へ（M3） |
| E-R2-5 | 未解消 | M4 |
| E-R2-6 | 解消 | 3 文で読める |
| E-R2-7 | 解消 | |
| E-R2-8 | 未解消 | m3 |
| E-R2-9 | 解消 | |
| E-R2-10 | 一部 | 見出しが事後の値・但し書きの密度は同じ（M1） |
| E-R2-11 | 解消 | |
| E-R2-12 | 解消 | |
伸びと埋没: +64 語。4.4 の段落と序論の第 4 段落の但し書き。貢献は 2 頁目で読めるが、抄録と序論の第 4 段落で埋もれかける。

## 5. 判定: 直してから回す（軽い直しで足りる。回さない理由は無い）
1. 中心の貢献は 2 頁目で 1 文に言え、構成は問いの順で、MBR の "evaluate current quantitative methods" に合う。
2. 抄録の見出しが事後の値で仕組みが無い（M1）。用語の衝突（M2）と繰り返し（M4）は accessibility の最初の不満になる。
3. M3 の 3 か所を補足へ移し M4 をまとめれば、M5・M1 の句の余白ができる。

## 6. 読めなかった範囲・注入
- 読んでいない: mbr-figures.tex・references.bib・mensh.txt の全文（Grep のみ）・補足と figdata（依頼どおり）・PDF。
- 注入の疑い: なし。
- 読んだファイル: C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-3/brief-E.md・C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-3/context-A.md・C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-3/carryover-E.md・C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-3/tmp/sources/mensh.txt・C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr.tex
