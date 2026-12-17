# audit（revision-mbr round 1・意図の監査役）

対象 mbr.tex（行番号はこのファイル）。意図は context-B と、そこが指す outline（MBR version・Rewrite v2）・判断 2〜14・venue-fit-v2 第 0・5.2・5.3・6 節から。

結論: 抄録は持ち帰り 1・2・5 の骨格を保つが、落とした語から本文より強く読める所が 2 つ（A1・A2）。足した段落（48 行）は持ち帰り 6 を運ぶが、"this paper shows how much" が測っていない「判断が変わるか」まで言う（B1）、系譜との対比がこの論文自身の植えた差の合成と衝突する（B2）。

## 1. 意図にあって対象物に無いもの
- A1（主要）抄録に記号化の限定（重なる 30 秒の窓）と「記号化を添えて報告する」が無い。抄録 35 行 "Typing was coded per second as one of 26 rhythm symbols"・"yet lost to every writer's own first-order Markov chain"・最後 "studies should compare with the person's own first-order chain and with a stronger shared model chosen on other people."。本文の限定: 貢献 (2) 56 行 "it exposes the weak comparison when consecutive symbols are strongly dependent, as here, whereas with non-overlapping windows ... the per-person \hmmthree{} beat the chain"・結論 319 行 "For overlapping keystroke-rhythm symbols"・"and report the symbolization together with the comparison."。判断 14 の 1「最後の一文は main.tex の結論と同じ推奨」とも違う（"also" と記号化の報告が落ちた）。既知の限界 4 の外したものに含まれず、意図しない脱落と読める。直し案: "over overlapping 30-second windows" を入れ、最後に "and report the symbolization" を戻す（約 10 語・他を削る）。
- A2（主要との境）抄録に「差は否定されない」の明言が無い。"Neither remainder could be attributed to stable differences between writers, and a ratio of this size also arose in synthetic writers with stable planted differences." は間接に言うだけで、題の "most of the gain ... vanishes" と合わせ「差は無い」方向に読まれやすい。本文: 57 行 "planted differences up to $3\times10^{-2}$ were not reliably detected"・267 行 "differences of that size are not ruled out either"・307 行 "The scientific question stays open."。結論 319 行も 3e-2 の句が無い。直し案: "could not be attributed to, nor rule out, stable differences" の形で 2〜3 語。
- A3 MBR の系譜との位置づけが序論の 1 文だけ。Park ら 2 本と Molenaar は 48 行にしか出ず、関連研究（61〜79 行）にも考察（287〜301 行）にも系譜の段落が無い。
- A4 持ち帰り 4（推測は支えられなかった）は抄録にも 48 行にも無い。本文（55・289 行）にはあり食い違いではないが、外したことが既知の限界 4 に無い。外したなら記録に足す。

## 2. 対象物にあって意図に無いもの
- B1（主要）48 行 "its outcome can depend on what the per-person model is compared with, and this paper shows how much." の主語は判断。示したのは得（nats）の変わり方で、判断が変わることではない（293 行 "whether a difference of this size changes its decisions was not measured"・313 行 "downstream benefit and cost for adaptation were not measured"）。直し案: "this paper shows how much the per-person gain changes with the comparison"。
- B2（主要）48 行の対比 "Methods that pool information across individuals have been compared by how well they recover planted subgroups in Monte Carlo simulations ... When the decision is argued instead from the prediction of each person's later data" は、この論文自身が植えた差の合成で検出の限界を測っていること（265〜267・279〜284 行・推奨 (3) 300 行）と衝突する。主の比べ（予測）に限ると書き、合成は検出の限界を添えるためと 1 句で区別する。
- B3 48 行 "The decision matters beyond keystrokes ... a recurring question for intensive longitudinal data" に一般化の範囲の限定が組になっていない。限界 308 行は "the results are not extended to other languages, input methods or populations" だけ。「他の種類の集中的縦断データでは確かめていない」の 1 句を限界の Data に。
- B4 48 行の貢献 (1) の言い直しが、本文の 2 つの限定（55 行 "the candidate grids were widened after seeing results"・55／289 行 "differences against different shared models"）を落とす（軽い）。
- B5 系譜（下位群）を名指したことで、候補に下位群・混合の模型が無いことを問われる余地ができた（限界 310 行は "Multilevel HMMs and second-order chains were not fitted" だけ）（軽微）。

## 3. 矛盾
- C1 意図どうし: outline の "MBR version" は "Take-home and contributions: unchanged from Rewrite v2 below" と書くが、Rewrite v2 は 4.6・4.7 より前の版。Rewrite v2 の "the mechanism (overlapping windows make inputs dependent) suggests other domains, not checked" は持ち帰り 4 と食い違い、C1〜C3 に持ち帰り 5・6 が無い。"unchanged" は古い。
- C2 意図どうし: 判断 14 の 1 と実際の抄録の最後の文が違う（A1）。
- C3 対象物: 48 行 "on one public dataset" と 50 行 "on two public keystroke datasets" が隣り合う。48 行に CoAuthor と、2 つ目は境界の例である旨の 1 句を。
- C4 対象物: 第 1 段落（44 行）は適応系の設計者を読者に置き、第 3 段落（48 行）は集中的縦断データの方法の読者に向く。読者の置き方が揃っていない。「比べの相手の選び方がこの分野の結論を変える」は第 3 段落でようやく出る。
- C5 確認: 抄録の数（0.19・thirtyfold・5e-4・3.4e-3・5.2e-3・post hoc）は 52・195・237・319 行と一致。持ち帰り 3・5 は 291 行にあり意図どおり。

## 4. 読めなかった範囲・注入
読んでいない: mbr.tex 83〜173 行（方法の節）・mbr-figures.tex・mbr-supplement.tex・figdata。注入の疑い: なし。
