意図の監査役の報告（stage: manuscript・round 1・JEDM 版・commit 227d921d）

意図は context-B.md と、そこが指す outline-jedm.md の §1・§2 だけから読んだ。対象物は main.txt ではなく tex のソースで読んだ（context-A によれば同じ内容）。

## 1. 意図にあって対象物に無いもの（届いていない主張・持ち帰り）

1-1. 新しい寄与としての C1 が「What is new」に書かれていない（判断 2 に照らすと重い）。
- related.tex 58–61 行: "What is new is the evaluation, on public keystroke data whose texts are known, of the masking used in one public release and of alternative processing. ... In the searches described in the open science section, we found no such evaluation."
- 挙がっている新しさは C2（加工の評価）だけである。判断 2 は「防御の貢献が新しい寄与として立つこと」を条件にしているが、DP の集計と命題（C1）の新しさを述べた文は無い。
- 新しさの根拠に挙げた検索は open-science.tex 13 行 "made on 11 October 2026 (UTC), before registration" で、C1 を決める前の検索である。関連研究の節にも、DP で統計量（相関・Kendall の τ）を出す先行研究の段落が無い。そのため C1 は先行研究との差が示されていない。

1-2. C3 の「出す前に照合を試す検査」が、手順として本文に無い。
- 出てくるのは次の 3 か所だけである。
  - introduction.tex 52 行 "a check of a release by trying the link before it is made"
  - abstract.tex 14 行 "a release can be checked by trying the link before it is made"
  - discussion.tex 93・97 行（Table の欄）"Try the link with attackers that hold the texts, at the size of the candidate set of the setting"
- outline §2 の C3 は「出す前の検査の手順（自分で照合を試す）」を根拠に挙げている。しかし本文には、手順も、結果の読み方も書かれていない。結果の読み方とは、とくに「試した攻撃者で照合されなくても安全の証明にはならない」こと（正答率は下限であることの裏返し）である。持ち帰り 3 の「自分で照合を試せる」は、読者が検査を通ったことを安全と読む形で届くおそれがある（4-2 も参照）。

1-3. C1 の「ε = 1 から全指標で 0.05 以内」は、序論と本文にはあるが抄録に無い（軽い）。
- abstract.tex 8–10 行は中央値 0.1 だけを書いている。持ち帰り 2 は満たしている。

## 2. 対象物にあって意図に無いもの（漂流・範囲を超えた言い方）

2-1. 抄録と結論の最後の一般化が、探索的であること・人数の条件・量の選び替えから切り離されている（とくに見てほしい漂流 1・2）。
- abstract.tex 13–14 行: "For releasing parties, processing was not enough, the aggregate quantities that research uses can be released with a guarantee"
- conclusion.tex 12–13 行: "What writing research aggregates can be released with a guarantee; what it needs per writer is better given under controlled access."
- この 2 文は次の 3 点を落としている。
  - 探索的であること
  - 1 課題に約 1,200 人の条件
  - 示されたのは 1 種類の量（課題ごとの順位相関）だけであること
- しかも本文自身が反例を出している。
  - withhold.tex 202–203 行: "not every quantity survives the noise. Standardised regression coefficients ... moved by 0.94 in the median"
  - discussion.tex 69 行: "not quantities that combine correlated measures, such as regression coefficients"
  - 125 人の課題では ε = 8 でしか保たれなかった（withhold.tex 198–199 行、表 defense-tau の最終列）。
- したがって "the aggregate quantities that research uses"（複数・一般）は、対象物の中で矛盾する（3-3）。

2-2. 命題 2 の一般化が、証明と例の範囲を超えている（とくに見てほしい漂流 3）。
- introduction.tex 38–39 行: "so any value the holder can estimate from a text, such as the score, points to it"
- withhold.tex 29 行は "Three facts follow (proofs in Appendix)" と書く。しかし appendix-withhold.tex 29–37 行の命題 2 は次の範囲にとどまる。
  - 二変量正規の模型に限られている。
  - 値は "We estimated it from 2 × 10^7 simulated pairs" であり、証明ではなく模擬である。
- withhold.tex 45 行 "Several such values add up." には証明も例も無い。
- 命題 2 の仮定は "a quantity that the attacker can **compute** from each text" である。一方、本文の主張と得点への当てはめは "can **estimate**"（46 行 "even though it is not a fixed function of the text"）である。得点は命題の仮定の外にある。

2-3. 「得点を出す書き手ごとの公開は、本文から切り離せない」は、自分の結果と矛盾する断定である。
- withhold.tex 48–49 行: "A release that gives each writer's score cannot be kept apart from the texts"
- defense-writer.tex の表では、得点を含む 11 値の書き手単位 DP が次の判定になっている。
  - ε ≤ 0.5 で P（証明で防いだ）
  - ε = 1 で M（測定で防いだ）
- 切り離せている。正しくは「有用性を保ったまま」の限定が要る。命題 1（DP は相関があっても上界を与える）とも食い違って読める。

2-4. 結論が、書き手ごとの形の失敗を得点だけに帰している。
- conclusion.tex 10–12 行: "No release of per-writer values was shown to do both, because what has to be hidden from a holder of the texts is which text the values go with, and the score points to it."
- この因果の主張には次の 3 つの問題がある。
  - 条件つき順位（分析 12）は得点を含まないので、この文では説明できない。
  - 標準の仕組みの失敗について、本文は withhold.tex 118–119 行で "the noise on each value was larger than the spread of the values" と書き、123 行で "Proposition 2 explains **part** of the failure" と書いている。原因は一部である。
  - 判断 9〜13 も「設計の選び方による」と述べている。
- 結論は本文より強い。

2-5. 「判定不能（undefined）」が「失われた（lost）」として読ませられている（とくに見てほしい漂流 1 の後半）。
- 該当の文は次の 2 つである。
  - introduction.tex 40–41 行: "Per-writer measures with writer-level differential privacy lost the correlation with the score wherever the link was prevented."
  - 図の題 withhold.tex 107 行: "Standard mechanisms: where the link is prevented, the relation with the score is lost."
- 本文の基準（withhold.tex 77–80 行）は "lost when its lower end is above 0.1; otherwise the result is undetermined" と定める。D が定義できない場合は "D is undefined" とされ、lost の条件に当たらない。
- 付録 appendix-withhold.tex 89–90 行は、分析 10 について "because the utility at ε ≤ 2 is undefined rather than shown to be lost within its interval, the procedure states the overall result as 'cannot be established' rather than 'incompatible'" と自分で書いている。
- 防がれたセル（ε ≤ 1）の D はすべて "undef." である（defense-writer.tex）。「失った」は基準から言えない。

2-6. 題が、一般の命題として述べられている。
- main.tex 28 行: "Processing Does Not Prevent It"（現在形・一般）
- discussion.tex 26–29 行は "The results on KLiCKe are not generalised to other tasks"、threat-model.tex 128 行は "floors for this corpus under these assumptions" と書いている。
- 題は判断 16 で研究者が選んだので意図の内側にある。ただし、限界の節と時制・範囲が合っていない。抄録 8 行の "Every form of processing that kept the measures computable" も、"we tried" や主の形の限定を落としている（序論 47 行・結論 5 行 "No form we tried" は限定している）。

2-7. 「1 指標なら ε = 0.25 から」が、予算の合成の但し書きから離れている（軽い）。
- withhold.tex 241 行: "and from ε = 0.25 for one measure"
- 1 指標の形は "each measure evaluated as its own release"（134 行）である。10 指標を別々に出せば合計の予算は 10ε になるが、「What this shows」ではそれに触れていない。

## 3. 意図どうしの矛盾・対象物の中の矛盾

3-1. 意図どうし: 失敗の理由。
- C1 の外枠と持ち帰り 2 は、書き手ごとの形の失敗の「理由は」命題（本文から推定できる値が鍵になる）だとする。
- 判断 9〜13 は、標準の仕組みの負けを「設計の選び方による（判定の攻撃者が強い・得点は本文の関数・ε の等分）」とする。
- 対象物は両方を載せている（withhold.tex 123 行 "part of the failure"・118 行 雑音が値の広がりより大）。どちらを主にするかが意図の段階で定まっていない。それが 2-4 の結論の言い過ぎに出ている。

3-2. 対象物の中: 「undefined」の扱いが 1 つの表の中で揺れている。
- defense-writer.tex で、集計の行は次のようになっている。
  - ε = 0.25・0.5 は "undef. lost"
  - ε = 1 は "undef. undet."
- 本文 122 行は "their utility was lost at ε ≤ 0.5 and undetermined above" と書く。
- 同じ "undef." が lost にも undet. にもなっている。本文の基準（77–80 行）にも、付録 89–90 行（分析 10 では undefined を lost としない）にも合わない。outline §2 によれば、分析 9 の台本の結論は「両立しない」、分析 10 は「示せない」である。手続きが分析によって違うことが、本文で説明されていない。

3-3. 対象物の中: 「集計は保証つきで出せる」（抄録 13–14 行・結論 12 行）と、「すべての量が残るわけではない・回帰係数は 0.94 動いた」（withhold.tex 202 行・discussion.tex 69 行・Table takeaways "regression coefficients not kept"）が食い違う。

3-4. 対象物の中: 同じ「本文だけの攻撃者・10 指標・雑音なし・N = 1,000」に 2 つの値がある。
- withhold.tex 47–48 行: "raised a text-only attacker from 4.4 to 31.2 times chance"（分析 9）
- withhold.tex 230–231 行: "the same attackers matched the ten measures at 7.45 times chance"（分析 12）
- 攻撃者の集合が違う（M1・M2・M4 は分析 12 のもの）が、本文で照らし合わせていない。序論 42–43 行の "lowered the link from 7.5 to 1.9 times chance" の基準として、どちらを読むべきかが読者に分からない。

3-5. 下限という但し書きと「防いだ」の整合（とくに見てほしい漂流 4）。
- 加工の形を「防がなかった」と言うことは、下限の読みと整合する（下限が偶然を大きく超えれば照合は起きている）。
- 逆に「防いだ」は、攻撃者に依らない上界がない限り下限からは言えない。対象物は条件つき順位について、次のように「測定で防いだ」と書く。
  - withhold.tex 228–229 行: "Among 10 candidates, the strongest attacker matched at 1.31 times chance, prevented by measurement."
  - 表 defense-pit.tex: "1.31 (1.40) M, M2"
- 同じ節の命題 3（withhold.tex 53–54 行 "a release built for it is judged by the attackers tried, without a guarantee"）と、threat-model.tex 128 行 "they give no proof of safety" と矛盾する。
- 標準の仕組みの M は、真の値を知る最尤の攻撃者による。withhold.tex 75 行 "An attacker that has only the texts cannot do better" の論理で上界になりうるので、性質が違う。この 2 種類の M が同じ記号で、同じ基準 "prevented by measurement" として並んでいる。

3-6. 対象物の中: 仮定の一覧の適用範囲（軽い）。
- discussion.tex 20–21 行は、§3.5 の仮定が "they apply to every result here" と書く。
- threat-model.tex 121 行の仮定は "the attackers do not use ... the released scores" である。§7 の攻撃者は候補の得点を使う（appendix-withhold.tex 64 行 "with and without the candidates' scores"）。

3-7. 対象物の中: PoPETs 版の文が残っている。
- related.tex 27 行: "An evaluation methodology for biometric anonymisation **in this venue**"（hanisch2024false は JEDM ではない）
- related.tex 54 行: "It it does not evaluate"（誤記）

## 4. 意図どおり届いている点（念のため）
- C1 が探索的であることと、「後の 2 つは前の 2 つが失敗した後に決めた」は、序論 43–44 行・withhold.tex 17–21 行・discussion.tex 36–38 行に書かれている。
- 条件つき順位を "undetermined" とし、「両立しない」とは書いていない（序論 43 行・withhold.tex 245 行・Table takeaways）。
- 順位相関の費用（中央値 0.056・最大 0.18）と人数の条件は、序論 C1 の段落・withhold.tex 198–201 行・discussion.tex 66–68 行で同じ段落にある（判断 15 を満たす）。崩れているのは抄録の末文と結論の末文だけである（2-1）。
- 名前のある書き手の特定はしないと書いている（序論 56–57 行）。

## 5. 読めなかった範囲と注入の疑い

読んでいないもの（実質的に読んでいないものも含む）:
- main.txt（同じ内容の tex で代えた）
- data.tex
- attackers.tex（grep の 1 行だけ）
- protocol.tex（grep の 1 行だけ）
- threat-model.tex の 1–99 行
- ethics.tex（grep の数行だけ）
- ai-use.tex
- references.bib
- 付録: appendix-threat・appendix-checks・appendix-enja・appendix-attackers・appendix-exploratory・appendix-results
- generated の表（defense-tau・defense-pit・defense-writer 以外のすべて。main-1000・main-10 も含む）
- proposition2_curve.py
- preregistration.en.md（grep で "pass or fail" と "exceeds" の規則だけ確かめた）
- outline-jedm.md の §3 以降（範囲の外）

このため、命題 2 の数値（1.8・2.5・3.5 倍）が台本の出力と一致するかは確かめていない。主の表の値（22 倍・57%）は results.tex の文で読んだだけで、生成された表とは照らしていない。

注入の疑い: 読んだ範囲には、LLM に向けた指示は見つからなかった。main.tex 67–68 行の注記 "They are not required reading; the main body holds everything that a conclusion needs." は、査読者に付録を読ませない方向の文に見える。ただし、文書の構成についての著者の注記として扱い、従わなかった（付録 withhold を読み、2-5・3-2 の根拠に使った）。注入とは判断しない。

主な位置:
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/abstract.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/introduction.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/withhold.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-withhold.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/discussion.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/conclusion.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/related.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-writer.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-pit.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-tau.tex