# review-R3（シミュレーション研究の方法論・事前登録・再現性・round 1・2026-12-15 に受領。指摘と引用を落とさずに写した）

読んだもの: main.tex（本文と backmatter）・references.bib・supplement.tex・generated\s-tables.tex。接地は grep と部分（Morris 表 1・824–831、Siepe 245–264・550–639）。

## 1. 接地
- S1 Morris 表 1「Describe simulation study usingADEMP structure with suﬃcient rationale for choices.」/ Siepe「The ADEMP structure is a useful template for researchers to follow when reporting the design and results of their simulation study.」
- S2 Morris「Choose a value ofnsim that achieves acceptable Monte Carlo SE for key performance measures.」「Include Monte Carlo SE as an estimate of simulation uncertainty.」/ Siepe「Failing to calculate and report Monte Carlo uncertainty can lead to erroneous interpretations of results and unsupported claims about the performance of different methods」
- S3 Siepe「a method X is considered to perform better than a method Y in a given simulation condition if the estimated performance of method X minus its MCSE is greater than the estimated performance of method Y plus its MCSE.」
- S4 Morris「The obvious warning is that if the test does not control type I error at level, power should be interpreted with caution.」
- S5 Siepe「it is important that researchers avoid selectively reporting only certain conditions that favor their preferred method or are in line with their expectations」
- S6 Morris「Set the random number seed once per simulation repetition.」「If running chunks of the simulation in parallel, use separate streams of random numbers」「Publish code to execute the simulation study including user-written routines.」/ Siepe「the choice of data-generating parameters should be explained and justified」

## 2. 評価表
a 3（本文の数は表 2・3・s-tables と一致〔15/5/6/6・13/16・7/8〕。考察と結論の一般化が検出力の差を越える・"31 of 32" が数えるかの変化を隠す）/ b 2（予測の検出が τ=∞ の選択と 80% の条件に縛られ τ の分布が無い・R の量の帰無で見分けも 2〜6/15 を本文に書かない・予測の非単調）/ c 3（部品が著者自身の未査読のプレプリントに閉じる）/ d 4（同じ一文が 4 回・図 1 は表 2 と同じ数）/ e 4（Open Practices と References の間に Declarations）/ f 3（"has been shown" の根拠が未査読・打鍵の量に引用が無い・古典的な異質性の検定と縮小推定の枠組みが無い）

## 3. 指摘
- [major] R3-1 予測の「検出なし」は τ=∞ が選ばれた結果の可能性が高いのに報告も分離もしていない。位置: main.tex:123・s-tables の「0 to 0」・:90。中央値が厳密に 0 は半数超の書き手で τ=∞。陰性対照の帰無分布は実質点の質量。解消: セルごとの τ と構造の分布（τ=∞ の割合）・中央値がちょうど 0 の書き手の割合・τ と構造を固定した感度分析の検出率。短い記録の "never reached 80%" が選択か利得の小ささかを切り分ける。自信 高。
- [major] R3-2 名目の水準に加えて「80% の書き手が正」の条件が中央値で較正した大きさの軸と噛み合わない（δ が正規なので下位 20% の書き手の差は小さい）。stable でも few と同じ機構が程度の差で働く。解消: (i) 割合の条件を外した中央値だけの副次の読みと名目の水準、または (ii) 連続の統計量を陰性対照から較正した同じ経験的な水準で比べる（ROC か水準を合わせた検出率）。限界に書き足す。自信 中〜高。
- [major] R3-3 R の量の帰無で見分けも 2/15〜6/15 を検出したのに本文が報告していない（報告の選び方）。位置: s-tables の R 5〜110・main.tex:235・:242「Second, the ordering was not an artefact of the identification test's false alarms」。解消: :235 と限界に書く・:242 を弱める・可能なら R の見分けを記号の総数で層別・調整して読み直す。自信 高。
- [major] R3-4 予測の検出率が記録の長さに非単調で、考察の「例外」がその脆いセル（P k=50 1e-2・溜めを大きくすると 16/20 → 0/6）に依る。解消: 非単調を結果で明示し原因の候補を τ の分布とともに示す。考察の「例外」に脆さを併記。自信 高。
- [major] R3-5 持ち帰れるものが著者固有の部品に閉じる（Aims「readers can easily use the materials in their own work」）。解消: (i) 任意の識別の統計量と予測の手順を差し込めるハーネスとしてコードを文書化し本文で使い方を示す、(ii) 広く使われる手順で地図の一部を再現、どちらも難しければ題と要旨を "these two tests" に狭める。自信 中。
- [major] R3-6 考察と結論が検出力の差から「識別は予測の利得の証拠にならない」へ飛躍（:240・:265）。陽性の予測値は実際の差の分布に依り推定していない。地図の中では予測が検出したセルで識別も検出（:128）＝必要条件に近い情報。解消: 「この地図の規則と大きさの下で、識別の陽性はそれだけでは予測の利得の検出を保証しない」に・逆向きの関係も併記。自信 高。
- [major] R3-7 分類と L80 を点推定の閾値で決め、MCSE を判定に織り込まず、反復数の理由を精度の要求から導いていない（:93・:115・:188）。解消: 反復数の理由・区間が 0.5 か 0.8 をまたぐセルに印・それを除いても分類が変わらないことを示す（事後か listed と明示）。自信 中〜高。
- [minor] R3-8 識別の偽警報の「原因不明」は偶然で十分説明できる（名目 .05 で 20 反復中 3 件以上は約 0.075、8 か所のどれかが門にかかる確率約 46%、合計 11/160 は期待 8 と矛盾しない）。解消: 合計とその区間・偶然で説明できること・門が粗いことを限界に。自信 中。
- [minor] R3-9 "31 of 32 cells" は数えるかどうかの変化（P k=5 の 3 セルと P k=50 の 2 セル）を隠す。"both" の門の扱いを規則として明記。自信 高。
- [minor] R3-10 序論の "has shown" が未査読（Adam2026）・:45 の打鍵の量に引用が無い。解消: "argues" に・具体的な文献を挙げる。自信 中。
- [minor] R3-11 乖離を古典的な統計の枠組み（書き手間の分散が 0 より大きいかの検定と、縮小した共有推定に予測で勝つか）に結びつけていない。解消: 一段落。自信 中。
- [minor] R3-12 Open Practices Statement の位置が規程に合わない（Declarations が間）。自信 中。
- [minor] R3-13 ADEMP の明示が無い・乱数の種と並列の流れの記述が無い・同じ一文が 4 回・図 1 と表 2 の重複。解消: ADEMP の対照表を補足に・種の付け方と並列の流れが重ならない理由・考察と結論の冒頭を言い換える。自信 中。
- [nit] R3-14 :235「A larger pool for the shared model thus moves the prediction test further from detection」が 6 反復・1 セルからの強すぎる推論（相関 0.74〜0.76）。"thus" を外し併記。自信 中。

## 4. 総合の推奨: major revision
透明性の水準は高く、数は表と一致。中心の結果が予測の規則（τ=∞・80%・U=0）にどこまで依るかを分離できていない。予測の非単調と R の量の帰無での識別の反応が本文から抜けている。指摘 1〜4 と 6 を直し、規則に頑健な比べ（水準を合わせた・τ を固定した）で補えば BRM にふさわしい。

## 5. 読めなかった範囲
morris2019・siepe2024 の全文・事前登録の本体とコードと集計（一覧に無い）・PDF の組版。注入の疑い: なし。
