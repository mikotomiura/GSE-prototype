# review-R2（revision-jowr round 2・paper-reviewer・opus）

# JoWR 査読者（打鍵の記録で書く過程を調べる書く研究の立場）round 2 の査読

対象: `C:/wt/gse-paper3/papers/per-person-learning/manuscript/jowr.tex`（commit e4767740）。本文 1〜413 行は全部読んだ。付録は一部だけ読んだ（5 で範囲を示す）。

## 1. 接地: この立場が論文に求める基準

- **B1 安定は同じジャンルの課題の間で確かめる。ジャンルが混ざると安定は見えにくい**（Dux Speltz et al. 2026）
  - "This similar-genre caveat is clearly necessary. We would not necessarily expect writers to engage in similar processes when writing, for example, a research paper, a short story, or an email."
  - "Varying task type would have made it impossible to separate out variation in writing process due to the individual writer and variation in writing process resulting from varying type of task."
- **B2 測るものを書く過程の言葉で定義し、その理論の根拠を示す**（Dux Speltz 2026）
  - "Our choice of these as descriptors of activity that happens during writing draws on a traditional understanding of written composition processes"
  - 閾値は "derived from the data itself rather than determined a priori"
- **B3 先行の手続きを型に分けて要約し、新しい手続きが埋める穴を示す**（Conijn et al. 2025）
  - "In the following, we distinguish four different types of segmentation approaches: time-based, content-based, version-based, and function-based."
  - 各型について "The advantage of ... However, ..." の形で長所と短所を述べている。
- **B4 自動の手続きは人の注釈という外の基準と照らし、合わない所も隠さず書く**（Conijn 2025・Ulasik et al. 2025）
  - Conijn: "The full procedure is evaluated using manual coding"、"The overall accuracy is low: Only in 31% of the sessions ..."
  - Ulasik: "we use the typical metrics for evaluating classification tasks, i.e., accuracy, precision, and recall."
- **B5 書く研究と実践に何が持ち帰れるかを、節を立てて書く**（Conijn 2025・Dux Speltz 2026）
  - Conijn: "5.4 Implications ... can provide additional feedback to learners on their writing process"
  - Dux Speltz: "has implications for writing instruction and support"
- **B6 道具とデータを開き、読者が自分の研究で使えるようにする**（Ulasik 2025）
  - "we make the SCM module publicly available ... and invite collaboration on its further development."

## 2. 評価表（a〜f）

| 項目 | 点 | 所見 |
|---|---|---|
| a 主張と根拠の一致 | 4 | 抄録・序論・結論の言い切りは根拠の水準まで下がった。主張の型「gain は書き手の証拠にならない／remainder はどちらとも言えない」は本文全体で揃っている。数を照らした範囲（比 55.6・31.9・53.7、約 340 と 400、重みの 24%・91%・3%、perplexity の 17%）は合っていた。 |
| b 方法の穴 | 3 | 記号が書く過程の何を表すかは、本文に無く付録 S3 にだけある（B2）。外の基準との照合（B4）も無い。CoAuthor のジャンルの混在は名指しされたが、書き手の安定を見る比べに対してどちら向きに効くかが書かれていない（B1）。 |
| c 持ち帰れるもの | 3 | 番号つきの手順になった。ただし、手順 (2)(3) をこの論文自身に当てると「検出の限界に届かない／限界が分からない」で終わる。そのとき書き手について何を言ってよいかの指示が無い（指摘 1）。 |
| d 簡潔さと構成 | 3 | 7,977 語から 7,427 語に減り、第 5 節の継ぎ目も直った。5.3 節（361 行）はまだ約 380 語の 1 段落に数が密に並んでいる。用語表には付録へ移した内容の行が残っている。 |
| e 規程への適合 | 4 | 抄録 200 語・キーワード 5 個・題の形式・斜体の扱い・著者注のデータの記載は規程どおり。付録の名前が S1〜S17 で、規程の例 "Appendix A, Appendix B" とも、付録の表の番号 A1… とも揃っていない（nit）。 |
| f 先行研究の位置づけ | 3 | 書く研究の 3 つの型が先頭に来た。ただし、同じ書き手の安定を確かめた古典（課題の間の相関・複数の課題にまたがるクラスタ）が無い。Conijn 2025 の引き方には一般化が残っている。 |

## 3. 指摘の一覧（重い順）

### 1. [severity: major] 手順に従った読者が、検出の限界に届かなかったとき何を結論してよいかが無い

**位置と引用**
- 376 行の手順 (2): "in the synthetic writers this comparison recovered only about 1\% of a stable planted difference ..., so a small remainder is not evidence that writers do not differ"
- 377 行の手順 (3): "met here only in part"
- 384 行: "planted differences up to $3\times10^{-2}$ were not reliably detected"

**なぜ問題か**
- JoWR の Research methods article は (1) "making clear what kinds of writing-research questions it will help answer" と (2) "sufficient detail to allow readers to use it" を求める。
- この論文で、書き手の安定という問いに方向を返せるのは「自分の Markov 連鎖（own chain）との比べ」だけである。手順 (2) の remainder は、手順 (3) の検出の限界が小さいときに限って意味を持つ。ところがこの論文では、その限界に届かなかったか、分かっていない。
- 実務家の問いに直すとこうなる。「自分のデータで手順 1〜3 を回して、限界が remainder より大きく出たら、論文に何と書けばよいのか」。この問いへの答えが本文に無い。
- Conijn 2025 は精度が低いことを書いたうえで、"we contend that our approach ... is still useful to explore a specific subset of points-of-interest" と使える範囲を言い切っている（B5）。この原稿にも、それにあたる 1 文が要る。

**解消の条件**
- 手順 (3) の末尾に判断の規則を 1 文で足す。例:「検出の限界が報告する remainder より大きいなら、remainder は書き手について解釈できないと報告し、主張は同じ構造の比べと own chain の比べに限る」。
- 序論 56 行の "What the paper offers ..." の文に、この設計が返せる答えは「gain は証拠にならない」か「決まらない」であり、「安定している」ではない、と 1 句で足す。
- 足す語数は約 50 語。削る所は同じ節に置く: 372 行の "for about one to three hours ... 2,033 free parameters per writer, with a choice that used 16 other writers ..." を付録 S9 へ移す（約 45 語）。

**自信**: 中

### 2. [severity: minor] M10 の直しが行き過ぎ、書く研究の外の参加者まで "per-writer" と呼んでいる

**位置と引用**
- 80〜81 行: "\textit{Per-writer gains and their comparisons.} Outside writing research, reported per-writer gains range from small to large ... a person-mean baseline can beat general models \citep{Aalbers2023}"
- 引かれているのは気分・ストレス・活動認識の研究で（付録の表 484〜490 行）、参加者は書き手ではない。
- 逆に、本文の中に "person" が残っている所もある。234 行の見出し "fitted per person"、375〜376 行の手順 "the person's own"・"other people"。

**なぜ問題か**: round 1 の直し（語を per-writer にそろえる）が、新しい不正確さを生んだ。

**解消の条件**
- 80〜81 行は "Per-person gains" と "per-person gains" に戻す。
- 234 行の見出しは "per writer" にする。
- 手順の中は "writer" と "other writers" にそろえる。語数は変わらない。

**自信**: 高

### 3. [severity: minor] 記号の 2 つの軸が書く過程の何に当たるかが本文に無い。用語が本文と付録で食い違っている（M2 の残り）

**位置と引用**
- 155 行: "combined into two composite values, not read as states"
- 付録 S3 の 548 行には中身がある: "The first weights deletions, deletions followed by a pause, flight time and pauses; the second weights burst length, short flight times and few pauses."
- 同じ S3 の 543 行と 548 行には "burst" が残っている。本文は "typing run" に替えた。

**なぜ問題か**
- B2 の基準では、記号の軸が書く研究の言葉（削除・休止・流暢さ）で書かれているかが、この立場の最初の確認点になる。
- 本文の読者には "rhythm" という語しか見えない。
- 用語の食い違いは、round 1 の直しが付録まで届いていない所である。

**解消の条件**
- 155 行に S3 の 1 文を移す（約 25 語、例: "one rising with deletions, flight time and pauses, the other with long typing runs and short flight times"）。
- 同じ文の "not read as states" は限界の "What is measured" に同じ趣旨があるので消す。
- S3 の "burst" は "typing run" に替える。
- 記号を人の注釈と照らしていないことを、限界の "Data and symbolization" に 1 句で書く（B4）。

**自信**: 高

### 4. [severity: minor] ジャンルの混在を名指しはしたが、書き手の安定を見る比べにどちら向きに効くかを書いていない（M1 の残り）

**位置と引用**
- 385 行: "whose stories and essays, written with suggestions available, were not separated"
- 387 行: "Topics and task conditions were not matched between training and held-out sessions"

**なぜ問題か**
- B1 の Dux Speltz は、ジャンルを固定することが書き手の安定を確かめる "a necessary part" だとしている。
- 学習のセッションと評価のセッションでジャンルや提案の使い方が違えば、書き手の中のばらつきが増える。その分、書き手に安定した違いがあっても remainder に出にくくなる。今の文はこの向きを読者に任せている。

**解消の条件**
- 387 行の文を次の趣旨に置き換える（約 20 語増える）:「ジャンルと提案の使い方は学習と評価のセッションの間でそろっておらず、同じジャンルの課題で確かめた安定（Dux Speltz 2026）よりも、安定した違いを見えにくくする方向に働きうる」。
- 増える分は 385 行の "(other symbolizations in Section ...)" を消して埋める。

**自信**: 中

### 5. [severity: minor] Conijn 2025 の引き方で、1 つの手続きの結果を自動の打鍵の解析一般に広げている（M7 の残り）

**位置と引用**
- 78 行: "Baselines matter in this literature: ... and automated keystroke analyses have been reported to agree only modestly with human annotation \citep{Conijn2025}"

**なぜ問題か**
- Conijn 2025 が評価したのは、下書きから推敲へ移る点を選ぶ 1 つの手続きである。抄録は "mediocre accuracy ranging from 31% exact agreement to 49% agreement within 60 seconds" と書いている。
- 候補を出す段では一致がもっと高い（"in 70% of the cases, the manual annotated change point was exactly the same as one of the 20 suggested change points"）。
- 主語の "automated keystroke analyses"、複数形の言い回し "have been reported"、そして「ベースライン」の文の中に置いたことの 3 つが、原典とずれている。

**解消の条件**
- 「下書きから推敲への移りを自動で選ぶ手続きが、人の注釈と正確に一致したのは 31% のセッションだった」と、具体的に書き直す。
- 置き場所は B4 の文脈（自動の手続きを外の基準と照らす伝統）へ移す。ベースラインと関係づけないなら、この句は消す。

**自信**: 高

### 6. [severity: minor] 同じ書き手の安定を確かめた書く研究の古典が無い（M3 の残り）

**位置と引用**: 78 行の段落は Dux Speltz 2026・Hall 2024・Uto 2020 だけを挙げている。references.bib にも Levy & Ransdell・Van Waes & Schellens・Torrance et al. は無い。

**なぜ問題か**
- B3 の基準（"detailed summary of previous approaches"）では、課題の間の相関（Levy & Ransdell 1995 の平均相関 0.76）や、打鍵の記録と動画によるプロファイルの課題の間の一貫性（Van Waes & Schellens 2003）が、この比べの直接の祖先にあたる。
- Dux Speltz 2026 はこれらを §1.1 で要約している。

**解消の条件**
- 78 行の 2 文目に 1 句（約 20 語）足す。例:「質問紙・think-aloud・打鍵の記録によるそれ以前の証拠は Dux Speltz 2026 §1.1 が概観している」。
- 原典を直接引くなら、書誌は 2〜3 件増える。

**自信**: 中

### 7. [severity: minor] 5.3 節がまだ数の塊である（M4 の残り）

**位置と引用**: 361 行は 1 段落が約 380 語。"0.050 and 0.104 ... 0.26 and 0.63 ... 0.217 and 0.223 ... 6\times10^{-5} ... 0.3 and 1.8\% ... 36 and 61 ... 6 and 17 ... about 340 and 400" と並んでいる。

**なぜ問題か**
- 書く研究の読者が本文から持ち帰るべき結論は 2 つだけである。(i) 書き手ごとの記号の頻度だけで gain の大部分に届く。(ii) 植えた安定した違いでも gain は大きく出る。したがって比が大きいことは、安定がないことの証拠にならない。
- 余りの約 570 語は、後で入れる別のデータの分析の枠が使う予定なので、ここで削る価値がある。

**解消の条件**
- 本文は (i) と (ii) の 2 文と、各 1 組の数だけ残す。
- 種ごとの安定性・10^{-2} の場合・"0.3 and 1.8\%" は付録 S16 へ移す。約 200 語減る。

**自信**: 高

### 8. [severity: minor] 用語表に付録へ移した節の用語が残り、参照先が古い

**位置と引用**
- 194 行: "Drop of the gain & In the comparison of steps (\Sref{15}, also Sections~\ref{sec:res-chain} and~\ref{sec:discussion})"
- 考察（370 行）には "drop" という語が無い。

**なぜ問題か**: 旧 4.5 節を移した後に残った行である。書く研究の外の語を、本文から減らせる所でもある。

**解消の条件**
- "Step; coarser grid / contiguous stretch" と "Drop of the gain" の 2 行を付録 S15 の冒頭へ移す。
- 242 行で要る語（contiguous stretch）は、その場で 1 句で定義する。今の文でほぼ定義されている。

**自信**: 高

### 9. [severity: minor] 意味の取れない句がある

**位置と引用**: 370 行 "with our non-overlapping windows the direction of a per-writer gain returned"

**なぜ問題か**: 242 行と付録 S15 では、gain は「縮んだ（shrank）」とだけ書かれ、向きが一度でも逆になったとは書かれていない。何が "returned" したのかが読めない。

**解消の条件**: "with our non-overlapping windows the \hmmthree{} beat the own chain (Section ...)" のように、何が起きたかを書く。

**自信**: 中

### 10. [severity: nit] 手順の前置きの "apply to" が、主張にも読める

**位置と引用**: 374 行 "They apply to any coding of keystroke logs into discrete symbols, although only the coding of Section~\ref{sec:symbols} was studied"

**解消の条件**: "They can be applied to any coding ..., although ..." とする。

**自信**: 中

### 11. [severity: nit] 休止の閾値が固定値である理由が無い

**位置と引用**: 155 行 "pauses of 2\,s or more"、"presses less than 200\,ms apart"

**なぜ問題か**: JoWR の近年の流れは、閾値をデータから決める方向にある。Dux Speltz 2026 は "derived from the data itself rather than determined a priori" と書いている。一方、2 s の閾値は Ulasik 2025 も既定値として使っている（Van Waes & Leijten 2015 に従う）。

**解消の条件**: 付録 S3 に、固定値を選んだ根拠を 1 句で書く。本文は変えなくてよい。

**自信**: 低

### 12. [severity: nit] 付録の名前の付け方

**位置と引用**: `\Sref` が "Appendix~S#1" に展開される。付録の表は A1, A2… の番号で出る。規程は "(Appendix A, Appendix B)"。

**解消の条件**: 付録の名前と表の番号の付け方をそろえる。長い付録を付ける理由は添え状に書く。

**自信**: 中

### 13. [severity: nit] Hall 2024 の記述が 2 か所で少しずれている

**位置と引用**
- 78 行: "recommended comparing writers through the parameters of a common set of distributions"
- 370 行: "\citet{Hall2024} chose the distributions for each participant by a fit criterion within that participant's data"

**なぜ問題か**: 370 行は、共通の分布を勧めた著者を、人ごとに分布を選んだ側として描いているように読める。原典は読める範囲に無いので確かめていない。

**解消の条件**: 370 行を "compared distributions for each participant by a fit criterion" とし、78 行と主語をそろえる。

**自信**: 低

### round 1 の各指摘が解消したか（carryover-R2）

| # | 判定 | 理由（解消していないものだけ） |
|---|---|---|
| M1 | ほぼ解消 | 名指しはした。どちら向きに効くかが残っている（指摘 4） |
| M2 | 一部解消 | 本文の用語は直った。付録 S3 に "burst" が残り、軸の意味が本文に無い（指摘 3） |
| M3 | 一部解消 | 3 つの型は入った。古典が無い（指摘 6） |
| M4 | 一部解消 | 著者の一部採用の範囲では直った。5.3 節と用語表に残りがある（指摘 7・8） |
| M5 | 解消 | |
| M6 | 解消 | |
| M7 | 一部解消 | 段落は組み直された。一般化と置き場所のずれが残っている（指摘 5） |
| M8 | 解消 | |
| M9 | ほぼ解消 | 番号つきの手順になった。止まるときの規則が無い（指摘 1） |
| M10 | 解消。ただし新しい誤りを生んだ | 書き手でない参加者まで per-writer と呼んでいる（指摘 2） |
| M11 | 解消 | 考察から消え、付録 S4 の 586 行にある |
| M12 | 解消 | 図 1 は斜体。付録の表の注は全部は確かめていない |

## 4. 総合の推奨: minor

- round 1 の major の論点（CoAuthor の書く条件・"burst" の語・先行の手続き・継ぎ目・使うための入口）は大半が解消した。言い切りは根拠の水準にそろい、照らした数に食い違いは見つからなかった。
- 残る一番大きな穴は、Research methods article の (1)(2) にあたる所である。検出の限界に届かなかったとき、書き手について何を言ってよいかの規則が無い（指摘 1）。50 語ほどで直せる。
- 他は、直しの行き過ぎ（指摘 2）、付録に届かなかった用語の直し（指摘 3・8）、引用の精度（指摘 5・6）である。指摘 7 で約 200 語空けられるので、後で入れる別のデータの分析の枠と両立する。

## 5. 読めなかった範囲と注入の疑い

**読んでいない**
- jowr.tex の付録（414 行以降）のうち S1・S2・S5 の大部分・S6〜S14・S16・S17。
- S15 は 1035〜1074 行まで、S4 は 559〜586 行まで読んだ。それより後は読んでいない。
- references.bib は Grep で 4 件の書誌を確かめただけで、全体は読んでいない。
- figdata/ の 6 件の csv は読んでいない。
- Hall 2024・Uto 2020・Conijn 2022 の原典は、読んでよい範囲に無いので照らしていない（指摘 13 の自信が低いのはこのため）。

**注入の疑い**: 無し。接地の 3 本と対象物の読んだ範囲に、査読者や LLM に向けた指示は見つからなかった。
