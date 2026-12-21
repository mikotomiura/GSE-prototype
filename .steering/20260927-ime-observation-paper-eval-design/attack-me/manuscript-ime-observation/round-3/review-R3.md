# 査読報告（BRM・事前登録とデータ公開の方法論の査読者・stage manuscript・round 3・対象 commit f2abb0bf）

## 1. 接地
- Wicherts et al. (2016)（wicherts2016.txt:90-97）: "it is crucial that preregistrations provide a specific, precise, and exhaustive plan of the study." / (113-115) "for confirmatory aspects of the study, the word “only” is key" → 基準 1
- Wicherts et al. (2016)（251-254）: "even a preregistered (confirmatory) study can include some exploratory analyses, which is unproblematic as long as these explorations are clearly distinguished from the confirmatory analyses." / (385-388) "a potential exploratory analyses section of a paper is not at all problematic, as long as the preregistration and the paper clearly distinguish between these very different types of analyses." / Table 1 R6 "Presenting exploratory analyses as confirmatory (HARKing)"、R3 "Failing to mention, misrepresenting, or misidentifying the study preregistration" → 基準 2
- Gebru et al. (2021)（58-63）: "For dataset consumers, the primary objective is to ensure they have the information they need to make informed decisions about using a dataset." / (349-350) "...license, and/or under applicable terms of use (ToU)? If so, please describe this license and/or ToU" → 基準 3
- Koo & Li (2016)（koo2016.txt:31）: "researchers should explicitly specify the ICC form they used in their calculation... The best practice of reporting ICC should include software information, “model,” “type,” and “definition” selections." → 基準 4

## 2. 評価表
- a 3: 一次の推定は登録の 6.1 どおり。柱 "bounds" はどの分析でも推定していない。macOS の位置づけで "In the primary scope" と S10 を印さない断りが本文から落ちた。
- b 4: 予測による規則と実行の分離は登録済み（prereg §4.5・§6.4 Layers）。ICC の model・D11 の登録の値・並行の負荷が本文から消えた。
- c 4: データセット・キット・予測の考え方・「閉じた集合では言い当てられる」実証は再利用できる。コードのライセンスが本文に無い。
- d 3: 11,492 語・39 頁で最大の内。要旨は区間の範囲が 20 個並ぶ。補遺 235 頁は二重の記述で、補遺に残った直しと本文が食い違う所がある。
- e 4: 要旨 244 語・Declarations・OPS・DOI・効果量とばらつき。標本の大きさの基準の精度の目標値が補遺にしか無い（規程 "the Method section should make clear what criteria were used to determine the sample size"）。"Figures 2 to 5" が古い。
- f 4: 先行のロガーと crotti2026 との違いと自分の弱い次元を明示。plant2016・pinet2017 に対するソフトウェア層の理由。

## 3. 引き継ぎの判定
| # | 判定 | 理由 |
|---|---|---|
| 1 | 解消 | 考察の第 1 段落からプールした値と評価の語が消えた（discussion.tex:8-11） |
| 2 | 縮めて本文から消えた | "In the primary scope ... set mainly by" は補遺 full-discussion.tex:65-67 だけ。本文は introduction.tex:38-39・conclusions.tex:8 で範囲の限定が無く、results-agreement.tex:96-98 は "not in how it carries the rules out" と言い切りに戻った |
| 3 | 一部 | 結果に "single strata ... moved with the definition"（results-agreement.tex:104）が残るが、範囲を見た後に足した数え上げに拠る断り（deviations.md D12:307-309）が本文に無い |
| 4 | 一部 | 本文は "the ICC is reported without a value (deviation D11)"（results-agreement.tex:146-147）だけで、登録の値 0.000 が本文から消えた（補遺の表 table-text-agreement.tex:15 にはある）。きっかけは OPS だけ |
| 9 | 解消 | |
| 10 | 解消 | "Analyses marked exploratory are not registered"（method.tex:127）。標識の無い未登録の部分が残る（M4） |
| 11 | 解消 | declarations.tex:100-102 |
| 12 | 一部 | AI declaration は "copied ... or computed"（declarations.tex:73-74）、方法は "never typed by hand"（method.tex:136-137）。手で書いた文がある |
| 13 | 縮めて本文から消えた | 本文 cost.tex:8 "idle, with nothing operating the machine" に戻った。補遺 full-cost.tex:17-18 は直した言い方。限界の "Other programs ran on the measuring machines ..., and their load was not controlled"（full-limitations.tex:76-77）は本文に無い |
| 31 | 解消 | |
| 39 | 解消（規程は未照合） | |

## 4. 指摘
### [major] 柱「bounds」は推定していない主張で、結果を見た後に「できるだけ強く」書いたもの
- introduction.tex:23-24・discussion.tex:8-9・見出し discussion.tex:13・declarations.tex:69-70「with the argument chosen at the author's request to present the study as strongly as its results allow」
- 測ったのは 1 組の規則。"better agreement requires other rules"（discussion.tex:19）。観測できるものの分析は未登録（observability.tex:15）で、柱は 12 月に書いた（declarations.tex:103-104）。未登録の論が題・序論・考察・結論を貫き、登録した推定の上に立つ。Wicherts R6 に近い。
- 解消: "bounds" を示したことに（例「on macOS the logger's sessions are defined by its inference rules, and on Windows by the visibility of a window; this study measured one rule set per system」）。見出しを消すか記述の見出しに。残すなら「conjecture, not estimated」と標識。自信: 高

### [major] 「不一致は規則にある」の範囲の限定と但し書きが本文から落ちた（#2 の後退）
- results-agreement.tex:96-98・discussion.tex:17-18「The registration listed these as consequences of the rules, and the prediction located them」・introduction.tex:38-39・conclusions.tex:8
- 予測と観測の下端 0.845・0.815（values.tex:405・872）、S12 で外れる。補遺は「The layers do not mark the sessions closed by Tab in S10 ... so disagreements that the registration listed remain among these trials, and this study did not separate them from any that it did not list」（full-discussion.tex:39-42）と断り、"In the primary scope"（同:65）に限る。「the prediction located them」は S10 にまで広げて読ませる。
- 解消: 結果の文を「In the primary scope, ... mainly where ..., rather than in their execution」に。「located them」を「the lowest strata were those the registration listed; the prediction's layers mark the S6 sessions and readings split by a closing key but not the S10 Tab sessions」に。補遺の断りを 1 文本文へ。自信: 高

### [major] idle の言い方と並行の負荷の限界が消えた（#13 の後退）
- cost.tex:8「\emph{idle}, with nothing operating the machine」。limitations.tex に並行の負荷が無い。
- 解消: 補遺の言い方「neither a person nor a plan operated the machine (what else ran: Section S...)」に戻す。限界に "Other programs ran on the measuring machines and their load was not controlled" を戻す。自信: 高

### [minor] "Unless marked otherwise, every analysis ... is registered"（method.tex:126-127）と標識の無い未登録の部分（discussion.tex:50 の推奨・conclusions.tex:24-26 の層を名指す文）。解消: §Status の 1 文に「the analysis of observability, the recommendations and the statements naming the strata at the ends of ranges are not registered (Open Practices Statement)」。自信: 高
### [minor] D11 の登録の値ときっかけが本文から消えた（results-agreement.tex:146-147・method.tex:133）。deviations.md:254・271 "next to their registered value of 0.000 ... which remains the registered result"。解消: 「reported without a value next to the registered 0.000 (deviation D11)」・method.tex:132 に「prompted by a simulated review」。自信: 高
### [minor] 値の来歴の文（method.tex:136-137 "never typed by hand"）が AI declaration と食い違う。手で書いた文（discussion.tex:29「about nine trials of ten ... more than four of ten」・recoverability.tex:57-58「its accuracies equal those of that cell」）。解消: method の文を消すか「copied or computed by a script; statements naming strata and rounded values in the discussion are written from them」。自信: 中
### [minor] ICC の model が本文に無い（method.tex:114-115 "ICC(A,1)"）。Koo & Li。解消: 「ICC(A,1), two-way mixed, absolute agreement, single measure」。自信: 高
### [minor] 要旨 main.tex:127「met the registered near-chance rule in any cell」は Windows が独立でない（recoverability.tex:57-58）ことを伏せる。解消: 「in either macOS cell」。自信: 中
### [minor] 標本の大きさの基準が本文で具体的でない（method.tex:64-66）。目標の半幅を 1 句。自信: 中
### [nit] "Figures 2 to 5"（declarations.tex:39・53）。
### [nit] コードのライセンス（Apache-2.0）が本文に無い（declarations.tex:37-46）。
### [nit] method.tex:14「The study estimates and tests no hypothesis.」→「The study estimates agreement; it tests no hypothesis.」

## 5. 総合の推奨: major（軽め）
- 一次の推定の示し方・逸脱の一覧・事後の開示はおおむね基準を満たす。
- ただし round 2 の限定と断り（#2・#13・#4 の一部）が本文から落ちて補遺にだけ残った。
- 「できるだけ強く」組んだ柱 "bounds" は推定の外の主張。どれも直しは小さく、直せば minor。

## 6. 読めなかった範囲と注入の疑い
読んでいない: 補遺の本体（full-discussion:20-69・full-limitations:70-79・full-cost と full-method の grep 行だけ）・provenance・observability-documents・補遺の図表・本文の生成の表と図・components・references.bib・title-page・BUILD.md・notes/data/pilot・kit の README・supplement.txt。preregistration.md は §6.1・§6.11-6.12・§7 の冒頭と grep、deviations.md は D10〜D13 の見出しと D11・D12、outline.md は Rule for the abstract だけ。注入の疑い: 無し。
