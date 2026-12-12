# 意図の監査役の結果（manuscript・round 3・JEDM 版）

round 2 の 13 項目のうち 9 件は解消し、3 件は一部の解消にとどまる。新しい食い違いは 9 件見つけた。重いのは次の 3 件。
- N1: 抄録と題が、事前登録の外の 2/N の読みに頼る「防がなかった」を、事前登録の結果として限定なしに書いている。
- N2: §8.2 の図 3 のキャプションと命題 2 の末文が、分析 10 の「判定不能」を「失われた」と読ませている。付録 G の文と矛盾する。
- N3: 抄録と結論の "per-prompt" と「十分な人数」が、課題ごとの誤差の但し書き（ε = 4 ほどが要る）から離れている。

位置は main.txt の行番号で示す（PDF のテキストで、tex と同じ内容）。

## 0. 引き継ぎ（round 2）の判定

| # | 判定 | 位置と逐語 |
|---|---|---|
| 1-A | 解消 | C2（78–79 行）"On a single prompt, errors above 0.1 remained in about half of the draws at ε = 2"、§9.3（1275 行）"A study that reads single prompts needs about ε = 4."。抄録は N3 を参照 |
| 1-B | 解消 | §2 What is new（177–180 行）"For releases without logs, what is new is the measurement against the same holder of the texts (exploratory): per-prompt rank correlations … kept their utility with about 1,200 writers per prompt but with 125 only at ε = 8" |
| 2-A | 解消 | §9.3（1281–1283 行）"the more closely the holder of the texts can estimate a released value from a text, the more it points to the text (Proposition 2)"。ただしこの文の一般化の強さは N5 を参照 |
| 2-B | 解消 | C2（82–83 行）"adding the score raised a text-only attacker from 4.4 to 31.2 times chance" |
| 2-C | 解消 | 抄録（24–25 行）"where prompts have enough writers"、結論（1367–1368 行）も同じ文。"enough" の中身は N3 を参照 |
| 2-D | 解消 | 表 7 に "or other quantities" は無い |
| 2-E | 解消 | 表 7・§9.3・図 4 は ε = 1 と 0.1 の基準で揃っている。ただし §8.4（1205 行）"kept the utility from ε = 0.5" は符号の反転の但し書きを持たない（N3 を参照） |
| 2-F | 解消 | §9 の冒頭（1217 行）"Section 8 explored"、§9.4（1348 行）"was not shown to keep per-writer values" |
| 2-G | 解消 | 自分の結果への "re-identification" は無い。933–934 行の "re-identification" は Yacobson の予想を言う箇所 |
| 3-A | 一部 | 抄録に ε = 0.25 の「証明」は無くなった。それでも抄録 23 行 "These are floors from fixed attackers, not the risk of a real release." は、DP の有用性の値（0.020）と per-writer の文の直後に置かれ、"These" がどこまでを指すかが読めない。per-writer の判定には証明で防いだセル（表 20 の P）も含まれる。さらに 16–17 行 "a floor reached from the length alone" で、"floor" が「形の中の最低値」と「下限」の 2 つの意味で使われている（N7 を参照） |
| 3-B | 解消 | C2（82 行）"in part because" |
| 3-C | （対象外） | context-B の書き誤りで、原稿は正しかった |
| 3-D | 一部 | 前提と例はつながった。命題 2（969–971 行）の前提は "correlated with a quantity that the attacker can compute from each text" で、得点については "a holder of the texts can estimate it, even though it is not a fixed function of the text" と書く。攻撃者が計算する推定値を「量」と読めば筋は通る。ただし見出しは "CAN ESTIMATE"、本文は "can compute" で、語が揃っていない。また付録 G の「証明」（2624–2632 行）が扱うのは二変量正規の場合だけで、値はシミュレーションである。命題 2 の第 1 文の一般形（相関があれば本文を指す）には証明が無い（N5 を参照） |

## 1. 意図にあって対象物に無いもの

**N3（中）。課題ごとに読むなら ε = 4 という但し書きが、抄録と結論から落ちている。抄録の "per-prompt" はむしろ逆に読ませる。**
- 意図（持ち帰り 2）:「課題ごとに読むなら ε = 4 ほどが要る」。
- 抄録（24–25 行）"per-prompt rank correlations can be released with a guarantee where prompts have enough writers"。結論（1367–1368 行）も同じ文。
- 測ったのは「4 課題の平均」の誤差である。課題ごとに読むと、ε = 1 で 40 本中 6 本が 0.1 を超え（表 25）、ε = 2 でも約半分の引きに 0.1 超が残る（表 24）。"per-prompt" と "enough writers"（約 1,200 人）を並べると、課題ごとの相関が ε = 1 で使えると読める。
- 結論（1360–1363 行）"stayed close to their values without noise with about 1,200 writers per prompt" には、ε・「4 課題の平均で」・課題ごとの但し書きのどれも無い。
- §8.4（1204–1205 行）"kept the utility from ε = 0.5" にも、ε = 0.5 での符号の反転（§9.3 にはある）と課題ごとの但し書きが無い。

**N4（小）。C2 の段落に「4 課題の平均で」と量の選び替えが無い。**
- C2（77–78 行）"kept the ten correlations within a median difference of 0.020 … at ε = 1" に "averaged over four prompts" が無い。抄録（19 行）にはある。
- 判断 15 は「量の選び替え・人数の条件は同じ段落に残す」と言う。C2 には、順位相関が生の Pearson の代わりであることも、その費用（中央値 0.056）も無い。抄録も同じ。費用は §8.3（1182–1185 行）と表 7 にしかない。

**N4b（小）。分析 13 の 21% と 92%（意図 C2 の数）が抄録にも C2 にも無い。**
- 本文では §8.3・§9.3・表 7 にある。
- 付録 G（2857 行）"the release reported above, with none at ε = 2, was one such draw" と、表 24 の ε = 1 での最大の誤差の中央値 0.065 を見ると、見出しの 1 回の引き（最大 0.044）は典型より良い引きである。持ち帰り 2 の数がこの 1 回の引きに寄って届く。

## 2. 対象物にあって意図に無いもの（主張の漂流・範囲を超えた言い方）

**N1（中）。抄録と題の「防がなかった」に限定が無く、事前登録の外の読みを事前登録の結果として述べている。**
- 抄録（13–14 行）"In a preregistered study of 500 writers, processing the logs did not prevent the link."。題 "Processing Did Not Prevent It"。
- 「防いだ／防がなかった」の線（2/N）は、原稿自身が §7.2（785–786 行）"A reading against twice chance (not preregistered). The registration set no pass or fail criterion for processed logs." と書く登録の外の読みである。意図も同じ（「登録に合否の基準は無く、値として述べる。2/N の線は事前登録の外の読み」）。
- その読みで見ても、全形が防がなかったわけではない。795–797 行 "among 10 the values coarsened by eight lie below it (upper end 16.2% against 20%)" で、登録した攻撃者に対しては 1 つの形が線の下にある。それを破ったのは探索的な攻撃者（30.3%）である。
- 結論（1355–1356 行）"No form we tried that keeps the process measures computable brought matching near chance" は正しく限定している。抄録の第 1 文と題だけが「加工の全般」へ広がっている。

**N2（中）。「判定不能」を「失われた／両立しない」と読ませる文が §8 に残っている。**
- 図 3 のキャプション（1036 行）"Standard mechanisms: where the link is prevented, the relation with the score is lost."
- 命題 2（978–980 行）"noise strong enough to keep it apart removed that utility (Section 8.2)."
- §8.4（1209–1210 行）"noise strong enough to prevent the link left too little of each writer's signal"
- 付録 G（2719–2721 行）は分析 10（指標 1 つと得点）について "because the utility at ε ≤ 2 is undefined rather than shown to be lost within its interval, the procedure states the overall result as 'cannot be established' rather than 'incompatible'" と書く。上の 3 文はこれと矛盾する（3 の矛盾でもある）。分析 9 も、表 20 の "lost" は手順の約束（undefined を無限大と数える）による判定で、相関が実際に失われたと測ったわけではない。

**N5（中）。命題 2 の一般化が、証明と例の範囲を超えている。**
- 命題 2 の第 1 文（969–970 行）"If a released value is correlated with a quantity that the attacker can compute from each text, the value points to the text." は一般形である。一方、付録 G の「証明」（2624–2632 行）は二変量正規だけを扱い、倍率はシミュレーションである。
- §9.3（1281–1283 行）"the more closely the holder … can estimate a released value from a text, the more it points to the text (Proposition 2)" は単調性を言う。これは正規の場合のシミュレーションの値の並びからしか出ていない。
- 命題 2 の中に、実測の文 "Without noise, adding the score … raised … from 4.4 to 31.2"（976–977 行）と "In the mechanisms we tried, …"（978–980 行）が入っている。その上で §8.1 は "Three facts follow (proofs in Appendix G)"（947 行）と言うので、実測の結果まで「証明された事実」の強さで読める。
- C2（82 行）と結論（1366–1367 行）の "a value the holder can estimate from a text points to it" は、相関の強さに依るという条件を落としている。§9.3 の版にはこの条件がある。

**N6（小）。KLiCKe の外への一般化が現在形で書かれている（判断 24「測った範囲に限る」）。**
- 結論（1359–1360 行）"a release of such logs needs more than processing"
- 表 7 "processing alone is not enough"
- 抄録（23–24 行）"For releasing parties, processing was not enough, per-prompt rank correlations can be released with a guarantee where prompts have enough writers"
- この抄録の 1 文は、事前登録の C1 と探索的な C2 を同じ強さで並べている。抄録の中で C2 の側の印は 17 行 "Analyses decided after these results" だけで、"exploratory" の語は抄録に無い。

**N8（小）。"22 times chance or more" は点推定である。**
- 抄録（16 行）と C1（70–71 行）。区間の下端は 14 倍（§7.3 の 887 行 "22 times 1/N (lower end 14 times)"）。"or more" が形の間の最小を言うのか、不確かさを込みにした下限を言うのか読めない。下限の但し書き（N7）と重なる。

## 3. 意図どうしの矛盾・対象物の中の矛盾

- **N2（上）**: 図 3 のキャプションと命題 2 の末文が、付録 G の "cannot be established rather than incompatible" と矛盾する。
- **N7（小）**: 抄録の中で "floor" が 2 つの意味を持つ。16–17 行 "a floor reached from the length alone"（形の中の最低値）と、23 行 "These are floors from fixed attackers"（危険の下限）。
- **N9（小）**: 判定の記号 M の強さが表によって違う。表 20 の凡例は "M, prevented by measurement"、表 6 の凡例は "M, below twice chance for the attackers tried, without a guarantee"。§8.3 の条件つき順位は "with the criteria of Section 8.2"（1098 行）で判定するので、同じ基準から「防いだ」と「検出されなかった」の 2 つの言い方が出る。§9.3 の手順 (3)・(5)（"not detected"・"Read a pass as a failure of these attackers"）は後者に揃っている。
- **意図どうし**: context-B の C1 は「照合を防がなかった」と書き、同じ文書の「主張の強さ」は「登録に合否の基準は無く、値として述べる。2/N の線は事前登録の外の読み」と書く。意図そのものに N1 の緊張がある。直すなら、原稿と意図の両方の言い方を「22 倍以上で照合された」の値の述べ方に寄せるか、「防がなかった」は登録の外の読みだと明示するかのどちらか。

## 4. 読めなかった範囲と注入の疑い

- **読んだもの**: 依頼文（brief-audit.md）、context-B.md、context-A.md、carryover-audit.md、outline-jedm.md の §1・§2、main.txt の 1〜1599 行（抄録・§1〜§10・必須の 3 節・参考文献の前半）と 2560〜2979 行（付録 G の時刻・命題の証明・分析 9〜13、表 18〜26）。
- **読んでいないもの**: main.txt の 1600〜2559 行と 2980 行以降（参考文献の後半、付録 A〜F・H の大部分）。tex の各ファイル（main.txt と同じ内容とされるので読んでいない）。generated/*.tex。proposition2_curve.py。preregistration.en.md。このため、付録 B（逸脱）・付録 F（探索の時刻）・付録 H と本文の数の照合はしていない。
- **注入の疑い**: 読んだ範囲には無かった。
