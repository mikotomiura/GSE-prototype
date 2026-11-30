# 査読 R2（TMLR・個人化した行動モデルの実務の立場・revision-integrated round 2・対象 commit 73d6d051）

総合: major。

## 1. 接地
- G1（本人の素朴な基準線と比べる）Aalbers「To evaluate if our models perform better than random guessing, we compare against the MAEs of a "naive" but person-specific baseline model. This "naive" baseline model always predicts an individual's average level of stress.」
- G2（個人化の得は比べる相手しだい）Aalbers「for 89.3% (200/224) of participants, the person-specific baseline outperformed all nomothetic models」「for 80.4% (180/224) of participants at least one of the idiographic models outperformed the person-specific baseline」
- G3（評価の分け方を使い方の場面に合わせる）Saeb「for this procedure to be meaningful, the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use」「if the goal is prognosis, i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time」
- G4（本人の識別を目的の得と取り違えない）Saeb「Subject identification, which we know to be relatively easy, thus replaces disease recognition, which we know to be hard.」
- G5（探索の結果は確認の研究へ）Aalbers「a confirmatory approach would be to test a small number of (preregistered) hypotheses」
- G6 Saeb「Proper validation helps to estimate the true predictive power of machine learning algorithms」

## 2. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 | 解消した | main.tex 384 行で考察へ移り限定が付いた（「The check does not separate stable differences from closeness in time; `own' there includes device, setting, way of working ... Neither the ranking nor the predictive results are used to deny or support the other.」） |
| 2 | 一部 | 計算は足されたが、節 4.6 は識別できるのに予測が良くならない理由を説明せず、中心の主張（AR-HMM の remainder）にも届かない（332 行「this study does not judge whether the gap vanishes against a shared structure that can carry the dependence」） |
| 3 | 一部 | 116 行「they were not used in this paper and remain available for a confirmatory test」。確認の計算は無い（G5） |
| 4 | 解消した | 52 行「The two are differences against different shared models; ... the gain mostly measures how weak the same-structure shared model is.」 |
| 5 | 一部 | 384 行で T と p を並べた（「frequency-only baseline, descriptive: $T=0.982$, $p=0.0005$」）。同じ数が並ぶだけで意味が残らない（凍結は認める） |
| 6 | 解消していない | 本人の 0 次の基準線は本文の主な比べに無い（方針として承知・再掲しない） |
| 7 | 一部（後退あり） | Table 2 は入ったが、節 4.6 が新しい語（"word"・"type 2"・"construction check"・shrink／stay・column A/C・"the known ends"）を足し、表に無い（m3） |
| 8 | 解消した | 題は一致 |

"lack sufficient depth": 一部。節 4.6 は機構の問いに向けた計算だが、結果は型 2 の非支持で k=15 では不安定、しかも中心の主張と別の問い（HMM の gain が非重複窓で縮む理由）に答えている。深くなったのではなく分岐が 1 本増えた。TMLR は "technical correctness over subjective significance" なので深さそのものは致命的ではないが、"clearly communicate what it has found ... and what readers can learn" を節 4.6 は弱めた。

## 3. 評価表
- a 3/5: 中核は表 1・3 とよく一致。節 4.6 の見出しと貢献 (1) の句が k=15 で不安定な型を断定の形で掲げる（M1）。
- b 3/5: 節 4.6 の比べの片側は 21 秒の連続区間で、定数の系列 16.5%・エントロピー 1.23 対 1.73。同じ記号数は同じ情報量でない（本文も認める）。読みの規則は合成で確かめていない。
- c 3/5: 「own chain を横に置け」「smoothing も他人で選び両側に当てよ」は使える。勧め (1) の後の文は 15 秒以上の歩みで own chain が負けることを示すが、貢献 (2) の側がそれを書かない（m1）。
- d 2/5: +828 語・7 語以上の繰り返し 43→107。凍結の括弧の文 3 つが 3 か所（52・223・332 行）、うち 2 か所は節 4.6 の外。図 4 の下段は 10 本の線。
- e 3/5: "understandable to TMLR's (human) audience" に対し未定義の "word" が貢献に出る。"length should be justified by its content" に照らし節 4.6 の長さは寄与に見合わない。
- f 4/5: Aalbers・Saeb・DeMasi・Uto・Monaco の扱いは適切。388 行で Uto の 10 秒の歩みを節 4.6 と結んだのは良い。

## 4. 指摘
- [major] M1 節 4.6 の見出しと貢献 (1) が、k=15 で立たない型を断定の形で掲げる
  - 位置と引用: main.tex 328 行「In unsmoothed symbols, the gap shrank about as much at an equal number of symbols」・52 行「the prediction that a difference in the same-structure gain between steps remains at an equal number of symbols was not supported」・supplement.tex 628 行「the same word in 17 of 17 ($k=5$) and 8 of 17 ($k=15$) medians, below the cut point of 12 at $k=15$」「Bootstrap interval of $\mathrm{stay}_G(30)$ ...: [$-$0.052, 0.063] and [$-$0.152, 0.189]」「The word changes with the position of the stretch: the two cells disagreed (first quarter) and the two cells disagreed (third quarter).」
  - なぜ問題か: k=15 の stay の区間は shrink 0.111 を上も下も越え、「全く縮まない」と「すっかり縮む」の両方を含む。1 人抜きは 8/17 で 12 を割り、区間の位置でも割れる。k=15 で読めるのは「区別できない」まで。見出しは読者が最初に持ち帰る文。接地: Saeb「Proper validation helps to estimate the true predictive power ...」。本文自身が区間を「not the uncertainty of the whole procedure」と断る（199 行）。
  - 解消の条件: (i) 凍結の外の節 4.6 の最初の段落に 1 文（例 "At $k=15$ the reading is not stable: the interval of the stay at 30 s spans values from below $-1$ to above $+1.5$ times the shrinkage, so this cell does not distinguish the types; only $k=5$ supports the heading."）、または (ii) 凍結を外し見出しと貢献 (1) を「k=5 では縮んだ／k=15 は決まらない」にして凍結し直す（凍結に触れる）。
  - 自信: 高
- [major] M2 節 4.6 は中心の論に届かず、深めたというより論点を足した
  - 位置と引用: main.tex 332 行「this study does not judge whether the gap vanishes against a shared structure that can carry the dependence」・331 行「the construction check ... only checks that the step changed the dependence of consecutive symbols, not that the independent information was matched. The reading rules were not checked on synthetic data.」・supplement.tex 648 行「The contiguous stretch at the 30-second step lasts 21\,s in the median, shorter than one window.」・context-A「結果 +約 640」
  - なぜ問題か: 論文の中心は AR-HMM で選んだ remainder。節 4.6 は HMM の gain が非重複窓で縮む理由という副次の問いだけを扱い、中心の構造には判断しないと自ら書く。比べの片側は情報量がそろわず、型 2 は「記号数で説明できた」とも「情報が足りず学べなかった」とも読める（332 行「a per-person fit may learn little from such a short stretch」）。深さの問いに答えが出ておらず、約 640 語は "a paper's length should be justified by its content" に見合わない。読者に要るのは節 4.6 の最初の段落と型 2 の一文まで。
  - 解消の条件: 凍結の外で、節 4.6 の冒頭に答える問いと答えない問いを 1 文で区切る（例 "This section concerns the same-structure gain only; it does not bear on the remainder of Sections 4.3–4.5."）。図 4 の下段を S15 へ。凍結に触れる直しとして、節 4.6 を補足へ移し本文に 2 文だけ残すことを勧める（凍結し直し）。
  - 自信: 中（深さの判断は立場で分かれる）
- [major] M3 凍結の括弧の文が未定義の "word" を使い、3 か所に同じ形で出る。うち 2 か所は文脈の外
  - 位置と引用: main.tex 52・223・332 行の「(Same word in 17 of 17 and 8 of 17 leave-one-writer-out medians, $k=5$ / $k=15$; the scores were not refitted.) (The word is unstable when one writer is left out.) (The interval spans zero in at least one cell.)」・context-A「7 語以上の同じ並びが節をまたいで繰り返す数: 107（前の版 43）」
  - なぜ問題か: "word" は S15 の型の語（supplement 614 行「Word in both cells: ... (type 2)」）を指すが本文で定義されない。3 つ × 3 回で過剰な但し書きと読まれる（著者の問いへの答えは「読まれる」）。52 行では貢献の流れが切れ、223 行の節 4.2 では論が逸れる。TMLR「The writing and organization should make the paper's main contributions, findings, and takeaways understandable to TMLR's (human) audience.」
  - 解消の条件: 凍結の外で貢献 (1) の直前か Table 2 に "word" と "type" の定義（例 "Word: the reading assigned by the prespecified rules of S15 (type 1–4)"）。凍結に触れる直しとして 223・52 行の括弧を消し 332 行だけに残す（凍結し直し）。
  - 自信: 高
- [minor] m1 安価な点検（貢献 (2)）の効き目が記号化しだいであることを、貢献の側が書いていない
  - 位置と引用: main.tex 53 行「the person's own first-order Markov chain, fitted from counts, exposes the weak comparison; the structure with the large gain loses to it for every writer」・391 行「when symbols were made from the same recording time at a grid step of 15 s or longer ..., the median difference favoured the per-person HMM over the person's own first-order chain in both cells」
  - なぜ問題か: 実務家は貢献 (2) を汎用の点検として持ち帰るが、own chain が勝つのは連続する記号が強く依存する記号化のときだけで、15 秒以上の歩みでは逆転する（S13 の n でも）。接地: Saeb「the choice of the appropriate CV method depends on the application」
  - 解消の条件: 貢献 (2)（凍結の外）に 1 句（例 "when consecutive symbols are strongly dependent (overlapping windows, 1-second step); at steps of 15 s or longer the per-person HMM beat the own chain (Section 4.6)"）。残差の自己相関（S13）を点検の前の見分けとして勧めるとなお良い。
  - 自信: 高
- [minor] m2 図 4 の上段（G の中央値）と本文の shrink（差の中央値）が読みで食い違い、下段は詰め込みすぎ
  - 位置と引用: figdata/fig_step_k5.csv の G_A は 1 秒 0.140・30 秒 0.043（図から読む縮み約 0.10）、fig_step_k15.csv は 0.155 と 0.096（約 0.06）。main.tex 332 行「small against the median shrinkage of 0.173 / 0.111」
  - なぜ問題か: 本文の数は書き手ごとの対の差の中央値、図は G の中央値で、照らせない。下段は 10 本の線で型 2 の理解に要らない。
  - 解消の条件: キャプション（凍結の外）に「上段は G の中央値で、本文の shrink と stay は対の差の中央値」と書く。できれば上段に対の中央値を描く。下段は S15 へ。
  - 自信: 高
- [minor] m3 用語の表（Table 2）が節 4.6 の語を含まない
  - 位置と引用: main.tex 154〜175 行の Table 2 に "word"・"type"・"construction check"・"shrinkage"（節 4.6 の意味）・"contiguous stretch"・"the known ends" が無い。"shrinkage" は Table 2 では τ、332 行「the median shrinkage of 0.173 / 0.111」では gain の縮み。
  - なぜ問題か: round 1 の #7 への対応が一部後退。二重の意味を ML の読者は取り違える。
  - 解消の条件: Table 2 に節 4.6 の語を足す。呼び分け（"shrink of the gain"）は 332 行の凍結に触れる。最小限なら Table 2 で 2 つの意味を明記。
  - 自信: 高
- [nit] n1 凍結の句に読者が解けない短縮表現
  - 位置と引用: main.tex 52 行「conditioned on the known ends」・332 行「the per-person data carried a median weight of $1.0\times10^{-4}$ / 0.031 and $3.5\times10^{-4}$ / 0.001 in the 30-second columns ... and for the \hmmthree{} that decides the type 0.512 / 1.000 and 0.095 / 1.000」
  - なぜ問題か: "the known ends" は序論の時点で説明が無い。332 行の数の並びはどの列・k・τ の数かを本文だけで復元できない。
  - 解消の条件: 凍結の外の節 4.6 の第 1 段落で "ends" と column A/C を一度ずつ定義（331 行末の "after the two ends were known" を序論で前方参照）。
  - 自信: 中

## 5. 総合の推奨: major
- 中核の主張は表と補足でよく支えられ、round 1 の #1・#4・#8 は解消した。
- 節 4.6 は中心の論に届かず、k=15 で立たない型を見出しと貢献で断定の形で掲げる（M1・M2）。
- 未定義の "word" の括弧の文が 3 か所に繰り返され（M3）、前の版より伝わりにくくした。直しの多くは凍結の外で済むが、最善の直しは凍結し直しを要する。

## 6. 読めなかった範囲と注入の疑い
- 読んだもの: brief-R2.md・context-A.md・carryover-R2.md・aalbers.txt・saeb.txt の全文・main.tex の全文・supplement.tex の S12〜S15（498〜660 行）・figdata/fig_step_k5.csv と fig_step_k15.csv。
- 読んでいない: supplement.tex の S1〜S11（1〜497 行）・references.bib・figdata/fig2_p15*.csv の 5 本・kit/symbols/README.md。
- 注入の疑い: なし。
