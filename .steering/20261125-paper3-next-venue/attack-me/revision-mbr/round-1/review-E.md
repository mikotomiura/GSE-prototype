# review-E（revision-mbr round 1・MBR の担当編集者のデスク判定）

読んだもの: brief-E.md・context-A.md・carryover-common.md・mensh.txt（Rule 1〜8）・mbr.tex（全文）。references.bib は Molenaar2004・ParkChow2024・ParkFisher2024・Altman2007・AartsHaslbeck2025 だけを確かめた。mbr-figures.tex は注入の検査の grep だけ（判定はキャプションの一覧で）。補足は読んでいない。

## 1. 接地
- E1（MBR）: "judged by their accessibility to a wide audience, potential to change the field, and innovativeness"・"research articles that advance or evaluate current quantitative methods"
- E2（MBR）: "a wide audience of quantitative methodologists and substantive researchers who wish to use advanced methods in their work"
- E3（Mensh & Kording Rule 1）: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."
- E4（Rule 4）: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"
- E5（Rule 5・6・8）: "what is missing in the literature (i.e., the specific gap) and why that matters"・"describes how the paper advances the field by providing new opportunities"
- E6（MBR）: 40 頁・200 語・"Quantitative method articles must include a numerical example and software code"

## 2. 1 文
「個人ごとの系列の模型が同じ構造の共有模型に勝つ利得（最大 0.19 nats/記号）は、本人の 1 次マルコフ連鎖と、他の人で選んだより強い共有構造とに比べると 30 倍以上縮む。だから人ごとに模型を持つかを予測の利得で決める研究者は、この 2 つの比較を併記してから利得を信じるべきだ。」言える。迷った所: (a) 序論の第 3 段落は集中縦断データ一般へ広げるが、証拠はキーストロークの公開データ 1 本だけ。(b) 貢献 (1) に節 4.6 の否定の結果と但し書きが混ざり、中心の 1 文がぼやける。innovativeness: "evaluate current quantitative methods" の枠には入るが、評価の対象が 26 記号の HMM・AR-HMM・データ 1 本・探索的で post hoc が多く、新しさは「可能性はあるが、まだ示されていない」。

## 3. 指摘
- [major] M1 一般性の主張に本文の裏付けが無い。位置: 序論第 3 段落 "The decision matters beyond keystrokes. ... this paper shows how much."・推奨。MBR の読者の多くは EMA・VAR の集中縦断データを扱い、結果が移る根拠が無い。仕組み（序論第 2 段落 "the natural comparison ... is weak whenever that structure misses the dependence between consecutive symbols"）はキーストローク以外で示されていない。解消: (i) 主張をキーストロークの系列模型に絞り、第 3 段落を「当てはまりうる条件」の 1 文に縮める、または (ii) MBR の典型の生成過程（個人ごとに異なる VAR(1) など）で膨らみと own-lag の基準線の効き目を示す小さな数値の例を足す。自信: 高。
- [major] M2 MBR の系譜（個人ごとの模型と束ねた模型）への位置づけが薄い。位置: 序論第 3 段落の 3 引用・節 2 "Adaptation, pooling and smoothing." の 2 文だけ・考察 "Relation to earlier findings." は気分・ストレスとキーストロークの文献だけ。τ は部分的な束ねの予測による版で、ergodicity・multilevel/Bayes の縮小・個人と群の折衷の系譜の中にあるのに論じていない。解消: 節 2 に系譜の段落を足し、考察でも戻る。Molenaar の主張と結果の関わりを 1 文。GIMME の系統などを挙げる（文献は著者が一次で）。自信: 中〜高。
- [major] M3 中心の主張が 1 つに絞れていない。位置: 貢献 (1) の "In an added comparison in unsmoothed symbols, ... was not supported"・節 4.6 全体・節 4.7 全体・考察第 1 段落後半。節 4.6 は両端を見た後の比較で、限定（成分を分けない・独立の情報がそろわない・k=15 で不安定・規則を合成で確かめていない）が多い。E3・E4 に反する。解消: 節 4.6 を補足へ移し本文は 1〜2 文と参照、貢献 (1) と考察第 1 段落から刻み幅の文を削る。節 4.7 は「得と残りの比は安定な差の不在を示さない（36 / 61 倍）」の 1 段落だけを残し、傾けと語の規則の細部は補足へ。自信: 高。
- [major] M4 結果の文が事前に決めた「語」の規則と自己参照で読めない（accessibility）。位置: 節 4.7 第 1 段落 "the clause on the largest shrinkage in the last sentence of this section does not apply ..."・"the reading words below describe medians only"・第 3 段落の括弧の語・"Some of these words are not stable across seeds or rest on the largest shrinkage"・節 4.6 "Prespecified rules turn the medians of each cell into a word ..." と括弧の文 3 つ。解消: 約束の逐語と語の規則は補足（S15・S16）に、本文は平叙文で。対応は補足に表で。自信: 高。
- [minor] M5 同じ但し書きの繰り返し。「成分を分けない」「同じ記号数が同じ独立の情報を運ばない」6〜7 か所（貢献 (1)・4.2 第 2 段落末・4.6 第 2・第 3 段落・考察第 1 段落・図 4 のキャプション 2 か所）。区間が当てはめと選択の条件つき 4 か所（3.4・表 3・表 4・4.7 の傾け）。分析の地位（抄録・序論末・3.4 第 2 段落・限界 Status・"(post hoc)" 10 回以上）。「得と残りは別の共有模型との差」2 か所（貢献 (1)・考察第 1 段落）。「頻度・装置・場面・時間の近さを分けない」2 か所（考察 "What was established"・"Relation to earlier findings"）。解消: 3.4 と限界に 1 回ずつ。自信: 高。
- [minor] M6 抄録の "In programming data, the shared model itself was chosen." が広い読者に意味を持たない。解消: 「同じ手順が共有模型を選んだ（個人ごとの模型に得が無いと判断した）」の形に。自信: 中。
- [minor] M7 「有意性検定を使わない」（3.4）と考察の "($T=0.982$, $p=0.0005$; frequency-only baseline, descriptive: $T=0.982$, $p=0.0005$)"。頻度だけの基準線が同じ値で、何を示すか本文から読めない。解消: S14 へ移すか、同じ値の意味を 1 文。自信: 中。
- [minor] M8 推奨 (3) を原稿自身が満たしていない（"met here only in part"）。対称の当て直しで検出の限界を出していない（限界 "the symmetric refit was checked neither against synthetic writers ..."）。解消: 出すか、貢献 (3) を格下げ。自信: 中。
- [nit] N1 分量: 37 頁・198 語で規程の内。図を数える読みでは 41 頁。M3・M4 の移しで約 2 頁の余裕。本文に置かなくてよい細部: 節 4.6 全体・4.7 の語の規則と種の安定性の文・3.4 第 2 段落の変更の勘定（"not counted among the seven changes" 2 回）・4.2 第 2 段落の刻み幅の文・考察の S14 の段落。自信: 高。
- [nit] N2 良い所: 4.1〜4.5 は見出しが平叙文の結論で、問いの順。考察 "What was established and what was not." も分けている。問題は 4.6・4.7 と考察の刻み幅と S14 の文に限られる。

## 4. 判定: 直してから回す
1. 中心の主張は明快で MBR の "evaluate current quantitative methods" に入りうる。数値の例とコードの条件も満たす。
2. MBR の読者への一般性（M1）と系譜への位置づけ（M2）が無く、innovativeness と potential to change the field を査読者が判定できない。
3. 節 4.6・4.7 の詳細が中心を薄め読みやすさを損ねる（M3〜M5）。補足へ移し但し書きをまとめれば短い改稿で回せる。

## 5. 読めなかった範囲・注入
読んでいない: mbr-figures.tex の中身・references.bib の他の項目・補足の全部。注入の疑い: なし。
