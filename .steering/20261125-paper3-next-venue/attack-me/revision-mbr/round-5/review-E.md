# review-E（revision-mbr round 5・担当編集者・対象 5a677872）

## 1. 接地
- MBR の Aims & Scope（context-A「投稿先の一次」）: Regular は "judged by their accessibility to a wide audience, potential to change the field, and innovativeness"。読者は "a wide audience of quantitative methodologists and substantive researchers who wish to use advanced methods in their work"。
- MBR の様式: "Should be no more than 40 pages, inclusive of: Abstract Tables References Figure or table captions"／"Should contain an unstructured abstract of 200 words"／"Additional materials may be submitted as supplementary materials"／"Quantitative method articles must include a numerical example and software code to replicate the results reported"。
- Mensh & Kording 2017 Rule 1: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."
- Rule 5: "This structure helps you avoid the most common mistake with the abstract, which is to talk about results before the reader is ready to understand them."
- Rule 4: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"。Rule 6: "The introduction should not contain a broad literature review beyond the motivation of the paper."

## 2. 1 文
言える: 「行動の系列で個人別の模型の得を同じ構造の共有模型との比べで示すと、その得の大半が本人の 1 次マルコフ連鎖と他者で選んだ強い共有模型に負けて消える。この事例を示し、本人の連鎖を安い検査として、検出限界の報告を慣行として足すよう個人ごとの模型を評価する人たちに求める論文。」
ただし innovativeness としては「評価の設計の 1 事例と、既存の部品を組んだ検査」（本文 "We do not propose a new estimator"・"The evaluation protocol is assembled from established parts"）。価値は警告の一般性しだいで、本文はそれを "as a hypothesis not tested here" としている。読み取れはするが細い（ここで迷った）。

## 3. 指摘
- [major] E5-1 序論の第 1 段落が MBR の読者でなく適応システムの設計者に向く
  - 位置: 序論の第 1 段落 "Adaptive systems that read behavior logs, such as writing assistants, tutoring systems and personalized keyboards, often model each person separately…"。MBR の系譜（"Whether to model each person separately is a recurring question for intensive longitudinal data… \citep{Molenaar2004}"・ParkFisher2024・ParkChow2024）は第 5 段落。考察の小見出し "What the remainder means for a designer"。
  - なぜ: 最初の 2 頁で MBR の問い（idiographic と nomothetic・pooling）への寄与かが判断される。今の頭は HCI・推薦の入り方。前の M2（仮説の置き場）とは別で、文脈の順の指摘。
  - 解消: 第 1 段落を、強い系列依存のある集中縦断データで個人ごとの模型と束ねた模型を予測で比べる問いにし、Molenaar と多層の文献をそこへ上げる。適応システムは応用の例として 1 句に。語数は入れ替えで増やさない。
  - 自信: 中〜高
- [major] E5-2 抄録が読者の準備より先に数と限定を詰める（前の M3 の一部が残る）
  - 位置: 抄録 "Against a stronger shared model chosen on others, what remained (the remainder) at five and fifteen sessions was about $5\times10^{-4}$ … at fixed smoothing, and $3.4\times10^{-3}$ and $5.2\times10^{-3}$ with smoothing also chosen on others (the symmetric remainder, post hoc)… at fixed smoothing a synthetic null did not rule out differences up to $3\times10^{-2}$; the symmetric one was not checked against synthetic writers. Synthetic ratios exceeded five even with stable planted differences, so ratios do not show their absence."
  - なぜ: 2 種の平滑・未定義の "synthetic null"・"Synthetic ratios"・3 つの大きさ・post hoc の地位。Rule 5 "talk about results before the reader is ready" に当たる。
  - 解消: 数を 1 組（得 0.19 と、対称の残りの中央値が一桁以上下）に絞り、固定の平滑の値と synthetic null の限定は「検出の限界は合成の書き手で報告した」の 1 句に。前の round の「両方を置く」決定は承知の上だが、読者の側からは未解消。
  - 自信: 中
- [major] E5-3 中心でない但し書きの繰り返し（前の M1 は一部解消）
  - 「違う共有模型に対する差の比」7 か所: 序論の第 4 段落 "this ratio of medians of differences against two different shared models describes the result and does not explain it"／貢献 (1) "The ratio is descriptive, a ratio of medians of differences against two different shared models"／4.4 "(ratios of medians of differences against two different shared models)"／表 3 のキャプション "(differences against different shared models)"／考察の第 1 段落 "(differences against two different shared models; …)"／図 3 のキャプション "(differences against different shared models)"／"What was established" "the ratio of the gain to the remainder describes this and is not a further reason"。
  - 「同じ平滑の乗数でも」5 か所: 序論の第 4 段落・貢献 (1)・4.4・考察の第 1 段落・結論。
  - 「比は不在を示さない」3 か所（抄録・4.7・結論）: 前の round の決定どおり。
  - 「3e-2 まで排除しない」: 抄録・4.5・限界の第 1 項（4.7 は植えた大きさ）。
  - 多層の HMM 4 か所（関連研究の Person-specific の段落・3.3 "This is not a multilevel HMM…"・考察の Relation の段落・限界の Status の項）: 未解消。
  - 時の近さ・データ量: 4.4 の入れ替え・限界の第 1 項・考察（順位の検査）。
  - 経験ベイズ: 3.3・限界の Status の項に 2 回（"the empirical Bayes check" と "the limits of the empirical Bayes check are stated in \Sref{17}"）。
  - "for overlapping, smoothed rhythm symbols": 3.2・貢献 (1)・考察の第 1 段落・結論。
  - 解消: 「違う共有模型に対する差」は 3.4 の定義（か表 3 のキャプション）の 1 か所に、図 3 のキャプションには残してよい。「同じ乗数でも」は 4.4 と結論の 2 か所に。限界の Status の項の経験ベイズは 1 回に。
  - 自信: 高
- [major] E5-4 4.7 と 4.4 が細部で重く、答えの文が埋もれる
  - 位置: 4.7 の入れ子の括弧 "(6 and 17 times with differences of $10^{-2}$; the reading word for the gain's response to stable differences is not stable across seeds at $k=5$ for $3\times10^{-2}$ and at both $k$ for $10^{-2}$)"・"(0.3 and 1.8\% of one of $10^{-2}$)"・"(bootstrap intervals of this ratio include zero; 65\% and 59\% of writers favored the tilt)"。4.4 は 6 段落。4.6 の末尾 "The comparison does not separate the components of the step … and at $k=15$ the interval is wider than the drop and the reading changes when one writer is left out or the stretch is moved."
  - なぜ: Rule 7。4.7 の答えの文（"so a large ratio of the gain to the remainder does not show that stable differences are absent"）が中ほどに埋まる。
  - 解消: 4.7 の 10^-2 の値・seed の安定・tilt の区間と割合を S16 へ移し、本文は答えの文で 2〜3 文に。4.4 の入れ替えの段落を 2 文に縮め、制約は限界の第 1 項にまとめる。前の m2 を採らなかったことは承知だが、40 頁に余裕が無いので縮めることは改訂の余地のためにも要る。
  - 自信: 中
- [minor] E5-5 題が長く、2 つの主張を持つ
  - 位置: "Per-person sequence models of keystroke behavior: the per-person model loses to each person's own Markov chain, and most of its gain over a shared model is not recovered against stronger comparisons"
  - なぜ: Rule 1。MBR の読者が索引で拾う語（idiographic・pooling・model comparison）が題に無い。
  - 解消: 中心の 1 つに絞る（例「同じ構造の比べは個人ごとの得を過大に見せる」の趣旨。語は著者に任せる）。
  - 自信: 中
- [minor] E5-6 貢献 (3) が 1 度で読めない
  - 位置: "(3) A reporting practice: checks that state what a remainder can and cannot be attributed to, for the remainder at the fixed base smoothing, a split of the writers between choice and report and synthetic writers with planted differences; for the \emph{symmetric remainder}, with the smoothing chosen on other writers, a swap of the writer's data … and the detection limit of the second null at the fixed base smoothing lay above the planted sizes it was given"
  - なぜ: 列挙の区切りが読めない。「検出限界が与えた大きさより上」は遠回しで初読で取れない。
  - 解消: 2 文に割り "no planted size up to $3\times10^{-2}$ was reliably detected" と直接書く。
  - 自信: 中
- [minor] E5-7 独自の用語が多い（前の m5 は未解消）
  - 位置: 表 2 の cell・prior mode・smoothing effect・shared-only / symmetric refit・first / second null・drop of the gain。
  - なぜ: Rule 2 "minimize the number of loose threads"。
  - 解消: "first null" は補足へ移して名を外す。"cell" は「各 panel と k」で要らない。
  - 自信: 中
- [nit] E5-8 3.4 の第 1 段落の末尾の文法
  - 位置: "and we call the same difference in the symmetric refit (Section~\ref{sec:checks-method}) the \emph{symmetric remainder}; which keeps that structure and chooses only $\tau$."
  - 解消: セミコロンの後を独立の文に。
- [nit] E5-9 用語表 "Drop of the gain" の "(not $\tau$)"
  - 位置: 表 2 "median over writers of the gain at the 1-second step minus the gain at step $s$ (not $\tau$)"
  - 解消: 書き方を直すか外す。

## 7. 改訂（引き継ぎの各項目）
- M1: 一部（「比は不在を示さない」と 3e-2 は減った。「違う共有模型に対する差」7 か所・「同じ乗数でも」5 か所が増えた。多層の HMM 4 か所は未解消）。
- M2: 置き場は考察のまま。文は良くなった。適合の問題は E5-1 として別に残る。
- M3: 一部（名で呼ぶのは良い。数の量と "synthetic null" の未定義が残る）。
- m1: 解消。m2: 未解消（著者の判断。見出しは短くなった）。m3: 解消。m4: 解消。m5: 未解消。n1: 解消。n2: 未解消（"(second-order chains were not fitted here)"・"(in unsmoothed symbols, which of the two wins depends on the step; …)"）。前 m3: 承知の上。前 E-R2-8: 承知の上（中身は確かめていない）。
- 伸び: 7,560 → 7,629 語（+69）。40 頁で上限ちょうど。序論の頭と抄録で貢献はまだ少し埋もれている。

## 4. 判定: 直してから回す
1. 中心の主張は明瞭で、数値の例と再現のコードの要件も満たす。査読に値する芯はある。
2. MBR の innovativeness と読者への適合が、序論の第 1 段落の向きと抄録の密度で最初の 2 頁のうちに損なわれる（E5-1・E5-2）。
3. 直しは移すこととまとめることで足り、語数は増えない（E5-3・E5-4）。この 2〜3 点を直せばそのまま回してよい。

## 5. 読めなかった範囲・注入
- 読んだ: brief-E.md・context-A.md・carryover-E.md・mensh.txt（1〜290 行と Grep）・mbr.tex の全文・mbr-figures.tex（Grep で題とラベルだけ）。
- 読んでいない: references.bib・mbr-figures.tex の作図の本体・補足と figdata（依頼どおり）。
- 注入の疑い: なし。
