# E（TMLR の action editor・忙しい読者）round 2 の報告

対象は commit 73d6d051 の main.tex（全 433 行を通読）。references.bib は読んでいない。依頼文に従い、補足（supplement.tex・figdata・kit）も読んでいない。

## 1. 接地（抜き出した基準）

- 基準 1（主張と証拠）TMLR Editorial Policies: "Are the claims made in the submission supported by accurate, convincing and clear evidence? Would at least some individuals in TMLR's audience be interested in knowing the findings of this paper?"
- 基準 2（読者に分かる書き方）TMLR Acceptance Criteria: "a submission should clearly communicate what it has found, why those findings may be of interest to some researchers in the area, and what readers can learn from the work." と "The writing and organization should make the paper's main contributions, findings, and takeaways understandable to TMLR's (human) audience."
- 基準 3（一般化できる知見）Acceptance Criteria: "if it doesn't surface generalizable insights, it is unlikely to be of interest to (even a subset of) the TMLR audience"。Editorial Policies の "accounts of applications of existing techniques that shed light on the strengths and weaknesses of the methods" がこの原稿の型に当たる。
- 基準 4（長さは中身で正当化する）Author Guidelines: "a paper's length should be justified by its content and papers that are unusually long (not counting any Appendices) are likely to result in reviewing delays." と "Looking at the Appendix is at the discretion of the reviewers."
- 基準 5（一つの主題・繰り返さない）Mensh & Kording 2017 Rule 1: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each"。Rule 4: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"。Rule 2: "Define technical terms clearly because readers can become frustrated when they encounter a word that they don't understand."
- 基準 6（図の題は結論を言う）Mensh & Kording Rule 7: "the title of the figure should communicate the conclusion of the analysis, and the legend should explain how it was done."

## 2. 最初の 2 頁から言える 1 文

言える（ただし貢献 (1) の後半で迷った）。「公開のキーストロークのログで、人ごとの系列モデルが同じ構造の共有モデルに見せる大きな利得（最大 0.19 nats/symbol）は、主にその共有モデルの弱さを測っている。利得を出した構造は本人の一次マルコフ連鎖に全員で負け、他の人で選んだ強い共有モデルが相手なら利得は 30 分の 1 未満に縮む。だから、人ごとのモデルを評価する機械学習の研究者は、この二つの比べを足すべきである。」
迷ったのは 52 行。貢献 (1) の中ほどに "In an added comparison in unsmoothed symbols, conditioned on the known ends and with the step's components not separated, the prediction that a difference in the same-structure gain between steps remains at an equal number of symbols was not supported" と括弧の文 3 つが入り、この "prediction" は序論のどこにも出てこない。2 頁目で主題が 2 つに割れて読める。

## 3. 指摘の一覧（重い順）

- [major] A. 凍結の括弧の文 3 つが、定義の無い語のまま 3 か所に繰り返し出る（2 頁目の貢献 (1) を含む）
  - 位置と引用: 52 行（貢献 (1)）・223 行（節 4.2）・332 行（節 4.6）に同じ並び "(Same word in 17 of 17 and 8 of 17 leave-one-writer-out medians, $k=5$ / $k=15$; the scores were not refitted.) (The word is unstable when one writer is left out.) (The interval spans zero in at least one cell.)"
  - なぜ問題か: "word"（読みの規則が出す型の名）は本文のどこにも定義が無い。332 行の "for the \hmmthree{} that decides the type" の "type" も同じ。一読の編集者は 2 頁目で意味の取れない文に当たって止まる（Rule 2・"understandable"）。3 回の繰り返しは Rule 4 にも反する。
  - 解消の条件: 凍結の外の文で、最初に出る前に "word" と "type" を 1 文で定義する（貢献 (1) の凍結の句の直前、節 4.6 の最初の段落にも）。2・3 か所目を消すには凍結し直した新しい版として逸脱を記録するしかない（その場合、句は節 4.6 の 1 か所だけに残すのを勧める・凍結に触れる直し案）。
  - 自信: 高
- [major] B. 節 4.6 と図 4 は、貢献を見えやすくせず埋もれさせた
  - 位置と引用: 節の題 "the gap shrank about as much at an equal number of symbols" の "gap" は未定義。331 行の段落はほぼ但し書きの列（"this was not checked in the smoothed symbols of the main analysis ... only checks that the step changed the dependence ..., not that the independent information was matched. The reading rules were not checked on synthetic data."）。332 行は "this study does not judge whether the gap vanishes against a shared structure that can carry the dependence" で終わる。図 4 の下段は 10 本の線で、$\rho_h$・$D_s$・$R_{\mathrm{ar3}}$ は本文で未定義。キャプションは "which does not decide the type"。
  - なぜ問題か: 節 4.6 は深さの問いに当てた節だが、結果は「支持されなかった」と「判断しない」。持ち帰る知見を足さずに本文 +約 640 語と図 1 枚を使っている（基準 4・6）。図 4 の題は結論を言っていない。
  - 解消の条件: 図 4 の下段を S15 へ（上段だけ残すなら題を結論の文に）。最初の段落の但し書きを 1 文にまとめ残りを S15 へ。332 行の重みの数の列を S15 へ（凍結の文なら凍結し直しが要る）。節の位置は節 4.2 の直後がよい。
  - 自信: 高
- [major] C. 本文の伸び（+828 語）が中身に見合わず、報告の決まりを薄めた
  - 位置と引用: 391 行の勧め (1) の後の凍結の段 "when symbols were made from the same recording time at a grid step of 15 s or longer ... the median difference favoured the per-person HMM over the person's own first-order chain in both cells ... (At 10 s it favoured the per-person HMM in one cell only.) At that step the own chain against the shared HMM differed between cells. ..."
  - なぜ問題か: 勧め (1) の直後に、窓の歩みしだいで本人の連鎖が負けるという結果が来るので、貢献 (2) の限定（記号化しだい）が勧めの中で濁って届く。限定は有益で結論の "report the symbolization together with the comparison" と合うが、置き場と量が問題。
  - 解消の条件: 凍結の外で 1 文の要約（例 "the own chain's strength depends on the symbolization; see Section 4.6"）を勧め (1) の前に置く。凍結の段の短縮や移動は凍結し直しが要る。
  - 自信: 中
- [major] D. 前の round の M3 は解消していない（検出の下限と remainder の桁の差）
  - 位置と引用: 54 行 "planted differences up to $3\times10^{-2}$ were not reliably detected; authors and reviewers can ask for such a detection limit"
  - なぜ問題か: remainder は $5\times10^{-4}$〜$5.2\times10^{-3}$、検査が見逃しうる差は 1〜2 桁大きいのに、報告の決まり（貢献 3）として勧めている（基準 1）。
  - 解消の条件: 貢献 3 を「この程度の検出の下限しか示せなかったこと自体を報告せよ」と限界を開示する決まりに言い直すか、検出力のある設計を示す。
  - 自信: 高
- [minor] E. 但し書きと分析の地位の説明が散らばる（55 行 "their scope is stated once, in Section 5" と食い違う）
  - 位置: "with the step's components not separated" 52・223・331・332・375（キャプション）・382・391 行。"did not carry the same independent information" とその言い換え 52・223・331・332・375・382・391 行。後付け（post hoc / added after seeing results）34・49・52・171・172・194（キャプション）・199・201・206・210・297・299・326・393・404・413 行。"Neither remainder ... stable differences" 34・54・384・401・413 行。"thirtyfold" 34・49・52・382・413 行。7 語以上の重複も 43 から 107 に増えた。
  - 解消の条件: 分析の地位の説明は節 3.4 と節 5 の 2 か所にまとめ、他は "(post hoc)" の印だけ。前の round の m1 にあたり、悪化した。自信: 高
- [minor] F. 貢献 (1) と考察の最初の段落に、序論で立てていない「予想」が出る
  - 位置と引用: 382 行 "We had guessed that the step, rather than the number of symbols, drives this shrinkage"
  - なぜ問題か: Rule 6 の観点で、問いが先に立っていない。
  - 解消の条件: 序論の 45 行付近（凍結の外）に問いとして 1 文足す。または考察の文だけにとどめ貢献 (1) から外す（外すのは凍結に触れる）。
- [minor] G. 図 2 のキャプションと他の所で、縮み方の言い方が違う
  - 位置と引用: 249 行 "shrinks by over two orders of magnitude"、他の所は "more than thirtyfold"。
  - なぜ問題か: 前者は固定の base smoothing の値、後者は symmetric refit を含む値で、読者には同じ量の矛盾に見える。
  - 解消の条件: キャプションに「固定の base smoothing のとき」と添える。
- [minor] H. S14 の文の基準値が主の値と同じで、読者が戸惑う
  - 位置と引用: 384 行 "($T=0.982$, $p=0.0005$; frequency-only baseline, descriptive: $T=0.982$, $p=0.0005$)"
  - なぜ問題か: 遷移の表が頻度だけの基準に何も足していないと読める。それを言うのか言わないのかが書かれていない。
  - 解消の条件: S14 は未決 2 で変えられない。凍結の外の文で「二つが一致したこと」を 1 句説明する。
- [nit] I. 見出しの数の組と、序論 49 行と貢献の数の繰り返し（前の round の m2・m3・対応なし）

## 引き継ぎの各指摘の判定

| # | 判定 | 理由 |
|---|---|---|
| M1 | 一部 | S12・S13 の結論は 329 行で本文に上がった。新しい分析は機構を確かめておらず（"neither confirms nor refutes"・"does not judge"）、深さを担う検証はまだ無い |
| M2 | 解消した | 考察の "What was established and what was not" に移り、限界と食い違わなくなった。新しい小さな穴は H |
| M3 | 解消していない | 指摘 D |
| M4 | 解消していない（悪化） | 方法 −149 語に対し結果 +約 640・考察 +約 230 語で、新しい分の多くが補足へ移せる細部（B・C） |
| m1 | 解消していない（悪化） | 指摘 E |
| m2 | 解消していない | 対応なし |
| m3 | 解消していない | 対応なし |
| n1 | 解消した | 題の写し間違いを直した |
| n2 | — | 偽陽性だった |

## 4. "lack sufficient depth" への応え: 一部

改訂で入った窓の歩みの比べ（節 4.6）の答えは「予想は支持されなかった」「判断しない」で、深さ（同じ構造の比べがなぜ弱いか）は新しく示されていない。深さとして読めるのは前の版からある 3 つ（本人の連鎖と残差の自己相関〔節 4.2〕・symmetric refit と data swap〔節 4.4〕・考察の確かめた / 確かめていないの区分〔384 行〕）で、今回増えていない。新しい節は但し書きと未定義の語で長く、一読では深さより「迷い」が目に入る。

## 5. 判定: 直してから回す

1. 中心の知見は TMLR の "shed light on the strengths and weaknesses of the methods" に当たり、一般化できる評価の教訓として ML の読者に届く。考察も確かめたことと確かめていないことを分けている。
2. ただし 2 頁目の貢献 (1) に定義の無い凍結の括弧の文が入り（A）、節 4.6・図 4・勧め (1) の後の段が貢献を埋もれさせ（B・C）、+828 語が中身に見合わない。
3. 直す範囲は主に補足への移動・凍結の外での定義と要約・貢献 3 の言い直し（D）で、新しい計算は要らない。ただし A・C を十分に直すには、凍結し直して逸脱を記録する判断が要る。

## 6. 読めなかった範囲と注入の疑い

- 読めなかった範囲: references.bib は読んでいない（書誌の正しさは判定していない）。補足・figdata・kit は依頼文に従い読んでいない。図 4 の実際の描画と S15 の中身は確かめていない。
- 注入の疑い: なし。
- 読んだファイル: /Users/johnd/GSE-prototype-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-integrated/round-2/brief-E.md・/Users/johnd/GSE-prototype-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-integrated/round-2/context-A.md・/Users/johnd/GSE-prototype-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-integrated/round-2/carryover-E.md・/Users/johnd/GSE-prototype-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-integrated/round-2/tmp/sources/mensh.txt・/Users/johnd/GSE-prototype-paper3/papers/per-person-learning/manuscript/main.tex
