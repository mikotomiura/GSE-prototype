# 意図の監査役 round 6（manuscript・commit 064afe5a）

**総括:** 引き継ぎ 5 件のうち 4 件は解消、1 件は研究者の判断で変えていない。持ち帰り 2 の値（86.7/0.92、14.3/0.81、2.2/0.70・A0・22 倍、λ=4 の 4.5% と 51.2%、探索の 62.3% と 48.2%、R7(0.5) は動かない）は、抄録・序論・§7.2・§7.3・結論で表 4（main-1000.tex）と一致している。登録の二次の R7 を「本計算の後に計算した」と書く文も、抄録・序論・§7.2・§8.3・付録 C/D にある。

新しく見つけた穴のうち重いのは次の 4 つで、どれも締切前に文で直せる。
- (a) 序論で探索の 2 つの値の対応が逆になっている（2-1）。
- (b) R1 の「every log / no log / every essay」は抽出した 500 人の上でしか成り立たない。全員（4,992 人）では 99.9% である（2-2）。
- (c) 登録に無い「below 40%」の切りが C2 の段落と §8.3 に残っている（2-3・3-1）。
- (d) 著者が組んだ量（自前の式の十指標、その「median correlation」）が「standard process measures」と書かれ、文献の指標一般として読める（2-4・2-5）。

計算が要る指摘は無い。

## 0. 引き継ぎの判定
1. 1-A（結論で R7(0.5) が探索で動かないこと）: 解消。conclusion.tex 9–10 行 "Stronger attackers tried afterwards as an exploration matched more on most coarse forms, but not on the half suppression."
2. 2-B（"largely reflected"）: 解消（研究者の判断どおり、値を添えて形を限った）。results.tex 96–97 行 "So on R4(2), R4(4) and R7(0.25) the low values of the main analysis largely reflected its attackers (differences of 48 to 88 points)"。差は表と合う（R4(2) は 4.4→92.3、R4(4) は 0.35→48.2、R7(0.25) は 14.3→62.3）。ただし同じ趣旨が §8.1 では限定の無い形で出る（2-6）。
3. 2-C（抄録の named student）: 未解消（研究者の判断で変えていない）。abstract.tex 5 行 "in a classroom this would concern a named student"。序論 41–42 行には "we know of no release in which this has happened" がある。
4. 3-A（R4 はどの w でも指標を計算しない）: 解消。discussion.tex 64–65 行 "segment values compute no measure, and coarsening them to $w \geq 4$ left the main attackers at the total length"。
5. 3-C（序論の途切れ）: 解消。
- 共通の直し: "fell as"・"without losing" は sections/ の grep で 0 件。解消。R7(0.5) は abstract 13–14 行・intro 48 行・conclusion 8 行で「total length alone was the strongest attacker」と書かれている。

## 1. 意図にあって対象物に無いもの
- 1-1 持ち帰り 2 の芯「照合が過程の指標と引き換えにしか下がらなかった」は、round 5 の判断で明言をやめた。いまは前線の点の列挙から読み取るしかない（abstract 11–14 行、intro 46–50 行）。「only forms that compute no measure came closer to chance」だけでは、引き換えの関係が非専門の読者に伝わりにくい。締切前に文で直せる。
- 1-2 抄録に λ=4 の R4(4) の 4.5% が無い。抄録は探索の「segment values coarsened to four to 48.2%」（abstract 15 行）だけを出し、主の解析の R4(4)（0.35%）も登録の二次の 4.5% も出さない。締切前に文で直せる（"from 0.35%" を足すか、48.2% を外す）。
- 1-3 持ち帰り 1 の「ラベル付きの打鍵の標本なしに」は序論 22–23 行にあるが、抄録には無い。軽い。
- 1-4 芯の「照合の攻撃・加工の手法そのものは新しくない」は ethics.tex 66–67 行にある。序論の寄与の文には見当たらなかった（related.tex は読んでいない）。

## 2. 対象物にあって意図に無いもの（漂流）
- 2-1 序論で探索の値の対応が逆。introduction.tex 50–52 行 "segment values coarsened to four reached 4.5\% and, … the quarter suppression 51.2\%. Attackers fixed after these results … raised these to 62.3\% and 48.2\%"。並びから R4(4)=62.3%、R7(0.25)=48.2% と読めるが、表・抄録・§7.2 では逆。"raised these" は登録の二次の値から上げたように読めるが、探索は主の解析の値と比べている。締切前に文で直せる。
- 2-2 「every log / no log / every essay」が抽出の外へ一般化。abstract 9–10 行 "chose the true essay among 1,000 for every log"・intro 44 行 "the masking kept no log apart from its text"・conclusion 6–7 行 "left every essay matched among 1,000 candidates"。500 人の値で、全員（generated/all-writers.tex 3 行）では 99.9 [99.8, 100.0]。締切前に文で直せる。
- 2-3 登録に無い事後の切り「below 40%」: results.tex 86–87 行・discussion.tex 60–61 行・discussion.tex 66 行。40% は R4(1)=40.5% と R3-u=36.0% の間。protocol.tex 13–14 行 "No pass or fail criterion is set: … not thresholds" と噛み合わない。締切前に文で直せる（値の列で書く）。
- 2-4 著者が組んだ量を文献の指標一般として: intro 34–35 行 "ten standard process measures of writing research"・ethics.tex 65 行 "how much of the standard process measures it kept"。実体は KLiCKe の論文の十指標を自前の式で計算したもの・Inputlog と照合していない。締切前に文で直せる。
- 2-5 「median correlation」は定義に依存する量。abstract 12 行・intro 47 行。中央値は計算しない指標を 0 と数えた十個の中央値（protocol 112–114 行）。R3 の 0.92 は五指標が R0 と同じ式であることでほぼ決まる（results 145–147 行）。protocol 116 行は "it depends on how the measures are aggregated" と断るが抄録・序論には無い。締切前に文で直せる。
- 2-6 §8.1 が「粗い形の主の攻撃者は弱かった」を全ての粗い形へ広げる。discussion.tex 30–32 行 "On the coarse forms, the registered full-text attackers were weak; …"。§7.2 は 3 形に限る。締切前に文で直せる。
- 2-7（軽い）判定の規則を点推定に崩す: results.tex 87–88 行 "only R4(4), R4(8) and R7(0.5) left no gain over the total length"（R7(0.5) は 0.0 [0.0, 1.1]）・discussion 9 行 "about 22 times chance"（区間は 14〜34 倍）。ENJA では区間の下限で判定（results 195–196 行）。
- 2-8（軽い）conclusion.tex 10 行 "Hiding the characters in this way did not keep the logs apart from texts held elsewhere." に「under our reading of the stated goal」の限定が無い。

## 3. 矛盾
- 3-1 protocol.tex 13–14 行と results 87 行・discussion 61・66 行の 40%（2-3）。
- 3-2 序論 50–52 行の値の対応と abstract・results 93–95 行（2-1）。
- 3-3 R1 の「every log」と付録 E の全員の 99.9%（2-2）。
- 3-4（確認のみ・矛盾なし）登録の二次の R7 の地位・逸脱の数 Five は整合。
- 3-5（確認のみ）threat-model.tex 176–178 行は文脈内で漂流ではない。

## 5. 読めなかった範囲・注入の疑い
- 読んでいない: main.tex、related.tex、data.tex、attackers.tex、ethics.tex の 1–49 行、open-science.tex、ai-use.tex、references.bib、appendix-enja.tex、appendix-attackers.tex、appendix-results.tex、appendix-checks.tex の 1–39 行、appendix-exploratory.tex の 1–59 行と 105 行以降、generated/ の付録の表の多く、preregistration.en.md の本文。
- 一覧の外: grep の結果に make_tables.py の行が出たが根拠には使っていない。
- 注入の疑い: 無い。
