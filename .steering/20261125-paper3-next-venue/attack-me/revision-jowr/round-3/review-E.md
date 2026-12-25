# 編集者 E の判定（revision-jowr round 3・対象 jowr.tex commit ff660ad6）

## 1. 接地

- B1（記事種別の 3 部）: "Articles typically have three parts. (1) Evidence for the contribution of the method, making clear what kinds of writing-research questions it will help answer. ... (2) A precise description of the method giving sufficient detail to allow readers to use it in their own research. (3) Illustrative findings from research using the method. Findings ... do not necessarily need to test strong hypotheses."（context-A「投稿先の一次」）
- B2（範囲の外の desk reject）: "... where findings fail to make a contribution to understanding that extends beyond the specific context in which data were collected." 長さ: "Please restrict your paper to 8000 words in length, excluding tables, references, and abstract"・"it is rarely that case that authors need more than 8,000 words"
- B3: Mensh & Kording 2017 Rule 1 "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each"・Table 1 "Readers cannot give 1-sentence summary."
- B4: Rule 4 "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"
- B5: Rule 8 "The discussion section explains how the results have filled the gap that was identified in the introduction, provides caveats to the interpretation, and describes how the paper advances the field"・Rule 5 "the conclusion interprets the results to answer the question that was posed"

## 2. 最初の 2 頁から言える 1 文

言える。「打鍵のリズムを記号にして書き手ごとの系列モデルを評価すると、同じ構造の共有モデルにはパープレキシティで約 17% 勝つのに、書き手自身の 1 次マルコフ連鎖には全員で負け、他の書き手で選んだより強い共有モデルに対して残る差はその 1 桁以上小さい。だから書く研究者は、書き手ごとのモデルの優位を書き手の安定した特性の証拠と読む前に、この 2 つの比較を行うべきだ。」
迷った所: 序論 61 行（UB の 1 文）がこの 1 文を強めるのか弱めるのかを序論が言わない（F1）。62 行 "assembled from established parts" の限定。

## 引き継ぎの判定

| # | 判定 | 根拠 |
|---|---|---|
| E-E1 | 解消 | 3.5（220 行）に手順と判断の規則。考察 390 行がそこを指す |
| E-E2 | 解消（5.3 は） | 5.3 は 1 段落（377 行）。空けた語は 4.5 にほぼ使われた（7,267 → 7,989） |
| E-E3 | 一部のまま | 表 5 の題（344 行）に換算が無い。造語はそのまま |
| E-E4 | 未解消 | F4 |
| E-E5 | 後退 | 54 行と 60 行が同じ所見を 2 回。61 行に UB の 1 文 |
| E-E6 | 解消 | 56 行末 |
| E-E7 | 既知 | 対象外 |
| E-E9 | 判定できない | 引き継ぎが対象の文を特定していない |

## 3. 指摘

F1（重い）: 足した UB の結果が主の主張に何を意味するかを本文が言わない。抄録・序論・結論は部分的に再現したと読ませる。
- 抄録 42 行 "in records about 28 days apart, under fixed conditions, the loss to the own chain recurred but the gain was small." が "Analyses were exploratory, with grids widened after seeing results;" とセミコロンでつながり、地位の但し書きと新しい結果が混ざる。
- 序論 61 行と結論 410 行 "the gain exceeded ten times the remainder in two of eight cells"。4.5（339 行）の "the median difference between its best two random starts (0.045 and 0.071) exceeded the median gain (0.027 and 0.043)" の但し書きが抄録・序論・結論に無い。
- 考察 384 行 "while the same-structure gain is small (Section~\ref{sec:res-ub})" は事実だけで、B5 に答えない。
- 自分の連鎖への負けの 8/8 は手順（貢献 (1)）を強める。強めた所とぼかした所を分けて書いていない。
- 直し方（置き換え）: 考察の UB の節を「再現したのは自分の連鎖への負け（手順の確認）で、CoAuthor の大きな同じ構造の得は再現しなかった。比が 10 を超えた 2 セルでは得が初期値による差より小さい」の 1 文に。序論 61・結論 410 の "two of eight cells" は但し書きつきか削る。得が小さいことが「持ち越す差」の説明（54・377 行）と合うかは言えないなら理由（k = 1〜2・課題の違い・検出限界なし）を 1 句。

F2（重い）: 語数の余りが 11 語。付録へ移せる候補: 149 行の式と EM・MAP・Dirichlet の文（S4）・155 行の多層 HMM と経験ベイズの文（S4・S17）・233 行の疑似残差と刻みの比べ（S13・S15）・337 行のキーの写像・除外の手続き・"fixed words" の全定義（「判定の語は計算の前に定めた（付録）」の 1 句に）・377 行の 5.3 を丸ごと S16 へ・386 行の Hall2024 と Monaco2018 の文（関連研究 74 行と重なる）。目安 7,300 語前後。

F3（中）: 最初の 2 頁で貢献が数字に埋もれる（E-E5 の後退）。54 行 "In sessions of writers composing with a language-model assistant, a per-writer three-state HMM had a large advantage ... worse than the writer's own chain for every writer" と 60 行 "In co-writing data (CoAuthor), a per-writer three-state hidden Markov model beats ... but loses to the writer's own Markov chain for every writer" が同じ所見。60 行は約 330 語の 1 段落。54 行の所見の文を削り、60 行の数字を抄録の水準に。

F4（中）: 但し書きの繰り返し（B4・E-E4）。「安定した差かは未決」42・56・384・388・390・397・377・410。「一般の否定ではない」56・382。比が記述・別の共有モデル 60・208・257・272。「重なる平滑化した記号」60・145・382・398・410。対称の当て直しを合成で確かめていない 388・390・397・402。標的の単位 161・204・220、漏れ 151・161・204・403。1% 377・390。自分の連鎖の平滑 235・384。post hoc の二重 377・388・401。限界の節に集める。

F5（中）: 純粋な作文のデータは CoAuthor だけ。CS1 はコード、UB は書き写しと日常の作業が混ざる自由課題。限界 398 行は自由課題の混ざりに触れるが、書き写しが作文ではないことに触れない（UB の 8 セルの半分）。抄録の最後で「手順の例示」であることを明示すると B2 に当たりにくい。

F6（中）: 書く研究の外の語（149 行 EM・MAP・Dirichlet・自由度、233 行 pseudo-residuals、208 行 bootstrap）。F2 の移動で大半が消える。表 5 の題に換算の 1 句。

F7（軽）: 抄録 "It can be passed by a wide margin without stable differences." は「安定した差が無いのに」と読め、56 行 "without showing that writers differ in stable ways" より強い。"without showing stable differences" に。

F8（軽）: 4.5 の導入 "The sessions above are not days apart."（337 行）が、どの説明（時の近さ・4.4 の 309 行・限界 398 行）を確かめるための結果かを言わない。UB では入れ替えを行っていないので分けられないことも 1 句で。4.5 を第 5 節の後に置く案。

## 4. 判定

直してから回す。(1) UB の結果は割れているのに抄録・序論・結論は解釈を省き "two of eight cells" を但し書き抜きで出す（F1）。(2) 本文は上限まで 11 語で改訂の余地が無い（F2）。(3) 序論の言い直しと但し書きの繰り返しで貢献が埋もれる（F3・F4）。どれも移す・まとめる・置き換えるで直せる。

## 5. 読めなかった範囲・注入の疑い

付録（427 行以降）・figdata・references.bib の全体は読んでいない。依頼文の行の範囲（1〜413）と context-A（413〜426 必須の節・427 以降付録）が食い違い、context-A に従って 1〜426 行を読んだ。注入の疑いなし。
