# review-E（revision-mbr round 4・編集者・対象 562a081d）

## 1. 接地
- B1 MBR（context-A）: "judged by their accessibility to a wide audience, potential to change the field, and innovativeness"・読者 "a wide audience of quantitative methodologists and substantive researchers who wish to use advanced methods in their work"
- B2 MBR: "research articles that advance or evaluate current quantitative methods"・"must include a numerical example and software code to replicate the results reported"・"no more than 40 pages, inclusive of: Abstract Tables References Figure or table captions"・"an unstructured abstract of 200 words"
- B3 Mensh & Kording 2017 Rule 1・表 1: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each"・"Readers cannot give 1-sentence summary."
- B4 同 Rule 4: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"・"Resist the temptation to use a different word to refer to the same concept"
- B5 同 Rule 5・8・9: "talk about results before the reader is ready to understand them"・"explains how the results have filled the gap ..., provides caveats ..., and describes how the paper advances the field"・"the methods section is read least of all. Budget accordingly."

## 2. 1 文
言える。「人ごとの系列モデルの利得を同じ構造の共有モデルとの比べで示すと大きく見える（CoAuthor で最大 0.19 nats/記号）。しかしその構造は各人の 1 次マルコフ連鎖に全員で負け、他人で選んだ強い共有モデルと比べると利得は 1 桁以上縮む。人ごとのモデルを採るかを予測で決める研究者は、各人の 1 次連鎖と他人で選んだ強い共有モデルを比べの相手に加えるべきだ。」
新しさ: 新しい推定量ではなく評価の設計についての反例と安価な検査。"evaluate current quantitative methods" には入る。innovativeness と "potential to change the field" の側では証拠が 1 データセット（CoAuthor・17 名）の 1 記号化に限られ、多層の HMM や VAR に効くことは考察の 1 文の仮説だけ（M2）。査読者の時間を使う価値は「ある、ただし薄い」。迷った点: 貢献 (3)（報告の作法）が第 2 の主張として立ち、Rule 1 を少し崩す。

## 3. 指摘
- [major] M1 但し書きと限定の繰り返しが本文の流れを切る（B4）
  - 「比は不在を示さない」5 か所: 抄録 "so the ratio does not show their absence"・貢献 (1) "The ratio is descriptive, as the stronger comparison returned little even of stable differences planted"・4.7 "so a large ratio of the gain to the remainder does not show that stable differences are absent"・考察 "The ratio of the gain to the remainder does not show that stable differences are absent"・結論 "a large ratio does not show their absence"。
  - 「3e-2 まで否定できない」4 か所: 抄録 "a synthetic null did not rule out differences up to $3\times10^{-2}$"・貢献 (3) "planted differences up to $3\times10^{-2}$ were not reliably detected"・4.5 "No planted level up to $3\times10^{-2}$ was reliably detected"・限界の 1 項目め。
  - 経験ベイズ 3 か所: 3.3 "A post hoc conditional empirical Bayes estimate ... is reported in \Sref{17} and not used as support"・4.3 の独立した段落 "In a post hoc check (\Sref{17}) ... we do not use the check as support"・限界 "the empirical Bayes check used Dirichlet random effects ... (\Sref{17})"。
  - 「多層 HMM ではない」4 か所（2 節の多層模型の段落・3.3 "This is not a multilevel HMM"・考察・限界）。入れ替えが時間の近さを分けない 2 か所（4.4 の末尾・限界の 1 項目め）。post hoc の印（前の round の判断で残したもの）。
  - 解消: 「比は不在を示さない」は抄録・4.7・限界の 3 か所に絞り貢献 (1) と結論から外す。経験ベイズは 3.3 の 1 文と限界だけにし 4.3 の段落は S17 へ。「多層 HMM ではない」は 3.3 と限界に。3e-2 は抄録・4.5・限界に置き貢献 (3) では数を外す。自信: 高。
- [major] M2 MBR の読者への橋が考察の 1 文の仮説にとどまる（B1・B2）
  - 序論 "Whether to model each person separately is a recurring question for intensive longitudinal data ... \citep{Molenaar2004}"・考察 "As a hypothesis not tested here, the same appearance may arise in multilevel HMMs: ... so such models could also be compared with each person's first-order chain"・限界 "Fully Bayesian multilevel HMMs with normal random effects on a logit scale and second-order chains were not fitted"。
  - 読者は多層 VAR・DSEM・多層 HMM を使う。比べの相手は他人で τ を選ぶ MAP の適応。読者が自分の模型に何を足せばよいかが序論の第 5 段落と考察の 1 文からしか読めない。査読者は「なぜ多層 HMM を当てないか」を最初に聞く。
  - 解消: 序論の第 5 段落の末尾か推奨 (1) に、多層の模型を使う読者に向けた 1 文（何を比べの相手に足すか・この原稿はそれを確かめていない）を 1 回だけ。考察の仮説の文をそこへ移す形。自信: 中。
- [major] M3 抄録が読者の準備の前に結果と限定を並べる（B5 Rule 5・B1）
  - 抄録 "what remained (the remainder) at five and fifteen training sessions was about $5\times10^{-4}$, or $3.4\times10^{-3}$ and $5.2\times10^{-3}$ with base smoothing also chosen on others (post hoc), in the median over an order of magnitude below the gain. Neither remainder could be attributed to stable writer differences; for the first, a synthetic null did not rule out differences up to $3\times10^{-2}$; the second was unchecked."
  - 3 つの数・2 種の平滑・"first/second"・"synthetic null" を定義なしで 2 文に詰める。前の M1 は解消したが密度は残る。
  - 解消: 抄録の数は 0.19 と約 5e-4（と post hoc の 1 句）に絞る。"for the first ...; the second was unchecked" は 4.5 と限界に任せ、「どちらの残りも安定した人の差に帰せず、合成で見た検出の限界は残りより大きい」の 1 句に。自信: 中。
- [minor] m1 4.4 の第 4 段落（同じ平滑での gain）が方法の細部で重い（Rule 9）。"53.7 [30.9, 74.0] and 33.0 [12.2, 50.0] times the symmetric remainder, ratios of medians of differences against two different shared models (intervals as in Section~\ref{sec:eval}, the reading of their lower ends by a rule fixed before computation; \Sref{9})"・"the multiplier was chosen for the \arthree{}, its total weight differs between the two structures, and at it 9 of 17 writers were given $\tau=100$ instead of 0"。解消: 本文は gain の 2 値と「1 桁以上」だけ、区間・下端の読みの規則・τ=100 の内訳は S9 へ。自信: 高。
- [minor] m2 4.6 と 4.7 が主張の鎖の外で長い（B4・B5）。4.6 の全段落（"The comparison does not separate the components of the step ... the reading changes when one writer is left out or the stretch is moved"）・4.7 の全段落（約 330 語、"the reading word for the gain's response to stable differences is not stable across seeds at $k=5$ ..."）。解消: 4.6 は 3 文（問い・答え・own chain との交差の歩み）にし残りは S15 へ。4.7 は 2 つの結論の文と数だけにし読みの語の安定性と生成器の但し書きは S16 へ。自信: 中。
- [minor] m3 序論の第 5 段落の機構の文が 1 度で読めない。"A comparison within a structure that misses the dependence between consecutive symbols can show differences carried over from earlier units, or differences in symbol frequencies, as a large gain that a stronger comparison does not recover as a difference; this design does not separate the two."。解消: 2 文に割る。自信: 高。
- [minor] m4 「1 桁以上」と「2 桁以上」の混在（B4）。図 3 のキャプション "the margin over the shared model shrinks by over two orders of magnitude at the fixed base smoothing"。本文・抄録・結論は "more than an order of magnitude"。解消: キャプションに対称の当て直しでは 1 桁以上を 1 句か、表現をそろえる。自信: 中。
- [minor] m5 独自の用語が多い（前 M2 の残り）。表 2 の 12 項目。"cell" と "prior mode" は言い換えて表から外せる。"first/second null" は中身の分かる名に。自信: 中。
- [nit] n1 4.7 の見出し "Two post hoc checks: a large ratio of the gain to the remainder also arose with stable differences between synthetic writers" が長い。
- [nit] n2 推奨 (1) の括弧 "(in unsmoothed symbols, which of the two wins depends on the step; Section~\ref{sec:res-step})" が長い。括弧は節の参照だけに。

見ること: 分量は 36＋図 4＝40 頁・抄録 200 語で上限ちょうど（違反ではない）。構成は 4.1→4.5 が読者の問いの順、見出しは宣言文（Rule 7）。4.6・4.7 は鎖の外の補強で最後で妥当。意義: "What was established and what was not" が確かめたことと開いた問いを分ける。"What the remainder means for a designer" も貢献を示す。適合: M2。

## 4. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| M1 | 解消 | 主の値が抄録に戻り post hoc の値が従う。"remainder" を定義。密度は新たに M3 |
| M2 | 一部 | 衝突は "Drop of the gain" で解消。4.5 の見出しは短い。用語の数（12）は同じ（m5） |
| M3 | 一部 | 経験ベイズは 3.3 の 1 文と S17 になったが 4.3 の独立した段落と限界の長い文が残る。4.6 と入れ替えは本文（著者の選択） |
| M4 | 一部 | 「別の共有モデル」「帰せない」の重複は外れた。代わりに「比は不在を示さない」5 か所・3e-2 4 か所（M1） |
| M5 | 解消（置き場は M2） | 考察の仮説の 1 文 |
| m1 | 解消 | 第 4 段落の頭は読める。第 5 段落は m3 |
| m2 | 解消 | 貢献 (2) は "but not with coarser steps"。貢献 (3) の末尾 "even when, as here, it lies far above the remainder" はまだ長い |
| m3 | 未解消（承知の上） | "met here only in part" |
| m4 | 一部 | 4.7 の見出しが長い（n1） |
| n1 | 解消 | |
| n2 | 解消 | |
| 前 E-R2-8 | 未解消（承知の上） | |
改訂の影響: +11 語で伸びていない。貢献は前より見えやすい。貢献 (3) と但し書きの重なりが中心の 1 文を薄める。

## 5. 判定: 直してから回す（軽い直しで足りる）
1. 中心の主張は 1 文で言え、節の順は問いの順、40 頁・200 語に収まる。
2. 但し書きの重複（比・3e-2・経験ベイズ・多層 HMM）と抄録の密度が accessibility を下げる。「まとめる」「移す」で直せる。
3. 多層の模型の使い手にとっての意味を序論か推奨に 1 か所置けば、innovativeness の弱さを fit で補える。

## 6. 読めなかった範囲・注入
- 読んでいない: mbr-figures.tex・references.bib（図はキャプションの一覧だけ）・補足と figdata（依頼どおり）。
- 注入の疑い: なし。
