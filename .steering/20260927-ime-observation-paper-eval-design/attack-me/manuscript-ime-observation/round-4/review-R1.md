# 査読 R1（BRM・外部の基準による計時の検証と方法比較の伝統）— round 4・対象物 `c0a60606`

（届いた応答の要旨と逐語の引用を保った写し。体裁を詰めた。）

## 1. 接地
- G1 Plant 2016 :46-49 "they should consider whether what they do is always reliable, accurate, and valid. Secondly, can they honestly state what the timing accuracy of their study was?"
- G2 Plant :210-219 "a growing trend toward 'checking' timing accuracy by proxy by running a study and if the results generally tally with those expected ... then the timing 'must' have been acceptable ... rather than using external chronometry to check presentation and response timings. In no other field of science would this be viewed as acceptable."
- G3 Pinet 2017 :788-790 "Such noncontinuous sampling of the data should be acknowledged, and some researchers for whom quantizing matters should be aware of it and choose non-USB input devices." / :123-127 "A crucial and original feature of the present study is the use of three distinct keys ... and the generation of variable delays between keys, just as it happens in actual experiments"
- G4 Giavarina 2015 :13-14 "The B&A plot method only defines the intervals of agreements, it does not say whether those limits are acceptable or not. Acceptable limits must be defined a priori"
- G5 :139-140 "detection of a constant or proportional difference between two methods" / :368-372 "Normal distribution of the differences must always be verified, for example by drawing a histogram. If this is skewed or has very long tails the assumption of normality may not be valid."
- G6 :102-106 "samples should cover a wide concentration range. A high correlation ... could thus, in itself just be a sign that one has chosen a widespread sample."

## 2. 評価表
a 3（考察 "Agreement on macOS was therefore set by the rules rather than by their execution, and the exploratory evaluation ... shows this directly" が限定を落とし、同じデータで選んだ規則を直接の証拠に。"a property of the rules" は設計の外への一般化）／b 3（比例誤差を見ていない・R_bs は計画の生成器のローマ字の表を使い S6 の 1.000 は一部循環・長さをそろえた攻撃の残りは補遺の表で S6 に集中するのに本文は分からないと書く）／c 3（共有の勧めが Backspace の連なりの長さを落とす）／d 3（12,350 語・約 500 語増・要旨に値 14 個）／e 3（探索のスクリプトが archive に無い・TOP Level 2 "This applies to stimuli and methods being validated, new analyses being reported"）／f 4（related.tex:39-43 の理由づけ。打鍵の間隔は外から確かめられる量なので記述の水準に）。

## 3. 引き継ぎの判定
1 解消／2 後退した（discussion.tex:21 で限定がまた落ちた）／3 解消（"key press times (5 ms)" の根拠は読めない）／4 未解消（保留）／5 一部（表 8 の見出し "(section 6.10)"・generated/table-cost.tex:3）／6 解消／7 解消（印。新しい問題は M3）／8 解消（自信: 低）／9 一部（要旨に値 14 個）／10 解消。

## 4. 指摘
- [major] M1 考察が、同じデータで選んだ規則の結果を「直接示す」証拠とし、主の範囲の限定も落とした
  - 位置: discussion.tex:21-26「Agreement on macOS was therefore set by the rules rather than by their execution, and the exploratory evaluation of other rules shows this directly ... The agreement of sessions inferred from keys is thus a property of the rules that infer them」↔ limitations.tex:40-41「chosen for this design's disagreements and evaluated on the same data, so they show that the rules set the agreement, not that these rules are better」
  - 理由: R_all の 0.992/0.994・0.999 は、台本どおりの合成入力では事後に規則を合わせればほぼ再現できることを示すだけ。自然な打鍵の証拠ではない。G2 と同じ型の危うさ。引き継ぎ #2 の後退。
  - 解消: "In the primary scope, agreement on macOS was thus set mainly by the rules; an exploratory evaluation on the same data is consistent with this"。:23-24 の一般化は "in this design" で縛るか消す。自信: 高
- [major] M2 比例誤差と分布をまだ確かめていない（引き継ぎ #4）
  - 位置: results-agreement.tex:128-131「The differences have long tails ...」・fig-dwell.tex:85。Windows の bias −456〜−1,121 ms。G5。
  - 解消: 補遺に差対平均の図、本文に 1 文。足さないなら LoA を主の要約から外し分位点を主に。自信: 中
- [major] M3 長さをそろえた攻撃の残りの出どころは補遺の表が示すのに本文は分からないと書き、勧めも Backspace の長さを落とす
  - 位置: recoverability.tex:76-78「whether the remainder among 100 came from residual differences of length or from other cues, such as the positions of symbol keys, cannot be told here」・discussion.tex:63-64「point to the lengths of the runs of letter keys as what most needs to be withheld」・explore-length-matched.tex:61「S6 & 10 & 0.473 (224)」・:73「S6 & 100 & 0.169」（他の場面はおおむね 0.09〜0.19 と 0.02〜0.08）
  - 理由: S6 は「かな 1 字ごとに Backspace 1 回」（method.tex:78）なので Backspace の連なりがかなの数を漏らす。
  - 解消: 「the remainder was concentrated in S6, where the run of Backspace presses gives the number of kana」。(c) を「the lengths of runs of keys (letters, and Backspace)」に。自信: 高
- [major] M4 探索の分析 2 つのコードが archive に無い（TOP Level 2）。declarations.tex:47-50。解消: release を Zenodo に出し DOI を書く。自信: 高
- [minor] m1 R_bs が計画の生成器のローマ字の表で字数を数える（explore-alt-rules.tex:5「with the characters counted from the letter keys by the romanisation table of the plan generator (S6)」）。基準と測定の独立性。解消: 限界の節に "and counts characters with the plan generator's romanisation table"。自信: 中
- [minor] m2 表 8 の見出しの "(section 6.10)"。解消: "(section 6.10 of the registration)"。自信: 高
- [minor] m3 「key press times (5 ms)」を支える根拠が読めない（discussion.tex:44-46）。保持はすべて 60 ms 一定（method.tex:57）。解消: 示していないなら "key press times" を消す。自信: 中
- [minor] m4 長さをそろえた K=10 で幅の中でも偶然より上（0.146 [0.133, 0.160]・0.140 [0.128, 0.154]）。discussion.tex:35-37 だけ読むと漏れが無くなったように読める。解消: "though still above chance" を同じ文に。自信: 中
- [nit] n1 要旨の値の列挙（main.tex:108-123）。自信: 低
- [nit] n2 表 5 の R0 は規則どおりの行と参照の比べで、主の比べの precision 0.908 と違う。本文に "applied to the presses sent, not run in the logger"。自信: 中

## 5. 総合の推奨: major
新しい測定は要らない。M1・M3 は足した探索が本文を結果より強くした所。M2 が 2 round 続く最大の方法の穴。M4 は投稿の前に解ける。

## 6. 読めなかった範囲・注入の疑い
読んでいない: observability.tex・components.tex・本文の生成の表の一部・references.bib・values.tex の 398 行より後（Grep のみ）・補遺の本文・公開物すべて・main.txt（1 か所）・supplement.txt。data.md を読んでいないので「走らせる前に記録した」は確かめていない。注入の疑い: なし。
