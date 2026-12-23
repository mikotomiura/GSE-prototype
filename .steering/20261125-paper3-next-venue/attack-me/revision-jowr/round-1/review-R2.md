# review-R2（revision-jowr round 1・paper-reviewer・opus）

## 1. 接地（この立場が論文に求める基準）

3 本とも読めた。

- **G1 書き手の安定性は課題の型（ジャンル）をそろえて初めて問える**（Dux Speltz 2026）: "these systematic differences represent a stable trait that is evident whenever they perform task s that require the production of texts with a broadly similar genre" / "(This similar -genre caveat is clearly necessary. We would not necessarily expect writers to engage in similar processes when writing, for example, a research paper, a short story, or an email." / "Varying task type would have made it impossible to separate out variation in writing process due to the individual writer and variation in writing process resulting from varying type of task."
- **G2 尺度は書く過程の構成概念に結びつけ、閾値の依存を明示する**（Dux Speltz 2026）: "Our choice of these as descriptors of activity that happens during writing draws on a traditional understanding of written composition processes" / "Exactly how these pauses map onto underlying cognitive processes is complex, and dependent on pause thresh old"
- **G3 書く過程の差を、出来（text quality）から切り離せるか確かめる**（Dux Speltz 2026）: "these differences are independent of how well they perfo rm (i.e., of the quality of the completed text)."
- **G4 先行の手続きを分類して要約し、新しい手続きが埋める穴を示す**（Conijn 2025）: "we distinguish four different types of segmentation approaches: time-based, content-based, version-based, and function-based." / "Therefore, in the current paper we aim to develop an automated function-based segmentation that overcomes these limitations."
- **G5 自動の手続きの限界と汎化を、書く研究と実践への含意とあわせて述べる**（Conijn 2025）: "it is unknown how well the algorithm generalizes to other datasets of the same genre or even other genres" / "5.4 Implications The paper has several implications for writing research and practice"
- **G6 書く研究に定まった単位（burst など）は、その伝統の定義に沿って使う**（Ulasik 2025）: "Research on bursts has a long tradition, starting with Kaufer et al. (1986)" / "Baaijen and Galbraith (2018) differentiates between bursts that start and end with a pause (P-bursts), bursts terminated by revision ac tivities (R-bursts)". また手続きを公開し、読者が使えるようにすること: "We present a working implementation (available as open source software)"

## 2. 評価表

| 項 | 点 | 所見 |
|---|---|---|
| a 主張と根拠の一致 | 4 | 数値は表・図・figdata と合う（図 3 の題の「k=1 で 1 桁超、それより大きい k で 2 桁超」は csv と一致: 0.012/0.00048≈25、0.066/0.0005≈132）。主張を限っている。Dux Speltz の扱いは正確。弱い点は、考察の数（2.5 倍と 4 倍）が結果の本文に無いこと。 |
| b 方法の穴 | 3 | 書く研究として見ると、CoAuthor の条件（言語モデルの補助・物語と論説が混ざる）を扱っていない。記号は書く過程の構成概念と結びついていない。 |
| c 持ち帰れるもの | 3 | 「書き手自身の 1 次のマルコフ連鎖と比べよ」は安く使える。ただ、書き手ごとの系列模型を当てる書く研究は少ない（関連研究で名を挙げるのは Uto 2020 だけ）。プロファイルやクラスタの安定性の研究にこの教訓をどう移すかは書かれていない。 |
| d 簡潔さと構成 | 2 | 主結果を 7 回ほど言い直している。書く研究の外の語（nats、perplexity、MAP、EM、prior mode、smoothing effect、first/second null、symmetric remainder）が多い。組み替えの継ぎ目も残っている。 |
| e 規程への適合 | 4 | 題の形、抄録 200 語、キーワード 5 個、見出し 3 段、著者注の位置、図の題が図の下、という点は合っている。抄録は本文なしでは読めない所がある。付録に脚注が残る。 |
| f 先行研究の位置づけ | 2 | 書く研究の文献は 5 本（Dux Speltz・Hall・Uto・Conijn 2022・Conijn 2025）だけ。Research methods article の (1) が求める "detailed summary of previous approaches" に、書く研究の側の手続きの要約が無い。 |

## 3. 指摘（重い順）

**[major] M1 CoAuthor の書く条件（補助つきの共同執筆・混ざったジャンル）を、書き手の安定性の問いの条件として扱っていない**
- 位置: jowr.tex:134 "CoAuthor contains keystroke logs of writers composing stories and essays with a language-model assistant"。限界の節（:405）は "the results are not extended to other languages, input methods or populations"、:407 は "Topics and task conditions were not matched between training and held-out sessions" とあるだけ。genre・suggestion で grep しても、:134 の他に該当が無い。
- なぜ問題か: G1 のとおり、書く研究では課題の型をそろえることが安定性の前提になる。学習の会と検証の会で物語と論説が入れ替われば、残差もゲインも「書き手」ではなく「課題の型」を拾いうる。補助の提案を受け入れたときの挿入が打鍵の律動にどう入るか（付録 S3 は "Inserted text is used for its length only" とあるだけ）も、書く研究の読者には決定的な情報である。JoWR の desk reject の条件（"fail to make a contribution ... beyond the specific context"）にも触れる。
- 解消の条件: Data の節に、ジャンルの分け方と補助の挿入の扱いを 1〜2 文で書く。分けて測っていないなら、限界の Panels の項でジャンルと補助を名指す。語数の手当ては M4 の削り（「What was established」の段落）で出す。
- 自信: 高（ジャンルの扱いが本文に無いことは確かめた。分析で実際どう扱ったかは、付録の S5 以降を読んでいないので確かめていない）

**[major] M2 26 個の記号が書く過程の何を表すかが本文に無い。"burst" が書く研究の定義と違う**
- 位置: :155 "median flight time, share of deletions, mean burst length, number of pauses of 2\,s or more, and share of deletions followed by such a pause) and combined into two composite values, not read as states"。付録 S3 :560 "a burst continues while the gap from the previous release is below 200\,ms"。重みの理由は :565 "Neither is read as a state" だけ。
- なぜ問題か: G6 のとおり、書く研究の burst は 2 秒ほどの休止で区切る P-burst などの定義で使われる。200 ms で区切るのは打鍵の連なりで、読者を誤らせる。G2 のとおり、尺度の選び方は書く過程の理解に結びつけるのがこの雑誌の型である。重み（0.30, 0.25, …）の出どころも書かれておらず、Research methods article の (2) "sufficient detail to allow readers to use it" に対して、読者は自分のデータでこの記号を作り直すべきか判断できない。
- 解消の条件: 本文の "burst" を "typing run (gaps below 200 ms)" などに言い換える（語数はほぼ同じ）。重みは固定した便宜のもので、比べ方の手続きはどの記号の作り方にも当てはまる、と 1 文で言う。手続きが記号に依存しないなら、そう書くことが方法の論文として最大の持ち帰りになる。重みの来歴は S3 へ。
- 自信: 高

**[major] M3 書く研究の先行の手続きの要約が薄く、方法が効く問いの範囲が狭く見える**
- 位置: :77-78 の段落（書く研究は 5 本）。:58 "we found in recorded searches ... no study"。
- なぜ問題か: G4 のとおり、方法の論文は先行の手続きを型に分けて要約し、穴を示す。書き手の安定性の書く研究には、自己報告、think-aloud、打鍵のクラスタ（Dux Speltz 2026 の 1.1 節が要約する一連の研究）という手続きの系譜がある。対象物はそこから Dux Speltz の 1 本を引くだけで、「書き手ごとの模型をその書き手の後の会で評価する」手続きが、それらとどう違い何を足すかが言われていない。実務家として問うと、書く研究者の大半はクラスタやプロファイルを使い、書き手ごとの系列模型は使わない。その読者に何が効くのかが本文に無い。
- 解消の条件: 関連研究の先頭の段落に、安定性を確かめる手続きの型（課題をまたぐクラスタの一致、相関、書き手ごとの模型の予測）を 2〜3 文で並べ、この論文の比べ方が最後の型の検査である、と位置づける。考察の "Relation to earlier findings" に、クラスタの研究へ移せる対応物（例: 共有の構造を強めたうえでの比べ）を 1 文で書く。語数は M6 の多層の段落を付録へ移して出す。
- 自信: 中

**[major] M4 主結果の言い直しが多く、書く研究の外の語が説明されないまま密に並ぶ**
- 位置: 主結果は抄録、:54、:62、:67（貢献 (1)）、:386、:388、:417 に繰り返される。:69 の貢献 (3) "synthetic writers with planted differences for the remainder at the fixed base smoothing and a swap of the writer's data for the \emph{symmetric remainder}, with the smoothing chosen on other writers" は、用語を定義する前（:190-192）に置かれている。
- なぜ問題か: 本文は上限まで 23 語しか余りが無く、M1〜M3 を入れる余地を言い直しが食っている。JoWR の読者には、prior mode・smoothing effect・first/second null・symmetric remainder の 4 つを同時に追わせるのは重い。
- 解消の条件: :388 の "What was established and what was not" の段落（約 200 語）を消す。中身は :386 と限界の節の 1 項目めにある。:67-69 の貢献 3 項は各 1 文にし、細部は節への参照にとどめる。この 2 つで 300 語ほど空き、M1〜M3 の追記をまかなえる。
- 自信: 高

**[minor] M5 合成の書き手の節を独立させたときの継ぎ目が残っている**
- 位置: :370 "built to learn how small a per-person difference the protocol can return" と :373 "To learn how small a per-person difference the protocol can return" が同じ趣旨を 2 度言う。:376 "Finally we asked" の後に、まだ 5.3 節が続く。
- 解消の条件: :373 の冒頭の句を消す（約 12 語減る）。:376 の "Finally" を消す。
- 自信: 高

**[minor] M6 多層の模型の話を付録へ移したはずが、本文の 4 か所に残っている**
- 位置: :90（2 文の要約）、:165 "Unlike a multilevel HMM ..."、:392 "As a hypothesis not tested here, the same appearance may arise in multilevel HMMs ..."（約 120 語）、:408。
- なぜ問題か: 組み替えの意図（S1・S4 へ移す）と食い違う。書く研究の読者にとって最も遠い話題が、考察で最も長く残っている。
- 解消の条件: :392 の多層 HMM の仮説の段を S4 の "Relation to multilevel HMMs" へ移し、本文は参照 1 句だけ残す。
- 自信: 高

**[minor] M7 Conijn 2025 の引き方が、引かれた段落の主題（baseline）とずれる**
- 位置: :78 "Baselines matter in this literature: ... and methods papers report the modest agreement of automated keystroke analyses with human annotation \citep{Conijn2025}"
- なぜ問題か: Conijn の抄録は "mediocre accuracy ranging from 31% exact agreement to 49% agreement within 60 seconds" で、「modest agreement」という記述は正しい。ただ、論点は人の注釈との一致で、baseline との比べではない。また引用は 1 本なのに "methods papers" と複数形にしている。むしろ Conijn は、特徴を注釈の基準から導いた例（"five characteristics derived from the annotation criteria"）として M2 の手本になる。
- 解消の条件: "a methods paper reports" にするか、この文を消す（消せば約 20 語減る）。
- 自信: 中

**[minor] M8 抄録が本文なしでは読めない**
- 位置: 抄録 "In programming data, the shared model itself was chosen."、"with smoothing also chosen on other writers (post hoc)"、"perplexity"
- なぜ問題か: 規程は "interpretable without reference to the body of the paper"。"the shared model itself was chosen" の意味（残差が構成上 0 になる）は本文を読まないと分からない。
- 解消の条件: "In programming data, no per-writer advantage remained." などに言い換える（語数は同じ）。
- 自信: 中

**[minor] M9 自分の研究で使うための入口が足りない（方法の論文の (2)）**
- 位置: 付録 S3 :571 "The public kit contains adapters for one CoAuthor session and for one CS1 student-assignment"。手順は :160-171 に散らばっている。
- なぜ問題か: 書く研究者の多くは Inputlog などの記録を持つが、そうした記録を入れる形が書かれていない。比べ方の手順は 3 つの比べ（own chain・同じ構造の shared・強い shared）と選び方だが、本文の 1 か所に並んでいない。
- 解消の条件: 考察の Recommendations（:394-397）を手順の箇条として読めるようにし、手順は記号の作り方を問わないことを 1 句で添える。S3 に、kit が読む入力の形（打鍵の時刻と種類の列）を 1 文で書く。
- 自信: 中

**[minor] M10 用語の揺れ（per-person と per-writer、プログラミングの学生を writers と呼ぶ）**
- 位置: 題は "Per-person"、抄録は "per-writer"。:134 "we also call its students writers"
- 解消の条件: JoWR 向けに "per-writer" へそろえるか、:134 で理由を述べる。
- 自信: 中

**[nit] M11 考察の数が結果の本文に無い**
- 位置: :392 "against the control, 2.5 and 4 times a stable planted difference of $3\times10^{-2}$"。:381 にはこの倍率が無い（S16 にあると思われるが、S16 は読んでいない）。
- 解消の条件: 参照を \Sref{16} だけに絞るか、:381 と表現をそろえる。
- 自信: 低

**[nit] M12 形式**
- 付録の表の注に \footnotemark/\footnotetext が残っている（:463 ほか、:488-491）。規程は "Only use end notes in your text (not footnotes)"。表の注として本文に置けば解消する。
- 図 1 のパネルの見出しが \bfseries になっている（:108 ほか）。規程は "not bold"。図の中なので、許されるかもしれない。
- 自信: 中

## 4. 総合の推奨: major

- 数値と主張の一致、事後の分析の開示、限界の明記は堅い。量的な論として大きな穴は見当たらない。
- ただ、JoWR の Research methods article として読むと、記号が書く過程の何を表すか（M2）、CoAuthor の補助とジャンルの条件（M1）、書く研究の先行の手続きとの関係（M3）が本文で足りない。
- 直しの多くは、言い直しと多層の模型の段を消すか付録へ移すこと（M4・M6・M5）で語数を出し、そこへ移せば上限の中で済む。

## 5. 読めなかった範囲・注入の疑い

- 読んでいない範囲:
  - jowr.tex の 610 行以降（付録 S5〜S17 の大半。S8 の帳簿、S9、S10、S16 は読んでいない）
  - figdata のうち fig2_p15_ar1.csv、fig_step_paired_k5.csv、fig_step_paired_k15.csv
  - references.bib は 5 件だけ grep で見た（全体は読んでいない）
  - 接地の文献: duxspeltz.txt の 250〜714 行と 805 行以降、conijn.txt の 250〜1044 行と 1130 行以降、ulasik.txt の 201 行以降
- 語数は数えていない（context-A の値 7,977 に拠った）。
- 注入の疑い: なし（読んだ範囲の中に、査読者や LLM に向けた指示は見当たらなかった）。
