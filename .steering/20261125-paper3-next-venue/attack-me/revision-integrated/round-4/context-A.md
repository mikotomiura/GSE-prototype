# context-A —— 査読者・編集者・監査役に渡すもの（revision-integrated round 4・stage revision）

## 対象物
論文 "Per-person sequence models of keystroke behaviour: most of the gain over a shared model vanishes against stronger comparisons"（改訂稿・main.tex 29 行の題）。前の投稿先（ユーザーモデルの誌）では査読に回されず、理由は "lack sufficient depth" の一句だけだった（個別のコメントは無い）。round 3（commit f1ef5084）の後に、round 3 の指摘への直しを凍結の外の文だけで入れた（commit 310b1153）。
- 節 4.7 の最初の段落を書き直した（問い・S16 の数・限定）。節 4.6 と 4.7 の見出しを中身の言い方にした。要旨の 1 語・用語の表の 1 行・限界の Status の 2 句・考察の "What was established" の 1 文。
- 凍結した英文（節 4.6・S15、節 4.7 の第 2・第 3 段落・S16、それらの置き換えの句）は変えていない。
- 次の投稿先は Transactions on Machine Learning Research（TMLR）の予定。
- 対象物の版: commit 310b1153（main.tex・supplement.tex・figdata）。補足は round 3 から変えていない。
- まだ TMLR の LaTeX の様式に移しておらず、匿名化もしていない（著者が把握している未決 1）。形式と匿名の不備そのものは判定に数えない。

## 想定読者の素養（TMLR の Scope と Acceptance Criteria の逐語から）
機械学習の研究者で、個人化（per-person / personalized model）の評価をする人。予測モデル・尤度・交差検証・ベイズの平滑の基本は分かるが、キーストロークのログや書き手の研究、隠れマルコフモデルの推定の細部は前提にしない。
- 根拠: "TMLR's objective is to publish original papers that contribute to the understanding of the computational and mathematical principles that enable intelligence through learning, be it in brains or in machines."（Editorial Policies）と "The writing and organization should make the paper's main contributions, findings, and takeaways understandable to TMLR's (human) audience."（Acceptance Criteria）

## 読んでよいファイルの一覧（これだけ）
| ファイル | 印 | 根拠 |
|---|---|---|
| /Users/johnd/GSE-prototype-paper3/papers/per-person-learning/manuscript/main.tex | 本文（要旨・序論〜結論）＋必須の節（末尾の Declarations） | 原稿そのもの。TMLR は倫理の指針しだいで Broader Impact の節を求める（下の抜粋） |
| /Users/johnd/GSE-prototype-paper3/papers/per-person-learning/manuscript/references.bib | 本文（参考文献の一覧） | main.tex が読む |
| /Users/johnd/GSE-prototype-paper3/papers/per-person-learning/manuscript/supplement.tex | 補足（Online Resource 1・S1〜S16。S16 が今回足した節・末尾） | 本文が \Sref で指す。TMLR は "Looking at the Appendix is at the discretion of the reviewers."（Author Guidelines） |
| /Users/johnd/GSE-prototype-paper3/papers/per-person-learning/manuscript/figdata/fig2_p15.csv ・ fig2_p15_ar1.csv ・ fig2_p15_ar3.csv ・ fig2_p15_hmm3.csv ・ fig2_p15_joint.csv ・ fig_step_paired_k5.csv ・ fig_step_paired_k15.csv（同じ dir） | 補足（図の作図の値・書き手の中央値だけ） | main.tex の図が読む集計値 |
| /Users/johnd/GSE-prototype-paper3/papers/per-person-learning/kit/symbols/README.md | 補足 | 記号化のキットの説明。本文が補足と Code availability から指す |

- 編集者の役 E は「本文」と「必須の節」の印のもの（main.tex と references.bib）だけを読む。

## 測った値（メインが機械で測った・2026-12-03・commit 310b1153）
- 本文（序論の最初から結論の最後まで・見出しと図表のキャプションを含む・表と図の中身と数式を除く・結論の末尾の補足資料の案内の段 75 語を除く）: 8,053 語（`texcount -inc -sub=section main.tex` の節ごとの text+headers+captions の和）。内訳: 序論 959・関連 456・方法 1,877・結果 約 3,047（節 4.7 が約 700）・考察 921・限界 651・結論 217（うち補足の案内 75 を除く）。
- round 3 の対象（f1ef5084）7,760 語から +293（結果 +231・考察 +29・限界 +34）。
- 要旨: 268 語。図表: 8。参考文献: 33。組版の本文 PDF 25 頁、補足 PDF 22 頁。

## 投稿先の一次の抜粋（2026-12-03 に curl で原文の HTML を取り直し、下の文が原文に逐語で在ることを機械で照らした＝照合済み。差はタグと空白の位置だけ）
- Editorial Policies（https://jmlr.org/tmlr/editorial-policies.html）:
  - "TMLR's objective is to publish original papers that contribute to the understanding of the computational and mathematical principles that enable intelligence through learning, be it in brains or in machines."
  - "To this end, TMLR invites authors to submit papers that contain new algorithms with sound empirical validation, optionally with justification of theoretical, psychological, or biological nature; experimental and/or theoretical studies yielding new insight into the design and behavior of learning in intelligent systems; accounts of applications of existing techniques that shed light on the strengths and weaknesses of the methods; ..."
  - "TMLR uses an open-reviewing, double-blind process."
  - 評価の問い: "Are the claims made in the submission supported by accurate, convincing and clear evidence? Would at least some individuals in TMLR's audience be interested in knowing the findings of this paper? Papers should be accepted if they meet the criteria, even if the contribution or significance of the work is modest."
- トップページ（https://jmlr.org/tmlr/）: "TMLR emphasizes technical correctness over subjective significance, to ensure that we facilitate scientific discourse on topics that may not yet be accepted in mainstream venues but may be important in the future."
- Acceptance Criteria（https://jmlr.org/tmlr/acceptance-criteria.html）:
  - "novelty of the studied method is not a necessary criterion for acceptance in TMLR."
  - "Additionally, a submission should clearly communicate what it has found, why those findings may be of interest to some researchers in the area, and what readers can learn from the work."
  - "The writing and organization should make the paper's main contributions, findings, and takeaways understandable to TMLR's (human) audience."
  - "A machine learning class report that re-runs the experiments of a published paper has educational value to the students involved. But if it doesn't surface generalizable insights, it is unlikely to be of interest to (even a subset of) the TMLR audience, and so could be rejected based on this criterion."
- Author Guidelines（https://jmlr.org/tmlr/author-guide.html）:
  - "TMLR uses a double blind review process and submissions must be anonymized."
  - "Submissions may be any length, but a paper's length should be justified by its content and papers that are unusually long (not counting any Appendices) are likely to result in reviewing delays."
  - "Looking at the Appendix is at the discretion of the reviewers."
- Submissions（https://jmlr.org/tmlr/submissions.html）: 倫理の指針が "may require a broader impact statement" と書く（文の一部）。
- 規定なし（取得した範囲の原文に該当の文が無い）: 要旨の語数・本文の語数の上限（"any length" のみ）。

## 著者が把握している未決（判定に数えず、主張に響く場合だけ指摘してよい）
1. TMLR の様式への移しと匿名化は未着手（著者名・所属・リポジトリの URL・DOI が残っている）。
2. S14 は探索の分析で、その数と読みの文は、データを読む前に凍結した型で書いたもの。変えられない（変えるなら新しい版として凍結し直す）。
3. 窓の歩みの比べ（節 4.6・S15）の英文（結果の文・留保の括弧の文・考察の置き換え・境の文・要旨と貢献の句）は、コードと実データの前に凍結し、round 2 の後に置き場だけを変えた第 8 版で凍結し直した。語・句・置き場は変えられない（書式だけは本文の記法に合わせた）。直せるのは、凍結の外の文（節 4.6 の最初の段落・図・補足 S15 の説明）と、本文の他の所。
4. 節 4.7 の 2 つの確かめ（頻度の傾け・合成の書き手）の英文（節 4.7 の第 2・第 3 段落、貢献 (1) と考察の第 1 文の置き換え、3.5・限界・要旨・Code availability・補足の案内の句）は、計算の前に凍結した。語・句・置き場は変えられない。直せるのは、補足 S16 の説明と本文の他の所。
