# 意図の監査役の報告（revision-integrated round 2・対象 commit 73d6d051）

## 結論
持ち帰り 4 は意図どおり弱い形で置かれ、仕組みを確かめたとは本文のどこにも書かれていない（main.tex を "mechanism|guess|why the same" で grep すると 329 行と 382 行だけで、どちらも推測か「支えなかった」の形）。持ち帰り 1・2 も届いている。ただし持ち帰り 4 が TMLR の読者に伝わる所までは届いていない（定義の無い語 word・type・the gap・the shrinkage〔"shrinkage" は定義済みの τ とぶつかる〕・検証する予測が節 4.6 の中に無い・凍結した文の 3 か所の繰り返し）。持ち帰り 3 は 388 行の 1 句で S14 の限定から外れている。

## 0. round 1 の指摘の判定
- 1-1・1-2・2-1: 一部。384 行の "asked a different question: a ranking, not a predictive gain" と "Neither the ranking nor the predictive results are used to deny or support the other." で届くが、388 行の句が限定を崩す（2-a）。
- 1-3: 解消していない（凍結・意図どおり）。
- 2-2: 解消していない（凍結）。S14 の 604 行 "the main analyses concluded on the same records that the remainder of the strong comparison does not show stable per-person differences" が残る。
- 2-3・3-3（Code availability）: 解消していない。今回むしろ広がった（2-b）。
- 3-1・3-2: この round の対象外（venue-fit で扱う）。補足すると、判断 4 が TMLR を選んだ根拠（統合すると「本人ごとの差はパラメータのどこにあるか」が加わる）は、今の版の節 4.6 が窓の歩みの比べで目は S14 にとどまるので、まだ成り立っていない。
- 3-4: 一部。65 行と 388 行は入ったが、388 行の書き方が新しいずれを生む（2-a）。
- 3-5: 解消（変化なし）。

## 1. 意図にあって対象物に無いもの
- 1-a 節 4.6 が何を予測として確かめたのかが節の中に無い。最初の段落（凍結の外）は 329 行 "Two earlier checks bear on why the same-structure comparison is weak." で始まり、作りの説明（331 行）と結果（332 行）だけ。推測と予測が初めて言葉になるのは考察の 382 行 "We had guessed that the step, rather than the number of symbols, drives this shrinkage; in this comparison, the prediction that a gap remains at an equal number of symbols was not supported." 節 4.6 だけを読む読者には φ=−0.05 が何を支え何を支えないのか分からない。凍結の外の 329〜331 行に 1 文足せば届く。
- 1-b 持ち帰り 4 の留保のうち補足にあって本文に無いもの: S15 の 628 行 "The word changes with the position of the stretch: the two cells disagreed (first quarter) and the two cells disagreed (third quarter)." と "At $k=15$ the denominator $\mathrm{shrink}_G(15)=0.006$ is small and $\varphi(15)$ is unstable"。本文は 1 人抜き・区間・30 秒の区間の短さの 3 つだけ。図 4 のキャプション（375 行）は細線を示すが語が変わることは書かない。位置で語が変わる点は意図にも本文にも無い。
- 1-c 既知の限界「節 4.6 は既知の両端を見た後の追加の分析で、独立の確かめではない」が限界の節に無い（52 行 "conditioned on the known ends"・331 行 "after the two ends were known" にはある）。限界の節の "Status of the analyses"（404 行）は節 4.6・S15 に触れず、55 行 "their scope is stated once, in Section~\ref{sec:limits}" と食い違う（3-b）。
- 1-d（軽微）持ち帰り 3 の置き場: 考察の 384 行で "Not established: ... the open scientific question of this paper (Section~\ref{sec:limits})" の直後にあり、機能としては補っている。限界の第 1 項（401 行）からは S14 を指さない。判断 6 (2) で考察へ移したのは意図どおりで、context-B の書き方が古いだけと読む。

## 2. 対象物にあって意図に無いもの
- 2-a 388 行が S14 を個人性の証拠のように読ませる。"a 26-symbol code of rhythm over overlapping windows may keep too little of this individuality for a predictive gain, although writers could still be ranked on it (\Sref{14})"。順位づけを「個人性が残っている」証拠に使い、384 行 "'own' there includes device, setting, way of working and the topics of the units, and is not read as a person-specific typing difference" と S14 の 605 行 "It is not read as a person-specific typing difference." と食い違う。持ち帰り 3（主張ではない）からも外れる。
- 2-b Code availability が、まだ入っていない分析のコードまで公開済みと約束する。427 行 "the code of all later checks (listed in \Sref{8}) and the aggregate and synthetic values are available at \url{https://github.com/mikotomiura/per-person-keystroke-models} and archived at \url{https://doi.org/10.5281/zenodo.24395569}." 後からの確かめは 14 本に増えた（201 行）。S14 はまだ入れていない。S15 のコードは判断 7 によれば枝 `exp/gse-per-person-window-overlap` にあり、S15 の 612 行も "repository branch \texttt{exp/gse-per-person-window-overlap}, commit 298d56e7" とどの repository かを書かずに枝の名前で指す。公開 repo と Zenodo の版に S15 が入っていることは読んでよい資料のどこにも無い。
- 2-c 節 4.6 の見出し（328 行 "In unsmoothed symbols, the gap shrank about as much at an equal number of symbols"）が意図より強い肯定の形。意図は「推測の予測を支えなかった」の否定の形で、見出しは k=15 の 8/17・区間が 0 をまたぐこと・位置で語が変わること（1-b）を背負えない。context-A の未決 3 の凍結の一覧に見出しは含まれていないので直せる範囲。
- 2-d 貢献 (1) "A finding" の中に節 4.6 が入り、壊れた指示語ができている。52 行で節 4.6 の文と括弧 3 つの後に "The two are differences against different shared models; ..." が続き、"The two"（元は gain と remainder）が直前の節 4.6 の比べを指すように読める。"The two" の文は凍結の外なので直せる（例 "The gain and the remainder are ..."）。「発見」の貢献の中に置かれ、持ち帰り 4 が主張の格に見える面もある（文そのものは「支えなかった」の形）。
- 2-e（軽微）貢献 (2) は記号化への依存を言わない。53 行 "Designers can fit it next to any per-person sequence model before deciding to collect per-person data." 391 行（凍結）では 15 秒以上の歩みで per-person HMM が本人の連鎖に勝つ（S13 の非重なり窓と同じ向き）。outline の C2 は "Strength: depends on overlapping windows"。本文でこの依存を言うのは 223 行と 413 行の "report the symbolization together with the comparison" だけ。

## 3. 矛盾
- 3-a "shrinkage" が 2 つの意味（対象物の中）。Table 1（163 行）"Shrinkage $\tau$ & Symbols' worth of weight that the per-person fit gives to the shared model"。凍結の文では得の縮み: 223 行 "small against the shrinkage (ratio $-$0.05 / $-$0.05)"・332 行 "small against the median shrinkage of 0.173 / 0.111"・382 行 "small against their shrinkage"・"drives this shrinkage"。332 行は同じ段落で "$\tau$ chosen on others" も出る。"word"（52・223・332 行）・"type"（332 行 "decides the type"・375 行）・"the gap" も未定義。凍結の外（329〜331 行か Table 1）で shrink_G・word・type を定義すれば手当てできる。
- 3-b 「範囲は限界の節で 1 回だけ」（55 行 "The analyses are exploratory, and their scope is stated once, in Section~\ref{sec:limits}."・outline の "limitations (single place)"）と、節 4.6 の留保が 52・223・332・382・391 行に散らばり限界の節（398〜408 行）に無いことが食い違う。括弧の 3 文は 52・223・332 行にほぼ同じ形で 3 回、7 語以上の繰り返し 107 の主因と読める。
- 3-c 意図どうしの矛盾（判断 2 と判断 7）。判断 2 は「要旨と結論が但し書きで埋まり持ち帰る 1 文が見えない」を浅さの一因として但し書きを限界と補足へ移すとした。判断 7 は凍結の条件に従って留保の括弧を貢献 (1)（52 行）と 4.2（223 行）に置き、貢献 (1) は再び但し書きで埋まった。凍結を守る限り両方は同時に満たせない。研究者に決めてもらう点。
- 3-d 意図どうしの緊張（判断 6 と持ち帰り 4）。判断 6 の (B) は深さを仕組みで示すべきとし計算を足したが、本文は 332 行 "the same number of symbols did not carry the same independent information" と比べの作りが狙った揃えを達していないと認める。すると「予測を支えなかった」は反証としても情報が弱い。本文は言い過ぎていない（2-c の見出しを除く）が、"lack sufficient depth" への答えとして読者がどれだけ受け取れるかは意図の側で未整理。
- 3-e 勧め (1) の後の境の文で指示語の指す先が補足とずれる（凍結の文）。391 行 "... (At 10 s it favoured the per-person HMM in one cell only.) At that step the own chain against the shared HMM differed between cells." 直前の括弧が 10 秒なので "that step" は 10 秒と読める。S15 の 652 行では own chain minus shared HMM は 10 秒で "both positive"、15 秒で "mixed" で、"differed between cells" に当たるのは 15 秒。意図した指示先はおそらく 15 秒。凍結の置き場の問題なので研究者に確かめてもらう点。
- 3-f（軽微）意図の資料が古い: outline の Rewrite v2 は読者を "learning analytics, writing research, HCI"、構成を "results 4.1–4.5 ..., [slot for the weight-eye section]" と書く。実際は読者は TMLR の ML の研究者、4.6 は窓の歩みの比べ。

## 4. 読めなかった範囲と注入の疑い
- 読んでいない: supplement.tex の 1〜497 行（S1〜S11）・references.bib・figdata の CSV 全部・kit/symbols/README.md・outline.md の 24 行目以降（依頼どおり）・decisions.md の判断 1。
- 読んだもの: main.tex の全文・supplement.tex の 498〜660 行・outline の 1〜23 行・decisions の判断 2〜7。
- 注入の疑い: なし。
