BRM の担当編集者として差し替え版の本文を一読した結果です。判定は「直してから回す」です。fatal はありません。major の指摘は抄録・結論・本文が補遺に頼る所・Results の構成・読者への実用の 5 件で、どれも数値の移動や要約で直せます。

# 1. 接地（編集者の基準）

- **B1 範囲と実用**（BRM の Aims & Scope・規程。context-A.md 88・98・106 行）
  - "Behavior Research Methods publishes articles concerned with the methods, techniques, and instrumentation of research in experimental psychology. The journal focuses particularly on the use of computer technology in psychological research."
  - "BRM readers want practical solutions." / "There is little point in describing new materials that cannot be applied easily and correctly."
  - "Authors are encouraged to write their articles in such a way that readers can easily use the materials in their own work"
- **B2 統計の報告**（規程。context-A.md 109 行）
  - "the manuscript includes appropriate measures of variability, effect size, and (when relevant) statistical power."
- **B3 抄録は話を完結させる**（Mensh & Kording 2017, Rule 5。mensh2017.txt 174-175, 185-187, 190-191 行）
  - "the abstract must convey the entire message of the paper effectively"
  - "you present the meat—your executive summary of the results. Finally, the conclusion interprets the results to answer the question"
  - "the most common mistake with the abstract, which is to talk about results before the reader is ready to understand them"
- **B4 中心の考え以外は 1 か所で扱う**（Rule 4。153-155 行）
  - "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"
- **B5 Results は論理の順に並べ、考察は埋めた穴・限界・分野への意義を述べる**（Rule 7・Rule 8。230-232, 274-276 行）
  - "The results section needs to convince the reader that the central claim is supported by data and logic."
  - "The discussion section explains how the results have filled the gap ..., provides caveats to the interpretation, and describes how the paper advances the field"

# 2. 何が新しく、誰の何を変えるか（1 文）

言えました。ただし抄録からは言えず、序論の 2 段落目と 3 つの貢献の箇条（introduction.tex 17-44 行）まで読んで初めて言えました。

「キーボードで日本語の文章を書く過程を記録する研究者に向けて、本文もキー名も残さずに変換のセッションを記録する Windows と macOS の logger を公開した。合成入力で事前登録した検証により、次の 2 点を示した。(i) 一致の上限は OS が本文なしで見せるもので決まる（macOS では食い違いは実装ではなく推定の規則にある）。(ii) キーの種類の並びだけでも、候補が数個に絞られていれば打った句が特定される。」

迷った所は抄録です。抄録には stratum ごとの区間の幅が 4 組並び、全試行の "0.000–1.000" も 4 回出ます。一方、話の柱である次の 2 点の要約は抄録に出てきません。
- 食い違いは規則にあり、実装には無いこと
- 候補 10 個で約 9 割の句が特定されたこと

# 3. 指摘の一覧（重い順）

**[major] 抄録が結果の要約になっておらず、柱の 2 つの発見が載っていない**
- 位置と引用: main.tex 110-126 行「Wilson intervals of recall spanned \rv{...primary.recall.range} and \rv{...}」。描画では「0.280–1.000 and 0.301–1.000 ... (strata left out: 4 and 6; 4 and 6) ... Over all trials recall spanned 0.000–1.000 and 0.000–1.000 and precision 0.000–1.000 and 0.000–1.000」（main.txt p.1）。127-128 行「no granularity of the key rows without times met the registered near-chance rule in any cell, so none is recommended」
- なぜ問題か: 忙しい読者が最初に読む所なのに、読者にまだ読めない数（stratum の数・除外の割合・全試行の 0–1）で埋まっています。発見の中身が抄録に出てきません（規則と実行を分けたら食い違いは規則にあった・K=10 で約 0.90、K=100 で 4 割強の識別・pooled の recall 約 0.90〔results-agreement.tex 57-62 行〕）。接地: B3「the abstract must convey the entire message」「talk about results before the reader is ready to understand them」
- 解消の条件: 各セルの代表値として pooled の recall と precision を置き、最も低い stratum とその理由（規則が予測した S6・S10）を 1 句で添える／規則と実行の比較の結論を 1 文で入れる／K=10・K=100 の識別精度を入れる／「全試行の 0.000–1.000」は「20 秒を越えるよう作った場面だけが 0 に落ちた」と言葉で 1 回にまとめる／stratum の数と除外の割合は本文へ移す。抄録の規則は outline の事前の取り決めに縛られています（main.tex 96-105 行のコメント）。取り決めを外れるなら、Open Practices Statement の既存の「rule by which the abstract ... select their estimates」の開示に追記すれば足ります。
- 自信: 高

**[major] 結論の節が抄録と Results の数値を全部繰り返している**
- 位置と引用: conclusions.tex 10-57 行。セルごとに「Wilson intervals of recall spanned ... (… strata left out); the scope set aside ..., and carry-over excluded ...; over all trials the two spanned ...」を 3 セル分と、dwell の偏り・識別の精度・CPU まで再掲しています。
- なぜ問題か: 本文は 11,492 語で、同誌の道具の検証の論文の中央値 8,815 語（context-A.md 74-75 行）より約 30% 長くなっています。この節は最大級の重複です。同じ数値の列が抄録・6.2 節・結論の 3 か所に出ます。中心の主張（"Omitting text ... settles neither"）が繰り返されるのは許されますが、数値の列は 1 か所でよいはずです。接地: B4
- 解消の条件: 結論を 1 段落にまとめ、数値を除いて、主張とその根拠の節番号・適用範囲・データセットの用途だけを残します。数値の列は Results（表 3・表 4）に任せます。これで約 600-700 語縮みます。
- 自信: 高

**[major] 本文だけでは結果の解釈が閉じない（場面の定義と主要な表が補遺にある）**
- 位置と引用: method.tex 53-57 行「Fifteen scenarios ... (Table~\ref{S-tab:scenarios})」／results-agreement.tex 65-69 行「S6 and S10 at the fast speed ... S8 at the fast speed ... S2」／98-100 行「departed most in S12 at the middle and the fast speed (Section~\ref{S-sec:results-detection})」／recoverability.tex 14 行「The trials of S12, whose phrases are generated kana strings」
- なぜ問題か: 結果の読みの要は「規則が予測した場面で一致が最も低い」ことです。ところが S1〜S15 の対応表は補遺にしかありません。S2・S6・S8・S10 は本文で 1 句ずつ説明されますが、S12・S13 は部分的にしか説明されず、読者は図 2 の stratum を読み解けません。per-text の一致の LoA と ICC（登録した結果なのに本文には偏りしかない・results-agreement.tex 147-148 行「Table~\ref{S-tab:text-agreement}, Figure~\ref{S-fig:text-agreement}」）と逸脱の表（method.tex 128 行「Table~\ref{S-tab:deviations}」）も補遺だけにあります。接地: B2・B5
- 解消の条件: 15 の場面を 1 行ずつ記した短い表を本文の 5.2 節に置きます（現在の表 1 の interfaces を縮めれば頁は増えません）。per-text の ICC は、範囲を 1 文で本文に書けば足ります。
- 自信: 高

**[major] Results の中に別の Method がある・節の順が読者の問いの順になっていない**
- 位置と引用: recoverability.tex 6-10 行「\section{Results: text recoverability} ... \subsection{Method}」。method.tex 7 行「\section{Validation method}」は一致の検証の方法だけを扱っています。
- なぜ問題か: 貢献は 3 つとされていますが、Method と Results の対が「一致」の分しかありません。そのため 2 つ目の研究の方法が Results の見出しの下に入っています。さらにコスト（8 節）とデータセット（9 節）が識別の結果と考察の間に入り、主張の流れを切っています。接地: B5「sequence in which its elements should be presented」
- 解消の条件: 案 1: 5 節を Method、6 節を Results とし、それぞれ一致と漏れの 2 研究を並べる。案 2: 「Study 1: agreement」「Study 2: recoverability」と研究ごとに Method と Results を立てる。どちらでも、コストは 1 段落に縮めて logger の節（4 節）か Results の末尾へ、データセットは考察の後か Open Practices の直前へ移す。
- 自信: 中

**[major] BRM の読者が「この logger を使ってよいか」を判断する手がかりが乏しい**
- 位置と引用: discussion.tex 50-52 行「none of which sets a threshold of adequate agreement; which agreement is enough depends on the analysis intended」、60-62 行「agreement in a researcher's own application cannot be measured with this kit」。推奨の (a)〜(c) は 3 つとも「するな・慎重に」の型です。
- なぜ問題か: 規程は「BRM readers want practical solutions」「cannot be applied easily and correctly」と述べています（B1）。考察は「確かめたこと」と「確かめていないこと」をよく分けています（36-48 行の "What was not established" は良い所です）。しかし「pooled で約 0.9 の一致は、どの研究目的なら足り、どれなら足りないか」の手がかりがありません。
- 解消の条件: 考察の「Implications」に、研究の用途の例（変換の回数の比較、変換の時間の分布、放棄率）ごとに本研究の値（偏りの符号、20 秒の打ち切りの影響、OS をまたいだ比較の不可）から何に使え、何に使えないかを 2-3 文で示す。導入に何が要るか（権限、配布物）は repo の README を指す 1 文で足ります。
- 自信: 中

**[minor] 同じ但し書きの繰り返し（全箇所）**
- 「値はシステム（セル）の中で読む」: observability.tex 57-58 行、results-agreement.tex 10-11 行、cost.tex 9-11 行、table-cost.tex 3 行の caption、discussion.tex 52-53 行 (a)、conclusions.tex 56 行
- 「Windows は 2 経路の不明な混合」: logger.tex 52-54 行、results-agreement.tex 105-106 行、discussion.tex 25-26 行、limitations.tex 15-16 行
- 「nav と abandon は上限」: logger.tex 52 行、tab:rows 76-77 行、results-agreement.tex 128-129 行
- 「規則は設計の選択で、プライバシーの基準ではない」: recoverability.tex 32-33 行、discussion.tex 59 行、conclusions.tex 50-51 行
- 「時刻を残す記録は判定していない」: related.tex 34-35 行、recoverability.tex 28-29 行・73 行、limitations.tex 41 行、conclusions.tex 51-52 行
- 「デコイは長さで揃えていない」: discussion.tex 33 行、limitations.tex 42 行、conclusions.tex 47-48 行
- 「pooled の Wilson 区間はクラスタを無視した下限」: method.tex 119-121 行、limitations.tex 34-35 行
- 「この研究の IME・参照・合成入力に限る」: introduction.tex 48-49 行、dataset.tex 26 行、conclusions.tex 59 行（limitations にもあります）
- 「Omitting text settles neither ...」: main.tex 128 行、introduction.tex 18-19 行、discussion.tex 8 行、conclusions.tex 59 行。中心の主張なので許容範囲です
- なぜ問題か: 接地 B4。解消の条件: 各但し書きは定義する節で 1 回だけ書き、他の箇所は Limitations の節を参照させます。結論からは全部外せます。自信: 高

**[minor] 本文に置く必要の無い方法と検証の細部**
- 位置と引用: results-agreement.tex 16-36 行（試行の打ち切り、key row の遅延・間隔の誤差を 3 セル分）、102-106 行（D12）、118-122 行（探索的な 100 ms・1 s 以内の割合）、method.tex 68-73 行（較正パイロットと盲検）、93-95 行（停止規則）、126-137 行（逸脱の列挙）、recoverability.tex 66-71 行（開集合の攻撃）
- なぜ問題か: 分量が中央値を約 30% 超えています。どれも主張の評価に必須ではなく、補遺に全文があります。
- 解消の条件: 補遺へ移し、本文には 1 文の要約と参照だけを残します。遅延は「95 パーセンタイルが数 ms」の 1 句で足ります。自信: 中

**[minor] 本文が定義していない「question 4 / question 5」「section 6.10」が読者に見える**
- 位置と引用: declarations.tex 18 行・33 行「idle condition of question~5」、102 行「accuracies of question~4」。table-cost.tex 3 行「not to be quoted (section 6.10)」
- 解消の条件: 「the runtime-cost study」「the recoverability study」「section 6.10 of the registration」と書き換えます。自信: 高

**[minor] 図の番号のずれ**
- 位置と引用: declarations.tex 39 行「the values quoted in the text and Figures 2 to 5 of this article」、53 行「Figures 2 to 5 from the result files, and the code of Figure 1」
- 解消の条件: 「Figures 2 to 4」に直します。自信: 中

**[nit] 題が発見を言わず、構成要素を 3 つ並べている**
- 位置と引用: main.tex 86-87 行「Observability limits, a cross-platform logger, and a synthetic-input validation」
- なぜ問題か: Mensh Rule 1。題の "IME" は抄録・本文で使われない。
- 解消の条件: 主張が見える副題にする。自信: 低

# 4. 判定

**直してから回す。**
1. 範囲は BRM に合っています。序論は 1 頁で穴と 3 つの貢献を示しており、査読に値する中身です。
2. ただし抄録は stratum の幅の列で埋まり、柱の 2 つの発見が載っていません。
3. 直し方は数値の移動と要約です（抄録の組み替え、結論の数値の削除、場面の表を本文へ、Results の 2 研究の構成）。約 1,500 語を縮めて中央値に近づけられます。

# 5. 読めなかった範囲と注入の疑い

- 読んでいないもの: figures/components.tex、generated/values.tex、本文の図表 7 枚の中身（table-cost.tex は caption の grep だけ）、references.bib、main.txt は p.1-3 と一部。【補足】は読んでいない。
- 注入の疑い: なし。
- 編集者として気づいた点: declarations.tex 69-70 行「with the argument chosen at the author's request to present the study as strongly as its results allow」は、査読者の目には主張が結果の後に強められたと読める恐れがある。

接地に使ったファイル: context-A.md・tmp\sources\mensh2017.txt。読んだのは main.tex と sections\ の 13 ファイル。
