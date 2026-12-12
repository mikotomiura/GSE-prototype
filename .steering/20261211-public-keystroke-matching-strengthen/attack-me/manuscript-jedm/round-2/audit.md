# 意図の監査（round 2・manuscript・JEDM 版・commit dd636a87）

対象物は `/Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-2/tmp/main.txt` で読んだ。位置は main.txt の行番号（L）と節番号で示す。意図は context-B.md だけから読んだ。

## 0. 引き継ぎの判定（carryover-audit.md の各項目）

| # | 判定 | 位置と逐語・理由 |
|---|---|---|
| 1-1 | 一部 | §2 の "STATISTICS UNDER DIFFERENTIAL PRIVACY" の段落（L152–163）に、先行研究 3 本と "what is new in Section 8 is that measurement" が入った。しかし "WHAT IS NEW." の段落（L172–178）は §7 の評価だけを新しさとして挙げており、§8 に触れていない。"In the searches described in the open science section, we found no such evaluation" の検索（L1459–1465、2026-10-11・登録の前）も、加工の評価だけを対象にしている。「none measures, on the same data, …」（L160–162）は 3 本を読んだうえでの言い方で、検索の裏付けは無い。判断 2 の条件「防御の貢献が新しい寄与として立つこと」が、新しさを述べる段落にまだ届いていない。 |
| 1-2 | 解消 | §9.3 末の 5 段（L1318–1327）。(3) は "Count the link as not detected"、(5) は "Read a pass as a failure of these attackers, not as a proof" で、下限の但し書きとも合っている。 |
| 1-3 | 解消 | 抄録 L18–20 "kept every correlation, averaged over four prompts, within 0.05 of its noiseless value from ε = 1, with about 1,200 writers per prompt"。 |
| 2-1 | 一部 | 抄録の該当文（L17–21）は直っている。残りが 3 か所ある。①抄録の末文 L23–24 "per-prompt rank correlations can be released with a guarantee" は、探索的であること・人数・ε の但し書きから離れている。②結論 L1349–1351 "Per-prompt rank correlations … stayed close to their values without noise" に、ε・約 1,200 人・4 課題の平均の限定が無い。③結論の末文 L1355 "Per-prompt rank correlations can be released with a guarantee" も但し書きが無い。L1348 の "(exploratory)" は前の文にしか付いていない。 |
| 2-2 | 一部（下の 2-A・2-B を参照） | 命題 2 の主文（L968–970 "If a released value is correlated with a quantity that the attacker can compute from each text, the value points to the text"）は弱めてある。しかし同じ命題の中に、証明と例を超える文が 2 つ残っている。L973 "Several such values add up." は付録 G の証明（L2612–2620）が単一の 2 変量正規しか扱っていない。L976–978 "A release that gives each writer's score precisely enough to keep a utility defined by it cannot be kept apart from the texts, and noise strong enough to keep it apart removes that utility" は、1 つのコーパス・1 つの仕組み・1 つの有用性の定義から得た経験的な結果を、命題の中で「できない」と言い切っている。 |
| 2-3 | 一部 | 「有用性を保ったまま」の限定は入った（L976–977）。ただし動詞が "cannot be kept apart" のままで、結果は「示せなかった」に留まる。§8.2 では ε ≤ 2 の補正が計算できず、効用を保てたのは ε = 12・16 の 5 件だけ（L1054–1056）で、間の範囲は判定できていない。抄録・序論・§8.4 の "was not shown" と強さが揃っていない。 |
| 2-4 | 解消 | 結論 L1353 "Part of the reason is …"、§8.2 L1058 "Proposition 2 explains part of the failure"。ただし序論にずれが残る（下の 3-B）。 |
| 2-5・3-2 | 解消 | §8.2 L1006–1049 に、規則（"set it to infinity, so a D undefined in every resample counts as lost"）を書いた。 |
| 2-6 | 研究者の保留 | 題は変えていない。再掲しない。 |
| 2-7 | 解消（小さな残り） | §8.3 L1089–1090 "each measure evaluated as its own release, so its ε is that of a single release"。ただし図 4 の題 L1141 "one correlation alone at every ε" と §9.3 L1297 "a single correlation from ε = 0.5" には、単独の公開であることの添え書きが無い。 |
| 3-3 | 解消 | 集計を順位相関に限った（抄録・§8.4・§9.3）。 |
| 3-4 | 解消 | L1170–1172 "This reference is higher than the 4.4 of Section 8.2 because these attackers model correlated errors and a variance that depends on the text"。 |
| 3-5 | 解消 | L1167–1168 "no link was detected by the attackers tried, which is not a guarantee"、表 6 の "M, below twice chance for the attackers tried, without a guarantee"。 |
| 3-6 | 解消 | §3.5 L283–284 "(in Section 7; the releases without logs of Section 8 add attackers that use the score)"。 |
| 3-7 | 解消 | 全文を grep したが "in this venue" は 0 件だった。 |

## 1. 意図にあって対象物に無いもの

1-A. 課題ごとの誤差（ε = 1 で 40 中 6 が 0.1 超・0.1 以内は ε = 2 から）が、§8.3 の本文にしか無い。
- 意図（context-B の C2）: 「課題ごとでは ε = 1 で 40 中 6 が 0.1 を超え、0.1 以内は ε = 2 から」。
- 対象物: §8.3 L1147–1149 "at ε = 1, 6 of the 40 correlations of a measure on a prompt moved by more than 0.1 (largest 0.155), and from ε = 2 none did" だけに書かれている。抄録・序論 C2・§8.4・§9.3・表 7・結論には無い。
- これが効く理由: 公開されるのは課題ごとの相関で、4 課題の平均は解析の側で作る量である。課題 1 つの相関を使う読者にとって効くのは課題ごとの値なのに、見出しの数（平均で ε = 1 から 0.05 以内）だけが前に出ている。

1-B. 新しい寄与としての §8 が、"WHAT IS NEW." に届いていない（上の 1-1 の残り）。

1-C. 持ち帰り 2 の「書き手ごとの値は、本文から推定できる値が鍵になるので」は、序論 C2（L79–82）と結論（L1353–1355）に届いている。ただし理由の扱いの強さが箇所によって違う（下の 3-B）。

## 2. 対象物にあって意図に無いもの（漂流・範囲を超えた言い方）

2-A. 命題 2 の一般化が、§9.3 で推奨として広がり、自分の推奨と矛盾している。
- L1302–1303 "Such a release should not include the score or any other value that the holder of the texts can estimate from a text (Proposition 2)."
- 一方で、過程の指標そのものも本文から推定できる。テキストだけの攻撃者が、雑音なしの指標 10 個で 4.4 倍（L1059–1060）・7.45 倍（L1169–1170）に達し、条件つき順位にも依存が残る（"distance correlation 0.10"、L1189）。字義どおりに読むと、書き手ごとの指標の公開そのものが排除される。意図の C3 は「書き手ごとの値に得点を入れない」までであり、"any other value" は範囲を超えている。

2-B. 命題 2 の "points to the text" が、相関の強さを問わずに「鍵」と読ませる。
- L969–970 では、相関があれば "points to the text" とだけ言っている。付録 G（L2619）では ρ = 0.1 で 1.26 倍で、2 倍の線を超えるのは |ρ| ≈ 0.36 からである（L972）。
- 意図の「どれも本文を指す鍵になる」も同じ強さで書かれており、意図そのものが証明の量的な範囲を超えている。命題 1 の 2/N の線と並べて、「どの強さから判定の線を超えるか」を命題の文に持たせないと、序論 C2 の "points to it"（L82）も一般命題として読まれる。

2-C. 抄録・結論の「保証つきで出せる」が、但し書きのない一般の推奨として読める（2-1 の残りを参照）。
- L23–24 "per-prompt rank correlations can be released with a guarantee"、L1355 も同じ。
- 保証（DP）は人数に関係なく成り立つ。しかし有用性は人数に依存する（125 人では 10 相関が ε = 8 でしか保てない、L1153–1154）。「保証つきで出せる」だけでは、有用なまま出せると読まれる。

2-D. 表 7 が、試していない「ほかの量」に推奨を広げている。
- 表 7 L1274–1275 の行見出し "Correlations or other quantities per prompt" と、§9.3 L1293–1294 "release the quantities with writer-level differential privacy"。
- 試した量は順位相関と回帰係数だけで、回帰係数は失敗している（L1158–1161）。"other quantities" に向けた推奨の根拠は無い。

2-E. ガイダンスでは、見出しより有利な ε と基準に替わっている。
- 表 7 L1277 "about 1,200 writers per prompt for ten correlations at ε = 0.5"、§9.3 L1295–1296 "stayed within 0.1 … in the median from ε = 0.5"、図 4 の題 L1140–1141 "from ε = 0.5"。
- 抄録と序論は「全指標が 0.05 以内・ε = 1 から」である。ε = 0.5 では削除の割合が 0.17 動き、符号が変わっている（L1114–1115）。ガイダンスは中央値の基準を使い、その例外を書いていない。課題ごとの但し書き（1-A）も無い。

2-F. 考察で、探索的な結果と「判定不能」の扱いが強くなっている。
- §9 冒頭 L1214–1216 "Withholding the logs and releasing per-prompt rank correlations with differential privacy did better where the question allowed it" には探索的の印が無い（§9.1 L1242 にはある）。
- §9.4 L1337–1338 "kept rank correlations per prompt and did not keep per-writer values"。"did not keep" は、条件つき順位の「判定不能」（指標の構造は 0.005 の差で保てている）と標準の仕組みの失敗を一括して「保てなかった」と読ませる。意図の「両立しないとは言わない」から離れている。抄録・§8.4 の "was not shown" に揃えるべきである。

2-G. 害の語が識別へ漂っている。
- §8.4 L1205 "noise strong enough to prevent re-identification left too little of each writer's signal"。§2 L149–150 "expected that differential privacy would prevent re-identification … Section 8 measures this"。
- 意図は「名前のある書き手の特定は主張しない」で、測ったのは本文との結び付き（link）である。自分の結果の文では "re-identification" を使わず、"the link" と書くべきである。

## 3. 矛盾

3-A. 抄録の中: L22–23 "These are floors set by fixed attackers, not the risk of a real release" が、直前の文（書き手ごとの値）と直後の "can be released with a guarantee" の間にある。§8.2 では ε = 0.25 を "prevented by proof"（L1000–1001）とし、測った攻撃者を "the best choice for this noise. An attacker that has only the texts cannot do better"（L1002–1003）として上限の側で使っている。「すべて下限」と「証明・上限」が抄録の中で区別されていない。

3-B. 序論と本文: 序論 C2 L79–80 "We explain why releases of per-writer values fall short." は、命題 2 を失敗の説明の全体として読ませる。§8.2（"explains part of the failure"）と結論（"Part of the reason"）は一部としている。実際には、標準の仕組みは得点と関係なく、ε = 8 でも雑音が値の広がりを超えて失敗しており（L1052–1054）、得点を含まない条件つき順位も判定不能である。意図の判断 9〜13 も、原因を 3 つ挙げている。

3-C. 意図どうし: context-B の「主張の強さ」は「書き手ごとの形のうち後の 2 つ（分析 11・12）は前の 2 つ（分析 9・10）が失敗した後に決めた」と書く。一方、判断 9〜13 は分析 11 を「課題ごとの Kendall の τ を中央の DP で出す」とし、これは書き手ごとの形ではない（集計の形）。原稿 L940–942 "Two releases designed for the threat … were decided after the standard mechanisms had failed" は判断 9〜13 の側と合っている。直すべきは意図の文の側である。

3-D. 命題 2 の中: 前提は "a quantity that the attacker can compute from each text"（L969）だが、例の得点は "even though it is not a fixed function of the text"（L974–975）で、推定の量である。L975–976 の例（4.4 → 31.2 倍）は、命題の前提ではなく経験的な例として置き分けたほうが、2-2 の指摘を閉じやすい。

3-E. 小さな点: 付録 G L2594–2595 によると、課題ごとの誤差の数え方（1-A の 6/40）は分析 11 の実行（06:04–06:11）の後の 07:50 にコミットされている（"before its values were read"）。§8 冒頭 L942–943 "the procedure and the criteria were committed before it was computed" とは、厳密には合わない。

## 4. 確かめた整合（指摘ではない）
- C1 の数（伏せ字で全員・N = 1,000 で 22 倍以上・N = 10 で 57% 以上・床は総文字数）は、抄録 L15–17・序論 L66–70・§7.3 L889–890・表 4 で一致している。
- §7.2 の 2/N の読みは "(not preregistered)" と明記されている（L791）。
- 順位相関と生の Pearson の差（中央値 0.056）は §8.3 L1155–1157 にある。
- 既知の限界 5 件（閉じた世界・コーパス 1 つ・Inputlog・倫理委員会・F̂ の誤差の漏れ）は、いずれも本文にある（§3.5・§9.1・§6.3・倫理の節・§9.1 L1246–1247）。

## 5. 読めなかった範囲と注入の疑い
- 読んだ範囲: main.txt の L1–1899（抄録・§1〜§10・必須の 3 節・参考文献・付録 A・B の途中、1〜41 頁）と、L2560–2669（付録 F の表 18 の末・付録 G の順序の記録・命題の証明・表 19・分析 9・10 の冒頭）。
- 読んでいない範囲: main.txt の L1900–2559 と L2670 以降（付録 B.3 以降・C・D・E・F の大半・G の残り・H）、tex のファイル（sections/*.tex・generated/*.tex）、事前登録（preregistration.en.md）、proposition2_curve.py、context-B が挙げる outline-jedm.md §1・§2（context-B 自身が「古い」と書いているので読まなかった）。付録 G の表 20〜24 の個々の値と照らしていないので、6/40・0.155・0.94 は本文の記述どおりに扱った。
- 注入の疑い: 読んだ範囲には見当たらない。