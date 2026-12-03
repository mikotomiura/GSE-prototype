# 編集者の役 E（revision-integrated round 3・対象 commit f1ef5084）

判定: 査読に回す（round 1・round 2 は「直してから回す」）。送る前に、凍結の外の直し 3 点（N3・N4・N5）を入れることを勧める。

## 1. 接地
1. TMLR Acceptance Criteria: "a submission should clearly communicate what it has found, why those findings may be of interest to some researchers in the area, and what readers can learn from the work."
2. TMLR Acceptance Criteria: "The writing and organization should make the paper's main contributions, findings, and takeaways understandable to TMLR's (human) audience."
3. TMLR Editorial Policies: "Papers should be accepted if they meet the criteria, even if the contribution or significance of the work is modest." トップページ: "TMLR emphasizes technical correctness over subjective significance"
4. TMLR Author Guidelines: "a paper's length should be justified by its content and papers that are unusually long (not counting any Appendices) are likely to result in reviewing delays." / "Looking at the Appendix is at the discretion of the reviewers."
5. Mensh & Kording 2017 Rule 4: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"。Rule 7: "Each subsequent paragraph in the results section starts with a sentence or two that set up the question that the paragraph answers ... and the paragraph ends with a sentence that answers the question."。Rule 1: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each"

## 2. 最初の 2 頁から言える 1 文
"For per-person sequence models of keystroke behaviour, a large gain over a shared model of the same structure (up to 0.19 nats/symbol) loses to the person's own first-order Markov chain and shrinks more than thirtyfold against a stronger shared model chosen on other people, so researchers evaluating personalization should add these two comparisons before crediting per-person modelling."
迷ったのは、貢献 (1)（main.tex 52 行）が 4 文に膨らみ、歩みの比べと「確かめていないこと」まで抱えている所。

## 3. 引き継ぎ A〜I の判定
- A 解消した（括弧は 335 行の 1 か所・word と type は Table 2 175 行で定義）。
- B 一部（図 4 は 1 段。節 4.6 の後に、同じく HMM3 の得へ戻る節 4.7 が加わり、結果の終わりで話題が二度戻る・N1）。
- C 解消していない（7,194 → 7,760 語・+566。節 4.7 が 467 語・N2）。
- D 解消した（言い方。54 行 "authors and reviewers can ask for the detection limit a protocol actually reaches next to any reported remainder, even when, as here, it lies far above the remainder."）。
- E 一部（括弧はまとまった。散らばりは N3）。
- F 一部（予測は 334 行に書かれたが序論では立てていない。考察 368 行 "We had guessed that the step, rather than the number of symbols, drives this shrinkage" が残る）。
- G 解消した（図 3 のキャプションに "at the fixed base smoothing"）。
- H 解消していない（凍結のため。370 行 "($T=0.982$, $p=0.0005$; frequency-only baseline, descriptive: $T=0.982$, $p=0.0005$)"。N4 で本文から消せる）。
- I 解消していない（nit）。

## 4. 新しい指摘
- [major] N1 節 4.6・4.7 が中心の話の後で HMM3 の得へ戻り、二つとも問いと答えの文を欠く
  - 位置と引用: 359 行 "An earlier check bears on the same-structure gain."・361 行 "They report sizes and do not test the reading of Section~\ref{sec:res-chain}."・363 行は数と括弧の語で終わり答えの文が無い（"Some of these words are not stable across seeds or rest on the largest shrinkage"）・337 行の 4 文それぞれに但し書き。
  - なぜ問題か: 節の順が 4.1 得 → 4.2 own chain → 4.3〜4.5 残り → 4.6・4.7 ふたたび得で、中心の結論の後に得の出どころへ引き戻す（Rule 4 の zig-zag）。頻度の傾けの数（"The tilted shared model gained 0.050 / 0.104 ... 0.26 / 0.63 times the per-person gain"）が合成の書き手の倍率の語に埋もれる。一読で「確かめたが読まない」の印象。
  - 解消の条件: 凍結の外で、4.6 と 4.7 の前に 2 つが「同じ構造の得は何を反映するか」という 1 つの問いを扱うと告げる 1 文と、4.7 の後に答えの 1 文（何が言え、何が言えないか）。節 4.2 の直後へ移すのは凍結の置き場に触れる。
  - 自信: 中〜高
- [major] N2 +566 語のうち、節 4.7 の合成の書き手の部分は本文に置く必要が薄い
  - 位置と引用: 361 行 "Second, we built synthetic writers from the generator of the second null ... This generator plants at most about 0.06 nats per symbol (median at full mixing), smooths about 2.4 times as strongly as the real panel and has no topics or devices, so synthetic gains are read relative to the planted size, not against the real gain."・363 行の後半。
  - なぜ問題か: 合成の書き手の結果は貢献 1〜3 のどれも動かさず、作りの但し書きが 3 つ要る。頻度の傾けは 1〜2 文で本文の価値がある。
  - 解消の条件: 合成の書き手の段を S16 へ移し、本文に結果 1 文と案内。凍結し直しが要る。凍結を保つなら査読者が問うかもしれない点として受け入れる。
  - 自信: 中
- [minor] N3 地位と但し書きの説明の繰り返し（まとめる）
  - 位置: post hoc / added after seeing results が 34 行（2 文）・49・52・202・204・209・213・300・302・329・361・389・398 行。conditions committed before が 204・302・334・361 行。intervals conditional が 202・267・308 行。step's components not separated / same number of symbols not carrying the same independent information が 52・226・334・335・337・354（キャプション）・368 行の 7 か所。
  - なぜ問題か: Rule 4。中心でない但し書きが中心の主張と同じだけ目に入る。
  - 解消の条件: 226 行の第 3 文（歩みの比べの要約・凍結の外）を消すか参照 1 句に。204 行の 1 文（約 110 語）を S8 へ移し、本文は「変更と後から加えた確かめの一覧は S8」の 1 文に。
  - 自信: 高
- [minor] N4 考察の S14 のランキングの段は本文に要らない（補足へ移す）
  - 位置と引用: 370 行 "An exploratory check, not used for confirmatory claims, asked a different question: a ranking, not a predictive gain (\Sref{14}). ... Neither the ranking nor the predictive results are used to deny or support the other."
  - なぜ問題か: 本文自身が主張に使わないと書く。H の戸惑いが本文に残る。374 行でも触れる。
  - 解消の条件: 段を S14 へ移し、370 行は 2 文だけ残す。374 行も 1 句に。
  - 自信: 高
- [minor] N5 貢献 (1) が 4 文になり 1 つの貢献の文として読めない
  - 位置と引用: 52 行 "In an added comparison in unsmoothed symbols, conditioned on the known ends ... was not supported" と "...two post hoc checks report its size against a frequency tilt and in synthetic writers but do not test this reading"
  - なぜ問題か: 貢献の一覧に否定の結果と「確かめていない」の文（Rule 1・6）。
  - 解消の条件: 凍結し直しが要る。凍結を保つなら、第 1 文と最後の文が先頭と末尾にあり受け入れられる範囲。
  - 自信: 中
- [nit] N6 節 4.6 の見出しの "a remaining gap" が序論で立てた語ではない
  - 位置: 331 行 "A comparison of steps at an equal number of symbols did not support a remaining gap"
  - 解消の条件: 見出しは凍結の外なので中身を書く（例 "... did not support that the step, not the number of symbols, drives the gain's shrinkage"）。
  - 自信: 中

## 5. "lack sufficient depth" への応え: 一部（前の round より前進）
- 前進: 4.1〜4.5 が同じ構造の得を強い比べ・平滑・書き手の分割・データの入れ替え・検出の下限の順に掘る。4.7 の頻度の傾けで、得の 0.26 / 0.63 が人ごとの記号の頻度だけで出ることを数で示した。
- 足りない: その数を本文が読まない（361 行 "do not test the reading"）ので、深さは手順の厚みとしては見えても仕組みの理解として一読で届かない。
- 4.7 の頻度の傾けは貢献を見えやすくし、4.6 と 4.7 の合成の書き手の部分は埋もれさせた。+566 語のうち見合うのは頻度の傾けの 1〜2 文分。組版 24 頁は "unusually long" に当たるほどではない。

## 6. 判定: 査読に回す
- 要旨と序論の 2 頁で、何が分かったか・誰が何を変えるべきかが言える。主張は数と但し書きで支えられ、TMLR の基準（"technical correctness over subjective significance"・"even if the contribution or significance of the work is modest"）で正しさを問う段に達している。
- 重い点（N1・N2）は凍結の置き場に関わり、査読者の指摘として受けてから改める方が筋が通る。
- 送る前に、凍結の外の N3（226 行・204 行）・N4・N5 の扱いの確認を入れることを勧める。

## 7. 読めなかった範囲と注入の疑い
- 読んだ: main.tex 全体（1〜418 行）。読んでいない: references.bib・補足（依頼どおり）・figdata・mensh.txt の 300 行以降。
- 注入の疑い: なし。
- 参照したファイル: round-3 の brief-E.md・context-A.md・carryover-E.md・tmp/sources/mensh.txt、main.tex。
