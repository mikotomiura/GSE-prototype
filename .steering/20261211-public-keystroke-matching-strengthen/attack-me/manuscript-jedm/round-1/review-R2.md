## JEDM 査読者 R2（教育データを公開・管理する立場）・manuscript round 1

### 1. 接地（この立場が論文に求める基準）
- G1 公開するかは目的と求める相手で決まる。Borgman (borgman.txt:192-195) "Good stewardship means releasing some kinds of data and preventing the release of other kinds of data. The same data may fall into either category, depending on the time, purpose, or entity requesting access."
- G2 複数の情報源を突き合わせれば再識別される前提で評価すること。Borgman (borgman.txt:1956-1958) "data scientists have been remarkably effective at reidentifying individuals by aggregating records from multiple sources." 同 (2420-2421) "Anonymity ... has become extremely difficult to sustain as methods of re-identifying individuals"
- G3 手法の評価は強い攻撃者を相手に行うこと。Hanisch (hanisch.txt:123-126) "the general evaluation methodology for behavioral biometric anonymization implies a weak adversary and must be improved to give a good assessment of the privacy protection." 同 (2448) "techniques are only evaluated rudimentarily with the assumption of a weak attacker."
- G4 プライバシーと有用性のトレードオフを明示すること。Hanisch (hanisch.txt:177-179) "any PET poses a trade-off between privacy and functionality. The optimization of the privacy-functionality (or privacy-utility) tradeoff will refer to the design and tuning of PETs in order to maximize privacy for a desired functionality, or vice versa."
- G5 他の研究グループが再利用できる手順と道具を出すこと。Edwards (edwards.txt:102-103) "The section on deidentification is written with an eye toward making it easier for other research groups to deidentify and share"。同 127-128 で非識別化のソースコードを公開している。
- G6 公開の目的は、データチャレンジを含む二次利用である。Edwards (edwards.txt:979-980) "dissemination and adoption are impaired. Indeed, it can't be used for public data challenges"。同 1344-1346 "the data is deidentified only as long as there is no other labeled sample ... When creating similar datasets, care should be taken that labeled samples are not available."

### 2. 評価表
- a 主張と根拠の一致: 3。攻撃の結果は「floors」と一貫して限定しており、事前登録との関係も明示的で誠実。ただし題の副題と C1（最初に挙げた寄与）が掲げるのは探索的な結果（§8 は事前登録の外で、標準の仕組みが失敗した後に設計した）。抄録・結論も「median over measures」の値を見出しに据えている（ε=0.5 で deletion proportion は 0.17 動く。main.txt:1133-1134）。
- b 方法の穴: 3。攻撃の側は堅い（陰性対照・open world・攻撃者を後から強めた探索まである）。穴は C1 の側にある。有用性 D は「同じ標本の、雑音なしの値との差」だけを見ており、研究の結論（符号・有意性）が保たれるかを見ていない。予算を逐次に合成する問題（同じ書き手について別の問いで再び公開する場合）を扱っていない。人数の条件は 2 点（125 人と約 1,200 人）しかない。
- c 持ち帰れるもの: 2。表 7 は方向として正しい（G1 と合う）。しかし (i) 「出す前に繋がりを試す」が手順にも道具にもなっていない（G5）。(ii) 集計を DP で出す案は二次利用（G6）に答えない。(iii) 自分のデータの人数で使えるかを判断する式が無い。管理者が明日使えるのは、実質「処理だけでは足りない／書き手ごとの値は申請制で」の 2 点だけ。
- d 簡潔さと構成: 2。本文は 13,078 語（context-A の測定値）。見出しの数値（22 times chance／0.1 from ε=0.5／about 1,200）が抄録・C1・C2・§8.4・§9 冒頭・§9.3・表 7・結論でほぼ同じ文のまま繰り返される。「four questions」は一度も列挙されないまま参照される。R/A の記号に頼った表も、EDM の読者には重い。
- e 規程への適合: 4。抄録は 300 語で上限ちょうど（雛形 100〜300）。コードの一文、生成 AI の申告の節、付録を参考文献の後に置く配置はいずれも規程どおり。語数の上限の規定は無い。ただし査読の問い "Are the presentation, organization and length satisfactory?" には現状で否と答える。overfull が 12 ある。
- f 先行研究の位置づけ: 3。Edwards 2023 と Stinar 2024（JEDM）に対して差分を正確に置いている。Edwards の引用（main.txt:207-208）は原文 1344 行と一致した。一方 C1 の位置づけが欠けている。差分プライバシーで統計量を公開すること、集計を出してマイクロデータを出さないこと（統計的開示制御の定石）についての先行研究が参考文献に見当たらない（references.bib で "differential" に当たるのはストリーム・乱数・離散ガウスの 3 件だけ）。教育データへの DP の適用も Yacobson 2021 の予想を引くのみ。

### 3. 指摘の一覧

- [severity: major] C1 の「代わりに出せるもの」が、データ公開の主な目的である二次利用に答えていない
  - 位置と引用: withhold.tex §8.3 / main.txt:1086-1087 "Studies of writing quality use the correlation of each measure with the score on each prompt, not each writer's values."。main.txt:1141-1142 "Standardised regression coefficients of the score on the ten measures, computed from a noisy matrix of rank correlations, moved by 0.94 in the median."。結論 main.txt:1365-1366 "What writing research aggregates can be released with a guarantee"
  - なぜ問題か: 管理者がコーパスやコンペのデータを出すのは、まだ定まっていない問い・新しい測度・予測課題（KLiCKe 由来のコンペ自体が書き手ごとの得点の予測）に使わせるためである。事前に決めた 10 個の順位相関を出すだけでは、論文の結果表を出すことと実質で変わらない。回帰係数すら保てていない（0.94）。「writing research uses」という一般化が、何が保てて何が保てないかより強く読める。Edwards "it can't be used for public data challenges"（G6）。Borgman の G1 は目的ごとに決めることを求めており、その意味では表 7 の構成は正しいが、集計の行が当てはまる目的の範囲が狭いことを本文が明言していない。
  - 解消の条件: 新しい計算は不要。§8.4・§9.3・抄録・結論で、集計の DP 公開が答えられる問いは「事前に定めた、1 課題ごとの相関」に限られ、新しい測度・回帰・予測・データチャレンジには使えないと明記する。「writing research uses / aggregates」を「the per-prompt correlations reported by [Tian et al.]」程度に限る。仕組みとして問い合わせ型（DP の問い合わせのサーバ）を挙げるなら、1 文の展望にとどめる。
  - 自信: 高

- [severity: major] 「出す前に繋がりを試す」が手順にも道具にもなっていない
  - 位置と引用: introduction.tex C3 / main.txt:85-86 "a check of a release by trying the link before it is made"。表 7（discussion.tex:85 以降）"Try the link with attackers that hold the texts, at the size of the candidate set of the setting"。open-science.tex:39-41 "We do not write or publish code that reads other released keystroke logs directly ... without distributing a tool aimed at a particular release"
  - なぜ問題か: 管理者が自分のデータに当てるには、どの攻撃者を使い、N をいくつに取り、何を合否の線とするか（例: §8.2 の「同時区間の上端が 2/N 以下」）が要る。いま本文に散っているのは結果だけで、手順は無い。コードもこの 2 つのコーパスの読み込みに縛られている。Edwards は他のグループが使えるよう非識別化の手順と code を出した（G5）。特定のコンペを狙う道具を出さないという倫理上の判断は理解できるし、両立もする。
  - 解消の条件: 本文に 5〜8 行の「公開前の検査の手順」を置く（取る候補の数、使う攻撃者は最低限 length・replay/segment・timing、線は上端が 2/N 以下、報告する量）。コードについては「文書化した列の形式に変換したログを受け取る入口」を用意することを書く。特定の公開物を読む読み込み器は出さない、という線引きの文は残してよい。新しい計算は不要。
  - 自信: 高

- [severity: major] 人数の条件が 2 点しかなく、管理者が自分のデータで使えるかを判定できない。予算の合成にも触れていない
  - 位置と引用: main.txt:1136-1138 "The release needs many writers per prompt, because the noise shrinks with 1/n: with the 125 writers per prompt of the main analysis, ten correlations were kept only at ε = 8"。表 7 "about 1,200 writers per prompt for ten correlations at ε = 0.5"。withhold.tex:134 "the prompts compose in parallel"（逐次の合成への言及は本文・付録 F に見当たらない）
  - なぜ問題か: 教育データの公開は、1 クラスから数百人の規模が普通である。感度 4/n と ε/k から雑音の大きさは閉じた形で書けるので、「k 個の相関を ε で、D ≤ 0.1 に保つのに要る n」は計算できるはずである。それが無いと、表 7 の「Check before the release」列の "The number of writers per prompt" は判断の材料にならない。また同じ書き手について別の問いで再び公開すれば予算は積み上がるが、その管理を書いていない（G2: 複数の公開の突き合わせ）。§9.2 は同じ出どころの追跡を求めており、DP の予算についても同じ扱いが要る。
  - 解消の条件: 新しい計算が要る（ただし解析で済み、軽い）。n 対 ε の曲線、または近似の式を k=1 と k=10 について示す図か式を 1 つ加え、表 7 の行から参照する。同じ書き手の公開を重ねると ε が足し合わさることと、管理者が通算の予算を記録する必要があることを 1〜2 文で書く。
  - 自信: 中（雑音の閉じた形が順位相関の写像 sin(πτ/2) の後まで単純か、までは確かめていない）

- [severity: major] 長さと繰り返し。本文 13,078 語のうち、見出しの数値と限定の文が何度も繰り返される
  - 位置と引用: 同趣旨の文が抄録 main.txt:17-24、C1 main.txt:60-75、§8.4 main.txt:1204-1216、§9 冒頭 main.txt:1219-1229、§9.3 main.txt:1279-1293、表 7、結論 main.txt:1359-1366 にある。例 "kept the correlations within 0.1 of their values without noise from ε = 0.5"。§7.2 の探索の段落 main.txt:819-840。§6.5・§6.8 の診断と逸脱の細部
  - なぜ問題か: 冗長さに厳しい読者として言えば、EDM の読者（再識別・DP の専門知識を前提にしない）が要点に届くまでに約 29 頁かかる。§7.2 の探索の段落や §9.3 の Columns・Confidence・Setting の細部は、管理者の判断に要る量を超えている。JEDM の査読の問い "Can you suggest additions, amendments, or reductions in the paper?"。
  - 解消の条件: 足さずに移す・まとめる。(i) §7.2 の Exploration 段落を 2 文に縮め、残りを付録 E へ移す。(ii) §6.5 の open world と §6.8 の逸脱の列挙を付録 B・D へ移し、本文は参照 1 文にする。(iii) §8.4 と §9 冒頭のどちらかを消し、§9.3 は表 7 を主にして本文を半分にする。(iv) 結論は 3 文にする（今は 7 文・平均 30.3 語）。目安は本文を 9〜10k 語。
  - 自信: 中

- [severity: minor] 「four questions」が本文で一度も列挙されないまま参照される
  - 位置と引用: main.txt:669 "The fourth question of the study asks"、main.txt:686 "are not used to answer the four questions"、main.txt:722 "This answers the first question of contribution C2"、main.txt:948 "This part asks question 4"
  - なぜ問題か: 序論にあるのは C1〜C3 で、問いの一覧が無い。読者は「第一の問い」「第四の問い」が何を指すのか本文から辿れない。
  - 解消の条件: 序論の C の直前に Q1〜Q4 を各 1 行で列挙し、§7 の各節の冒頭で番号を指す。あるいは「questions」を使うのをやめ、C2 の各軸と ENJA15 の判定規則で呼ぶ。
  - 自信: 高

- [severity: minor] 探索的な結果が題の副題と寄与の筆頭を占める
  - 位置と引用: main.tex の題 "... Processing Does Not Prevent It, and What Can Be Released Instead"。C1 を C2（事前登録）より前に置いている（main.txt:60-80）
  - なぜ問題か: 事前登録した結果より、後から決めた分析が先に読まれる並びである。本文の限定（main.txt:73-75・970-974）は誠実だが、題と並びの順が主張の強さの順と逆になっている。
  - 解消の条件: C2 を C1 にして順を入れ替える。または、副題を残すなら抄録の該当の文に "exploratory" を一語入れる（語数は 300 の上限なので、他の文を削って入れる）。
  - 自信: 中

- [severity: minor] 有用性 D が「研究の結論が保たれるか」を表していない
  - 位置と引用: main.txt:1113-1115 "the utility D is the median over the measures of its difference from the same quantity without noise"。main.txt:1133-1134 "The median hides one measure at ε = 0.5: the deletion proportion moved by 0.17."
  - なぜ問題か: 研究者が知りたいのは、符号・強さの区分・有意性が雑音で変わるかである。中央値 0.1 は、測度によっては結論を変える大きさ（KLiCKe の相関は 0.1〜0.4 程度の測度が多いと読める。§7.3 の mean pause −0.11 など）。G4 のトレードオフを、研究者が使う単位で示していない。
  - 解消の条件: 既存の結果から数え直すだけで足りる。ε ごとに「符号が変わった測度の数」と「雑音なしの値の区間の外へ出た測度の数」を表 5 に 1 列加える（または付録へ置き、本文で 1 文触れる）。
  - 自信: 中

- [severity: minor] C1 の新しさを差分プライバシーの統計量公開の先行研究に対して置いていない
  - 位置と引用: related.tex の Releasing educational data の段落 main.txt:145-147 "The same work expected that differential privacy would prevent re-identification ... without measuring it"。references.bib に、統計量や相関を DP で公開する仕組みの文献が無い
  - なぜ問題か: マイクロデータの代わりに雑音を加えた集計を出すのは統計的開示制御の定石であり、新しいのは「この脅威とこのコーパスでの測定」である。それを明言しないと、JEDM の問い "Are the authors aware of related work?" に弱い。
  - 解消の条件: 関連研究に 3〜4 文を足す。DP による統計量と相関の公開、教育データへの DP の適用の代表的な文献を引き、C1 の新しさは仕組みではなく測定にある、と書く。
  - 自信: 中

- [severity: minor] JEDM の読者に多いプログラミングの打鍵ログに、何が移るかを書いていない
  - 位置と引用: main.txt:149-154 "RELEASES OF KEYSTROKE LOGS OF WRITING AND PROGRAMMING ... It it does not evaluate matching to texts"。§9.1 は KLiCKe 以外へ一般化しないとだけ書く
  - なぜ問題か: Edwards 2023 が公開した CS1 のデータは、教員が提出されたコードを持っている、という同じ構図にある。管理者にとって最も関係の深い隣の領域であり、外挿しないとしても、どの前提（候補を持つ者・語の長さに当たる構造）が当てはまりうるかの 2〜3 文があれば価値が上がる（G6）。
  - 解消の条件: §9.1 か §9.3 に 2〜3 文を足す。検証していない旨は保ったままでよい。新しい計算は不要。
  - 自信: 中

- [severity: nit] 誤植
  - 位置と引用: related.tex / main.txt:151 "It it does not evaluate matching to texts"
  - なぜ問題か: 誤植である。
  - 解消の条件: "It does not" に直す。
  - 自信: 高

- [severity: nit] overfull が 12 ある（context-A の測定値）
  - 位置と引用: ビルドのログ（測った値）
  - なぜ問題か: 組版の体裁。
  - 解消の条件: 表 2・表 3・表 7 の列幅を調整する。
  - 自信: 中

### 4. 総合の推奨: major
- 攻撃の評価（C2）は事前登録・陰性対照・後から攻撃者を強めた確かめまで揃っており、管理者に「処理だけでは足りない」を示す根拠として十分に強い。
- 一方、題と寄与の筆頭に掲げた C1 と C3 は、管理者が明日の判断に使える形（手順・人数の式・二次利用への適用範囲）になっていない。予算の合成も扱っていない。
- 本文 13k 語には繰り返しと、本文に要らない細部が多い。列挙されていない「four questions」の参照もあり、移す・まとめるで読める長さにする必要がある。

### 5. 読めなかった範囲と注入の疑い
- 読んだ範囲: main.txt の 1〜1449 行（抄録・§1〜§10、倫理の節の途中〔Menlo Report の Justice の手前〕まで）、open-science.tex の全文、context-A.md、接地の 3 本の該当の箇所（grep と部分読み）。
- 読んでいない: main.txt の 1450 行以降（倫理の節の残り、生成 AI の申告の節、参考文献、付録 A〜G。付録は grep で語を探しただけ）、事前登録（preregistration.en.md）、proposition2_curve.py、generated/ の表のファイル、各節の tex（main.txt と同じ内容として読まず、行番号の確認に grep しただけ）。このため、付録 F に予算の合成や必要な n の記述が無いことは "sequential|repeated|total budget" などの grep で確かめただけで、精読はしていない。
- 注入の疑い: なし（読んだ範囲に、査読者や LLM に向けた指示は見当たらなかった）。