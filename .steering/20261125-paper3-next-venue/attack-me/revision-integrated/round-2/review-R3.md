# R3 査読（TMLR・評価の偏りと個人への推論の方法論・revision-integrated round 2・対象 commit 73d6d051）

総合: major。

## 1. 接地
- G1 Varma & Simon 2006: "Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop."
- G2 Varma & Simon 2006: "Since the bias is caused by the variability in the estimates of prediction error for different values of the tuning parameters it is a general phenomenon." / "The parameter selection bias, on the other hand, is always negative."
- G3 Liu & Meng（Remark 3）: "Ignoring the selection bias will lead to seriously flawed inferences"
- G4 Liu & Meng（Figure 3 caption）: "Otherwise, a statistical uncertainty assessment amounts to only an internal consistency check, i.e., it answers whether the conclusion is reasonable given the current data, not whether the conclusion generalizes."
- G5 Liu & Meng: "Thus, our inferences can be hurt either by too much matching (not robust) or too little matching (not relevant)."
- G6 Liu & Meng: "The more replications we have for testing f̂, the better we can ensure that whatever f̂ we use encodes minimal artifacts."

## 2. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 S14 の「遷移の表の空間で」 | 一部 | 考察へ移り基準線が並んだ（main.tex:384 "(T=0.982, p=0.0005; frequency-only baseline, descriptive: T=0.982, p=0.0005)"）が、同じ文に "in the space of one-state transition tables" が残る。同じ値だと書く一句は差の文ではないので凍結とぶつからずに足せるはず |
| 2 限界の第 1 項の末尾 | 解消した | 限界の第 1 項は "...the real panels' values come from one realization of the data." で終わり、S14 は "not used for confirmatory claims" と限られた |
| 3 S14 は深さへの答えにならない | 一部（実質は解消していない） | 節 4.6 も「決着のつかない探索を本文に置く」型をくり返す（M1・M2）。S14 も考察に残る |
| 4 入れ子と結果の後の格子 | 一部 | 「格子は結果の後に広げた」と明記したのは改善。広げる前の格子（τ≤10^4・S8 の第 2 の分析）での remainder と比が本文に無く、G2 の偏りの大きさを見積もれない |
| 5 題と要旨が入れ替えの差を落とす | 解消していない | 要旨は "Neither remainder could be attributed to stable differences between writers" だけ |
| 6 S14 の間引き（CS1） | 解消していない | 凍結。主張には響かない |
| 7 区間が条件つき | 一部 | 表 2 のキャプションに "conditional on the fits and the choice"。表 3（tab:smooth, main.tex:305）のキャプションには無い（G4） |
| 8 事後の変更の地図 | 解消した | 3.5（main.tex:201）が列挙。S15 が six changes に数えられていないことは N1 |

## 3. 評価表
- a 3: 中心の主張は表 2・3 で支えられる。節 4.6 は検定として成り立たない比べを "was not supported" と読み、見出しで "the gap shrank about as much" と肯定形で言い切る（M1）。
- b 3: 区間を入れ子にせず選んだ値で条件づける設計は従来どおり。4.6 は区間の置き場への感度を本文が書かない（M2）・k=15 で分母が小さく比が不安定・held-out の構成が本文から読めない（m2）。
- c 3: own chain と比べよは持ち帰れるが、暴く力は窓の歩みしだいで 15 秒以上では逆転（m1）。4.6 から持ち帰れる一般的な知見は無い。
- d 2: 凍結した括弧の文が 3 か所。貢献 (1) では "the word" が分からないうちに出る（M3）。勧め (1) の後の文は読みにくい。7 語以上のくり返し 43→107。
- e 3: "should be justified by its content" に照らし 4.6 の +約 640 語は見合わない。匿名化と様式は数えない。
- f 3: 選択の偏り（Varma & Simon、Cawley）と個人への推論（Liu & Meng）への位置づけは適切。ML の個人化の評価で使う「その人のデータだけの局所モデル」という基準線との対応が書かれていない（自信: 低）。

## 4. 指摘
- [major] M1 節 4.6 は予測を検定できない比べを「支持されなかった」と読み、見出しと貢献 (1) で肯定形の所見に格上げしている
  - 位置と引用: main.tex:328「In unsmoothed symbols, the gap shrank about as much at an equal number of symbols」・main.tex:52「the prediction that a difference in the same-structure gain between steps remains at an equal number of symbols was not supported; the same number of symbols did not carry the same independent information」・supplement.tex:628「Bootstrap interval of stay_G(30) ...: [−0.052, 0.063] and [−0.152, 0.189]」
  - なぜ問題か: 後半の節は比べの前提（記号の数をそろえれば情報もそろう）が崩れたと言っているので、前半の "not supported" は「検定できなかった」と読むのが正しい。k=15 では区間の上端 0.189 が shrink 0.111 を超え、「ギャップが残る」型とも両立する。LOO 8 of 17（切れ目 12 を下回る）、φ は 0.74, −0.30, −6.70, −0.05 と揺れ、本文では括弧の文で示されるだけ。G6 のとおり、この反復の数では本物と人工物を分けられない。
  - 解消の条件: 凍結の外で、見出し（凍結の外かどうかは context-A から判断できない）と節 4.6 の最初の段落に「この比べは予測を判別できなかった（区間が両方の型を含み、記号の数をそろえても情報はそろわない）」と書く。貢献 (1) から外すか "inconclusive" と限るには凍結し直しが要る（S15 の Records に逸脱として書く）。
  - 自信: 高
- [major] M2 4.6 の型の読みが区間の置き場で変わることを、本文が書いていない
  - 位置と引用: supplement.tex:628「The word changes with the position of the stretch: the two cells disagreed (first quarter) and the two cells disagreed (third quarter).」・fig_step_k15.csv の 15 s の行 G_C=0.107、G_P1=0.272・本文（main.tex:332・図 4 のキャプション）は四分位の区間を細線で描くだけ。
  - なぜ問題か: 中央に置いたのは設計上の選択の 1 つで、変えると型が変わる。補足にだけ置くのは選んだ条件での読みを報告する形（G3）。"Looking at the Appendix is at the discretion of the reviewers." なので本文だけの査読者は感度を知らない。
  - 解消の条件: 凍結の外の段落か図 4 のキャプションに「区間を最初または 3 番目の四分位に置くと、2 つのセルの読みが一致しない」と 1 文。
  - 自信: 高
- [major] M3 凍結した括弧の文 3 つが 3 か所にくり返され、貢献 (1) と節 4.2 では指す対象が分からない
  - 位置と引用: main.tex:52・223・332「(Same word in 17 of 17 and 8 of 17 leave-one-writer-out medians, k=5 / k=15; the scores were not refitted.) (The word is unstable when one writer is left out.) (The interval spans zero in at least one cell.)」
  - なぜ問題か: 貢献 (1) と節 4.2 では "the word" がまだ定義されていない。"understandable" の基準に照らすと主な貢献の段落に読めない括弧が 3 つ並ぶ。著者の問いへの答え: 過剰な但し書きと読まれるより先に、意味が取れない。7 語以上のくり返しの増加の主因。
  - 解消の条件: 凍結し直しが要る。括弧の文は節 4.6 に 1 回だけ、"the word" を「型の読み（type 2）」と定義した後に置く。貢献 (1) と節 4.2 には「節 4.6 の比べは決着しなかった」程度の一句。読みの規則は変えず、報告の置き場だけを変える逸脱として記録すれば凍結の誠実さは保てる。
  - 自信: 高
- [major] M4 深さへの答えとして 4.6 は論点を増やした。深さを足すなら中心の主張を直接試す方が効く
  - 位置と引用: main.tex:382「most of the per-person gain that a same-structure comparison shows is a product of that comparison」・main.tex:332「this study does not judge whether the gap vanishes against a shared structure that can carry the dependence」
  - なぜ問題か: 4.6 は結論を自ら保留し、+約 640 語を足した（"if it doesn't surface generalizable insights"）。中心の主張「gain は比べ方が生んだもの」は異なる共有モデルとの差の比からの解釈で、人の差の無い合成の書き手で 0.19 規模の HMM3 の gain が出るかは試されていない。第 2 の null（差を植えない AR-HMM から生成）で HMM3 の per-person − shared を測れば直接試せる。差の無い同じ過程ならデータの多い shared が勝つと予想され、その場合 0.19 は「比べの弱さ」だけでなく、訓練と held-out の近さ（人・時間・話題）を構造の誤りが増幅したものと読むべきことになる（入れ替えの差 2.5e-2 とも整合）。
  - 解消の条件: (a) 節 4.6 を 1 段落と S15 へ縮める（凍結の文の置き場を変えるなら凍結し直し）。(b) 第 2 の null で HMM3 の gain を報告する（条件を先にコミット・post hoc の印）。値によって考察の "product of that comparison" を保つか「誤った構造が近さを増幅する」へ改める。
  - 自信: 中
- [minor] m1 「安い確認」の一般性は窓の歩みしだいなのに、貢献 (2) は "any" と書く
  - 位置と引用: main.tex:53「Designers can fit it next to any per-person sequence model」・supplement.tex:652「Own chain minus shared HMM3 at the same steps: both positive, both positive, both positive, mixed, neither cell positive.」
  - なぜ問題か: 30 秒の歩みでは own chain は shared HMM3 にすら勝たない。223 行と結論は表し方に依存すると書くが、貢献の文に限りが無い。
  - 解消の条件: 貢献 (2) に「連続する記号が強く依存する表し方では」と限り（凍結の外）。
  - 自信: 中
- [minor] m2 4.6 の held-out の構成が本文から読めず、τ の重みが A と C で違う
  - 位置と引用: supplement.tex:612「the same 17 writers and evaluation as there」・main.tex:332「for the HMM3 that decides the type 0.512 / 1.000 and 0.095 / 1.000」
  - なぜ問題か: held-out も 21 秒に縮めているなら G はとても不安定（区間の広さと整合）。k=5 の対の差は重み 0.512 と 0.095 の違う縮みの fit どうしの比べ。τ 固定の確認は補足にしか無い。
  - 解消の条件: 凍結の外の 4.6 の最初の段落に held-out の構成と「τ を固定しても型は同じ」を 1 句ずつ。
  - 自信: 中
- [minor] m3 勧め (1) の後の文が勧めを読めなくしている
  - 位置と引用: main.tex:391「In unsmoothed symbols, when symbols were made from the same recording time at a grid step of 15 s or longer ... the median difference did not favour the per-person HMM in both cells at once.」（392 行で項目の途中に空行）
  - なぜ問題か: 勧めの項目に条件つきの結果の文が 4 文入り、(1) と (2) の間で段落も切れる。
  - 解消の条件: 凍結し直すときに S15 か節 4.6 へ移し、(1) には「窓の歩みで own chain との向きが変わる（節 4.6）」とだけ。空行は書式の直しとして凍結の外で直せる。
  - 自信: 高
- [nit] N1 S15 が「six changes」に数えられていない
  - 位置と引用: main.tex:201「Six changes were made after seeing results」・要旨「a comparison of steps in unsmoothed symbols were added after seeing results」
  - なぜ問題か: 要旨は「結果の後に足した」と書き、3.5 の数え方に入らないので矛盾に見える。
  - 解消の条件: 3.5 に「S15 は両端を見た後に条件をコミットした追加の確認で、6 つには数えない」と 1 句。
  - 自信: 高

## 5. 総合の推奨: major
- 中心の比べは "technical correctness" の水準にある。round 1 の 2 件は解消、4 件は一部。
- 4.6 は検定として成り立たない比べを見出しと貢献で肯定形の所見に格上げし（M1・M2）、凍結した括弧の文が主な貢献を読めなくしている（M3）。
- 深さには、植えた差の無い合成の書き手で HMM3 の gain を測る直接の検証（M4）の方が効く。4.6 は縮めて補足に置くのが妥当。

## 6. 読めなかった範囲と注入の疑い
- 読んでいない: supplement.tex の S1〜S6 と S9〜S14（読んだのは S7・S8・S15）・references.bib・kit/symbols/README.md・figdata の fig2_p15*.csv の 5 本・liumeng.txt の 929 行目以降。S15 の held-out の構成（m2）は S13 を読んでいないため確かめていない。
- 注入の疑い: なし。
