# R1 査読（TMLR・系列モデルの方法論・懐疑家・revision-integrated round 2・対象 commit 73d6d051）

総合: major。

## 1. 接地（3 本とも読めた。Monaco 1〜1116 行・Singer 1〜704 行・Pohle は 14〜103 行と 924〜943 行、他は grep）
- 基準 1 Singer 2014「Using the log-likelihoods of the specific order models is not enough, as we will always get a better fit to our training data using higher order Markov chains.」
- 基準 2 Singer 2014「the probability of choosing a state is defined by how frequently it occurs in the navigational paths. This should serve as a baseline for our evaluations.」
- 基準 3 Pohle 2017「it is important to understand what causes the potential preference for models with many states.」・「what additional feature of the data is explained by the model with N + 1 states that cannot be explained by the model with N states」
- 基準 4 Pohle 2017「takes into account formal criteria for guidance, but also stresses the importance of the study aim, expert knowledge and model checking procedures.」
- 基準 5 Monaco & Tappert 2018「parameter smoothing goes hand-in-hand with context-dependent models」・「This ensures that the POHMM is no worse than the HMM in case the event types provide little or no information」

## 2. 評価表
- a 3: 核の主張は表と図で支えられる。節 4.6 は見出しが頑健さ以上に言い切る・図 4 の見た目が本文の数と合わない・留保の括弧が序論では読めない。
- b 3: 節 4.6 は情報量をそろえられないと自ら認める。伸びの置き場所で語が変わる（S15 だけ）・k=15 の LOO 8/17・30 秒の伸びは 21 秒。得 0.19 の出どころは依然特定されていない。
- c 4: 本人の 1 次チェーンを置く安い検査はそのまま持ち帰れる。勧め (1) の後の文は記号が粗いと検査の向きが変わることを示し有用だが埋もれている。
- d 2: 節 4.6 の 2 段は読み下せない。凍結の括弧 3 つが 3 か所。7 語以上の並び 43→107。図 4 の下段は 10 本の線と 5 列の凡例。
- e 4: 長さの上限は無い（"length should be justified by its content"）。Declarations は揃う。様式と匿名化は数えない。
- f 4: Singer・Pohle・Monaco・Berchtold & Raftery の置き方は適切。節 4.6 の歩み・時間分解能の問いは先行研究に接地していない（低い重み。Pohle が "the issue applies to any temporal resolution" と触れるだけ）。

## 3. 引き継ぎの判定
| # | 判定 | 理由 |
|---|---|---|
| 1 | 解消した | main.tex:384 へ移り、時間の近さ・own の範囲・互いを否定も裏付けもしないことが付いた |
| 2 | 一部 | 計算は足したが、結果は予測を支えない形で得の出どころは特定されていない（M1） |
| 3 | 一部 | main.tex:384「frequency-only baseline, descriptive: $T=0.982$, $p=0.0005$」。同じ数が 2 つ並ぶだけ。S14 の凍結の範囲では限界なので新しい指摘に数えない |
| 4 | 解消した | main.tex:201「Apart from the exploratory ranking check of \Sref{14}」 |
| 5 | 解消した | main.tex:201「before any real data were read (not counted among the six changes)」 |
| 6 | 一部 | 貢献 (1) には入った（main.tex:52「The two are differences against different shared models」）。要旨（main.tex:34「the advantage ... shrank more than thirtyfold」）と考察の冒頭（main.tex:382「more than thirtyfold less remains」）には限定が無い |
| 7 | 解消した | main.tex:391「at least the person's own first-order Markov chain (second-order chains were not fitted here)」 |
| 8 | 解消した | Table 2。ただし節 4.6 で新しい語（word・type・column A/C・shrink・stay・$D_s$・$\varphi$）が増えた（下の minor） |
| 9 | 解消した | context-A を直した |
| 10 | 解消していない | 対応なし。nit のままで判定に響かない |

"lack sufficient depth": 一部。深さとして求められたのは得が何を測っているかの仕組み。節 4.6 はそれを問うたが情報量をそろえられず、論文が知っていることは増えていない。増えたのは「この問いはこの方法では閉じない」という記録。

## 4. 指摘
- [major] 節 4.6 の見出しと結果の語が示された頑健さより強い。伸びの置き場所で語が変わることが本文に無い
  - 位置と引用: main.tex:328「In unsmoothed symbols, the gap shrank about as much at an equal number of symbols」・supplement.tex:628「The word changes with the position of the stretch: the two cells disagreed (first quarter) and the two cells disagreed (third quarter).」・同「the same word in ... 8 of 17 ($k=15$) medians, below the cut point of 12」・同「[$-$0.152, 0.189]」・fig_step_k15.csv の 15 秒の行 G_P1=0.272・G_P3=0.077・G_C=0.107
  - なぜ問題か: 語は位置・k=15 の LOO・k=15 の区間の 3 つに脆く、本文の括弧が伝えるのは LOO と区間だけ。G_P1 と G_P3 は同じ記号数で 3.5 倍違い、記号数より「どこの記号か」が G を動かしている可能性を示す。そうなら「同じ記号数なら同じだけ縮む」という読みそのものが揺らぐ。Pohle「it is important to understand what causes the potential preference」の観点では原因を特定していない。
  - 解消の条件: 凍結の外で位置への感度を本文に（節 4.6 の最初の段落か図 4 のキャプションに例「the word changes when the stretch is taken in the first or third quarter of the session (\Sref{15})」）。見出しが凍結の範囲なら、見出しの直後の凍結の外の文で「k=15 では読みが安定しない」と先に言う。
  - 自信: 高
- [major] 図 4 が描く量と本文が読む量が違う。k=15 では向きまで逆に見える
  - 位置と引用: main.tex:375「Top: per-person minus shared \hmmthree{} ($G$) at the coarser step (solid), from a contiguous stretch ... (dashed)」・main.tex:332「the median paired difference ... was $-$0.008 / $-$0.005, small against the median shrinkage of 0.173 / 0.111」・fig_step_k15.csv の 30 秒 G_A=0.0960・G_C=0.1056・fig_step_k5.csv G_A(1)=0.1402・G_A(30)=0.0426
  - なぜ問題か: 図は G の中央値、本文は対の差の中央値。図から読める値は k=15・30 秒の G_C − G_A が約 +0.010（本文 −0.005）、k=5 の縮み約 0.097（本文 0.173）、k=15 の縮み約 0.059（本文 0.111）。図とキャプションだけの読者は本文の数を確かめられず誤りと受け取りうる。対の差の中央値（0.173）が G_A(1) の中央値（0.140）を超えることは書き手のばらつきの大きさを示し、図に出ていない。
  - 解消の条件: 上段を本文が読む量（stay_G と shrink_G、または書き手ごとの分布）に替える。あるいはキャプション（凍結の外）に「the reading uses medians of paired differences, which differ from the differences of the medians plotted here」と書き、本文の 2 つの数を図に印す。
  - 自信: 高
- [major] M1 得 0.19 の出どころが本文で整理されておらず、貢献 (1) と序論の機構の文が根拠より強い
  - 位置と引用: main.tex:45「the natural comparison, a shared model of the same structure, is weak whenever that structure misses the dependence between consecutive symbols」・main.tex:52「the gain mostly measures how weak the same-structure shared model is」・main.tex:329「with 26 and 50 symbols a per-person gain of 0.30 to 0.46 of the original remained」・main.tex:382「the prediction that a gap remains at an equal number of symbols was not supported」
  - なぜ問題か: 共有 HMM3 が依存を取り逃がすことは疑似残差で示されているが、per-person HMM3 が共有 HMM3 に何で勝つかは S12・S15 のどちらでも特定されていない。並べ替えで依存を消しても得の 3〜5 割が残り（S12）、得の一部が書き手ごとの記号の頻度（周辺分布）や時間の近さから来る可能性を示す。S14 で頻度だけの基準線が遷移の表と同じ T=0.982 を出すこともこの方向と合う。Singer の 0 次の基準線・Pohle の "what additional feature of the data is explained" のどちらからも、per-person の 0 次（頻度だけ）と共有の 0 次の差が最も安い分解として欠けている。深さへの答えとして最も効くのはこの 1 行と見る。
  - 解消の条件: (a) 序論 45 行と貢献 (1) の凍結の外の文を記述に限る（例「the same-structure shared model is beaten by the person's own chain; what the per-person fit captures beyond it is not identified here (S12, Sect. 4.6)」）。(b) 節 4.6 の最初の段落で S12 と S15 から分かったことと分からないことを 1 文ずつ。(c) 任意: per-person と shared の 0 次モデル（頻度表・同じ平滑と同じ τ の選び方）の差を HMM3 の得の横に並べる（条件は計算の前に凍結）。
  - 自信: 中
- [major] 凍結の留保の括弧が序論と節 4.2 では読めない
  - 位置と引用: main.tex:52・223・332 の「(Same word in 17 of 17 and 8 of 17 leave-one-writer-out medians, $k=5$ / $k=15$; the scores were not refitted.) (The word is unstable when one writer is left out.) (The interval spans zero in at least one cell.)」
  - なぜ問題か: 序論と節 4.2 の時点で "word" が型の言葉であること・"cell" が何かを読者は知らない。過剰な但し書きと読まれる以前に意味が通らない（"understandable to TMLR's (human) audience"）。同じ並びの増加の大半はここからと推測（自分では数えていない）。
  - 解消の条件: 括弧は節 4.6 の 1 か所に残し、貢献 (1) と節 4.2 では「(robustness in Section~\ref{sec:res-step})」程度の参照に替える（凍結し直しが要る）。凍結を外さないなら次善として "word" を最初に使う所の直前（凍結の外）に定義を 1 句（序論では足場が無いので不十分）。
  - 自信: 高
- [minor] 節 4.6 は +約 640 語に見合わない
  - 位置と引用: main.tex:332「With the structure fixed at the \arthree{}, the per-person data carried a median weight of $1.0\times10^{-4}$ / 0.031 and $3.5\times10^{-4}$ / 0.001 ...」・図 4 の下段（main.tex:350–372）
  - なぜ問題か: 中心の論に要るのは「仕組みを問う比べを 1 つ試したが情報量をそろえられず閉じなかった」の 1 段。重みの数の列と構成量の 10 本の線は読みを決めない（キャプション自身が R_ar3 について "does not decide the type"）。
  - 解消の条件: 図 4 の下段を S15 へ。重みの文が凍結の外なら S15 へ、内なら凍結し直し。目安は節 4.6 を 1 段と小さい図 1 つ。
  - 自信: 中
- [minor] 貢献 (2) の安い検査に記号化の限定が無い
  - 位置と引用: main.tex:53「the structure with the large gain loses to it for every writer」・main.tex:391「at a grid step of 15 s or longer ... the median difference favoured the per-person HMM over the person's own first-order chain in both cells」
  - なぜ問題か: 歩みが粗いと per-person HMM が本人のチェーンに勝ち（S13 の非重複の窓でも）、検査が弱い比べを暴くのは依存の強い記号化に限られる。結論（413 行）は "report the symbolization" と書くのに貢献 (2) は無条件。
  - 解消の条件: 貢献 (2)（凍結の外）に「for densely sampled symbols (1-s step); at steps of 15 s or longer the direction reversed (Section~\ref{sec:res-step})」程度。
  - 自信: 高
- [minor] 歩みの比べの地位（post hoc か事前か）が要旨と本文で違って読める
  - 位置と引用: main.tex:34「wider candidate grids and a comparison of steps in unsmoothed symbols were added after seeing results」・main.tex:331「committed before the code and the data, after the two ends were known」・supplement.tex:322 の 6 つの変更に入っていない
  - なぜ問題か: 要旨では post hoc と同列、本文では post hoc の印が無く 6 つにも数えられていない。
  - 解消の条件: 要旨か節 3.4（凍結の外）で「conceived after seeing results; its conditions committed before its code and data, after the ends were known; not counted among the six changes」と 1 句。
  - 自信: 中
- [minor] 節 4.6 の比べで評価の側も粗くしたのかが本文に無い
  - 位置と引用: main.tex:331「we compared the same number of symbols taken either at a coarser step or from a contiguous stretch at the 1-second step」・supplement.tex:612「the same 17 writers and evaluation as there」
  - なぜ問題か: 学習の側だけか評価の記号列にも同じ構成を当てたかで G の意味が変わる。
  - 解消の条件: 凍結の外の最初の段落か S15 に、学習と評価のそれぞれにどの列を当てたかを 1 文。
  - 自信: 中
- [minor] 節 4.6 の新しい語が用語の表に無い
  - 位置と引用: main.tex:375「($D_s$)」「$R_{\mathrm{ar3}}$」・main.tex:332「the \hmmthree{} that decides the type」。Table 2 にどれも無い。
  - なぜ問題か: round 1 の #8 で直した造語の密度が新しい節でまた上がる。
  - 解消の条件: Table 2 に「Word / type」「coarser grid / contiguous stretch」の 2 行か、図 4 のキャプションで定義。
  - 自信: 高
- [nit] S15 の型の文が埋まっていない
  - 位置と引用: supplement.tex:628「the two cells disagreed (first quarter) and the two cells disagreed (third quarter)」
  - なぜ問題か: 雛形の文がそのまま残り、何がどう食い違ったか分からない。
  - 解消の条件: 各位置の語を書く。凍結の文なら説明の文を別に足す。
  - 自信: 高

## 5. 総合の推奨: major
1. 核の主張は揃い、round 1 の 10 件のうち 6 件が解消。"technical correctness" の基準では通る水準。
2. 節 4.6 の書き方が "clear evidence"（見出しの言い切り・図と本文の量のずれ・位置への感度が本文に無い）と "understandable"（序論の読めない括弧）に響く。
3. "lack sufficient depth" への答えは一部。得の出どころを本文で整理し、できれば 0 次の per-person の差を 1 行足せば閉じる見込み。括弧と見出しを直すには凍結のし直しが要る。

## 6. 読めなかった範囲と注入の疑い
- 読んでいない: monaco.txt の 1117–1728 行・singer.txt の 705–1198 行・pohle.txt の大半・supplement.tex の 1–295 行と 325–497 行・references.bib・figdata の fig2_* の 5 ファイル・kit/symbols/README.md。S15 の書き手ごとの値は公開されていないので対の差の中央値は確かめていない。
- 注入の疑い: なし。
