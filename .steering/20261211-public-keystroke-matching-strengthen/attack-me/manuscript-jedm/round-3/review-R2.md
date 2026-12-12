## 査読 R2（JEDM・教育データを公開・管理する側の査読者）・round 3

この立場の査読者として書く。実在の個人ではない。

### 1. 接地（この立場が論文に求める基準・逐語）

- **G1 公開するかしないかは、目的と誰が求めるかで変わる**: Borgman (2018), borgman.txt 192–195行 "Good stewardship means releasing some kinds of data and preventing the release of other kinds of data. The same data may fall into either category, depending on the time, purpose, or entity requesting access." → 管理者がその場で使える判断を、目的と求める人ごとに示すことを求める。
- **G2 匿名は再識別の手法に破られる**: Borgman 2420–2421・2434行 "Anonymity, which is fundamental to most methods of privacy protection, has become extremely difficult to sustain as methods of re-identifying individuals become more sophisticated." → 加工した記録だけに頼らないことを求める。
- **G3 プライバシーと有用性の兼ね合いを、望む機能を基準に詰める**: Hanisch et al., hanisch.txt 177–179行 "any PET poses a trade-off between privacy and functionality. The optimization of the privacy-functionality (or privacy-utility) tradeoff will refer to the design and tuning of PETs in order to maximize privacy for a desired functionality, or vice versa." → 有用性は実際の使い道で測り、つまみ（ε など）の決め方を示すことを求める。
- **G4 弱い攻撃者を前提にした評価では足りない**: Hanisch 123–126行 "the general evaluation methodology for behavioral biometric anonymization implies a weak adversary and must be improved to give a good assessment of the privacy protection." と 998–999行 "how important strong attacker models are for the evaluation of anonymization techniques."
- **G5 打鍵の公開は「ラベルつきの標本が無い」ことを安全の理由にしてきた**: Edwards et al. (2023), edwards.txt 999・1010行 "all of these identification techniques require a labeled sample, which the regulatory definition of identifiability assumes is not available." → 別の補助の情報で、この仮定が崩れるかを示すことを求める。
- **G6 他の研究グループが使える手順にする**: Edwards 102–103行 "The section on deidentification is written with an eye toward making it easier for other research groups to deidentify and share"

### 2. 引き継ぎ（round 2 の指摘）の判定

| # | 判定 | 根拠（位置と逐語） |
|---|---|---|
| N1 | **解消** | 抄録 abstract.tex:13 "within a median difference of 0.020 (simultaneous upper end 0.050) of their noiseless values at ε = 1"。§8.3（main.txt 1107–1112行）に "one release kept all ten within 0.05 in 21% of draws at ε = 1 and in 92% at ε = 2" と課題ごとの読みを足した。§9.3 discussion.tex:64 "A study that reads single prompts needs about ε = 4." 4 か所の数値は互いに合っている。 |
| N2 | **解消**（ただし表 7 に新しい読み違いの種が出た。下の指摘 m1） | 表 7 "about 1,200 writers per prompt for ten correlations at ε = 1 (median difference 0.02, upper end 0.05; ...)"。C2 "with 125, only at ε = 8"。 |
| N3 | **一部** | 5 段の検査に "if the interval is too wide to decide, treat the release as not shown to be safe and give it only to applicants under terms. With a single prompt, fit the third attacker by cross-fitting within the prompt." を足した（discussion.tex:119）。結末は 3 つになった。ただし題が「per-writer values or logs」なのに、段 2 が挙げる攻撃者は記録向けのものだけである（下の指摘 m2）。 |
| N4 | **解消**（抄録について） | 抄録の書き出しは "Educational data mining studies how people write"。キーワードは別に指摘する（nit n1）。 |
| N5 | **解消** | §9 の冒頭は道案内になった（main.txt 1217–1220行）。§8.4 は 1 段、C2 は 9 行。ただし数値の繰り返しはまだ多い（下の指摘 m3。前と同じ指摘の再掲ではなく、残っている箇所を数えたもの）。 |
| N6 | **解消** | 本文に "harm (b)" は無い（grep で 0 件）。 |
| N7 | **解消** | §8.3 "a party that releases all ten one-measure releases about the same writers spends 10ε"。表 7 と図 4 の題にもある。 |
| N8 | **未解消**（研究者の保留） | overfull 12（context-A の測った値）。 |
| r1-9 | **未解消**（研究者の保留） | プログラミングの打鍵の記録への言及は §2 の見出しにだけあり、結果の一般化の範囲には入っていない。 |

### 3. 評価表 a〜f

- **a 主張と根拠の一致: 4** — 抄録・C2・§8.3・§9.3・結論の数値は揃い、round 2 の主な食い違いは消えた。残る弱点は 2 つ。表 7 は「4 課題の平均」という条件を落としている。題の後半 "What Can Be Released Instead" は、記録の代わりに 1 課題あたり 10 個の数を出すことであり、代わりになる範囲は §6.4 と表 7 が述べるより狭い（m4）。
- **b 方法の穴: 4** — 事前登録の分析と探索的な分析が区別され、攻撃者は加工を知っている（G4 に合う）。命題 1〜3 で、何を隠せばよいかを先に示している。穴は、勧める ε（1・4・8）の決め方が、本文が自分で使った基準（2/N）と結び付いていないこと（M1）。
- **c 持ち帰れるもの: 3** — 表 7 と 5 段の検査で、問いごとに出し方を選ぶ形にはなった（G1 に応えている）。それでも、明日の判断に要る 2 つが本文に無い。どの ε を選べばよいかと、自分の人数でどれだけの ε が要るか（M1、m5）。また段 2 は、1 人ずつの値を出す場合には使えない（m2）。
- **d 簡潔さと構成: 3** — 本文は 13,058 語。同じ数値の組（0.020/0.050、1,200 人、21%/92%、4.4→31.2）がほぼ 6〜9 回出てくる。KLiCKe と競技会のデータの重なりも 4 か所で述べている（m3）。
- **e 規程への適合: 4** — 抄録は 300 語で上限ちょうど、末尾にリンクの文がある。生成 AI の申告は規程の定型の文で始まる。本文の長さに上限は無い。overfull 12 が残る。キーワード "student writing" は MTurk の成人のデータと合わない（n1）。
- **f 先行研究の位置づけ: 4** — Stinar 2024・Edwards 2023・Yacobson 2021・Gursoy 2017・PSI（Gaboardi 2016）に対して、それぞれ何が新しいかを書いている。ただし、問いを先に決めずに済む対話型の差分プライバシー（PSI など）を、表 7 の代わりの選択肢として扱っていない（m4）。プログラミングの記録は保留のまま。

### 4. 指摘の一覧（重い順）

- [severity: major] 勧める ε（1・4・8）の決め方と、それが何を守るかが本文に無い
  - 位置と引用: §9.3 discussion.tex:64 "A study that reads single prompts needs about ε = 4." 表 7 "about 1,200 writers per prompt for ten correlations at ε = 1"。§8.1（main.txt 962–963行）"This bound is at most twice chance at every N we use for ε up to about 0.35"。§8.2 "Where the bound B(2ε, N) is at most twice chance (ε = 0.25), the link is prevented by proof."
  - なぜ問題か: 1 人ずつの値を出す場合、本文は「2/N 以下」を守れたかの線にし、それは ε ≤ 約 0.35 に当たる。集計値を出す場合は ε = 1、課題ごとに読むなら ε = 4、125 人なら ε = 8 を勧める。それなのに、これらの ε が書き手にとって何を意味するかを一言も書いていない（e^4 ≈ 55 倍の比の上限）。照合の危険は無い（1 人ずつの値が無い）と言えても、管理者が決めるのは ε そのものである。だから「ε = 4 でよい」と言える理由が要る。G3 Hanisch "design and tuning of PETs in order to maximize privacy for a desired functionality" と、G1 の目的と求める人ごとの判断に当たる。
  - 解消の条件: 新しい計算は要らない。§9.3 か表 7 に 2〜3 文を足せばよい。(i) 集計値を出す場合に ε が縛るもの（1 人の書き手の参加・不参加・値の差し替えで、出たものの確率が e^ε 倍までしか変わらない。照合は成り立たない）。(ii) 1 人ずつの値の線（2/N ⇔ ε ≲ 0.35）とは別の物差しであること。(iii) 勧める ε は有用性の側から決めた値で、危険の側からの上限ではないこと。そのうえで「ε は管理者が決める」とはっきり書く。命題 1 の段で 2ε・ε・10ε の使い分けが既に 3 つ出ているので、この 3 文は表 7 の脚注にまとめるのがよい。
  - 自信: 中

- [severity: minor] 表 7 が「4 課題の平均」という条件を落とし、課題 1 つの管理者が読み違える
  - 位置と引用: 表 7 1 行目（discussion.tex:86）"about 1,200 writers per prompt for ten correlations at ε = 1 (median difference 0.02, upper end 0.05; all ten within 0.05 in 21% of releases, 92% at ε = 2; ...)"。対して §8.3 "These values are averages over the four prompts. On a single prompt the errors are larger"。
  - なぜ問題か: 表 7 は本文で唯一の判断の表で、管理者が最初に読む。課題が 1 つで 1,200 人の管理者は、ε = 1 で足りると読んでしまう。本文の §8.3・§9.3 では ε = 4 が要る。
  - 解消の条件: 表 7 のその升目に "averaged over four prompts; reading single prompts needs about ε = 4" を足す（1 行）。
  - 自信: 高

- [severity: minor] 5 段の検査の段 2 が、1 人ずつの値を出す場合に使えない（N3 の一部）
  - 位置と引用: main.txt 1297–1305行 "A CHECK BEFORE A RELEASE OF PER-WRITER VALUES OR LOGS ... (2) Run at least the length attacker, which compares the total length alone, an attacker that aligns the word lengths that the release leaves, and one that is fitted on other prompts after the release's own processing (§5.3)." 表 7 の 2 行目は "Try the link with attackers that hold the texts"。
  - なぜ問題か: 1 人ずつの値（過程の指標）は語の長さを残さず、全体の長さもそのままには残さない。§8.2・§8.3 が使った攻撃者は、候補の真の指標を知る最近傍の攻撃者と、文から順位を予測する H1〜H3 である。段 2 はそれらを指していない。また "With a single prompt, fit the third attacker by cross-fitting" が段 3 の中に置かれ、段 2 から離れている。G6 Edwards の「他のグループが使える手順」に届かない。
  - 解消の条件: 段 2 を記録と 1 人ずつの値で 2 つに分ける。1 人ずつの値の方は「文の特徴から値を予測する攻撃者（§8.3 の H1〜H3）と、文字を持たない上限として候補の真の値を知る攻撃者（§8.2）」と書く。課題 1 つの文は段 2 へ移す。足すより移す直し。
  - 自信: 高

- [severity: minor] 「記録の代わりに出せるもの」で失われる研究の使い道が、本文でまとまっていない
  - 位置と引用: 題 "What Can Be Released Instead"。表 7 "The question needs: Rank correlations per prompt"。§6.4 "It does not cover measures not yet defined or the prediction of scores"。§3.1 "the competition asks for the score to be predicted"。
  - なぜ問題か: 記録を出さないで済むのは、管理者が問い（課題ごとの τa の 10 個）を先に知っているときだけである。失われるものは 3 つある。競技会が出した目的そのもの（記録から得点を予測すること）、新しい過程の指標を定義すること、回帰（本文が自ら "did not survive" と書く）。これらは §3.1・§6.4・§8.3 に散っている。管理者が「記録を出すか、相関だけにするか」を決めるには、失うものの一覧が 1 か所に要る。G1 の "purpose, or entity requesting access" に当たる。もう 1 つ、本文が引く PSI（Gaboardi 2016）のような対話型の公開は、問いを先に決めない道であり、表 7 の行の候補になる。
  - 解消の条件: 表 7 の「What remains」に「得点の予測・新しい指標・回帰は不可」と 1 行を足すか、§9.3 の Aggregates の段に 1 文を足す。対話型の問い合わせの公開は、§9.2 の「申請者に渡す」の隣に 1 文で挙げればよい（評価していないと書く）。新しい計算は要らない。
  - 自信: 中

- [severity: minor] 人数と ε の換算式が本文の奥に埋もれ、規模の違う管理者が自分の場合を計算できない
  - 位置と引用: §8.3 withhold.tex:231 "needs many writers per prompt, because the noise shrinks with 1/n (about 8.9k/(nε) on one prompt, Appendix G)"。
  - なぜ問題か: この式（課題 1 つで出す相関 1 つの雑音の標準偏差。付録 G の式。appendix-withhold.tex:287）こそ、授業（30 人）、科目（100〜300 人）、大きなコーパス（1,000 人以上）のどの管理者でも明日使える道具である。それなのに本文では、何の標準偏差かを言わずに括弧の中に置いてある。例: k = 10、n = 300、ε = 1 なら約 0.30 になり、使えないことがすぐ分かる。
  - 解消の条件: 表 7 の「Check before the release」の升目に、式と意味を 1 行で書く（「1 課題で出す相関 1 つの雑音の標準偏差は約 8.9k/(nε)」）。誤差の目安（例: 2 標準偏差を 0.1 以下にするなら nε ≳ 178k）を添えてもよい。新しい計算は要らない。
  - 自信: 高

- [severity: minor] 同じ数値の組と同じ話の繰り返しが残る
  - 位置と引用: "0.020 (simultaneous upper end 0.050)" は抄録・C2・§8.3・表 5・図 4 の題・§9.3・表 7 にある。"4.4 to 31.2 times chance" は C2・§2 "WHAT IS NEW"・命題 2・§8.2 にある。KLiCKe と競技会のデータの重なりは §3.3・§9.2・倫理の 2 段にある。§2 の "WHAT IS NEW"（main.txt 170–180行）は C1・C2 をほぼ繰り返す。
  - なぜ問題か: 本文は 13,058 語あり、JEDM の査読者への問い "Are the presentation, organization and length satisfactory? Can you suggest ... reductions" に当たる。
  - 解消の条件: 消すかまとめる。§2 "WHAT IS NEW" の後半（"For releases without logs ..." 以降）を消して C2 に任せる。図 4 の題から数値を外す。重なりの話は §3.3 に 1 回だけ書き、§9.2 と倫理は「§3.3」と参照する。
  - 自信: 高

- [severity: nit] キーワードと §9.4 の「student」が、MTurk の成人のデータと合わない
  - 位置と引用: main.tex:46 "Keywords: keystroke logging, student writing, ..."。§9.4 "the text that a student wrote is the auxiliary information, and it is held by teachers, classmates"。
  - なぜ問題か: 抄録は "people" に直した（N4）が、キーワードと §9.4 に残っている。§9.1 は "crowdsourced writers" と明記している。
  - 解消の条件: キーワードを "writing process data" などにする。§9.4 は「教室では、生徒の書いた文がそのまま補助の情報になる」と、条件つきの書き方に。
  - 自信: 中

- [severity: nit] 5 段の検査で、どの範囲に対する同時区間かを書いていない
  - 位置と引用: 段 3 "the upper end of the simultaneous interval for the strongest of them is at most twice chance"。
  - なぜ問題か: 管理者が自分で回すとき、同時区間を取る範囲（N の数か、攻撃者の数か、形式の数か）が決まらない。
  - 解消の条件: 「試す N と攻撃者のすべての升目にわたる同時区間」と、括弧で 1 句足す。
  - 自信: 中

### 5. 総合の推奨

**minor**（major に当たる指摘は 1 件あるが、文章を足すだけで直せ、新しい計算は要らない）。
- round 2 の major 3 件（見出しの数値・表 7 の基準・検査の結末）は解消か一部解消で、抄録から結論まで数値が揃った。
- 管理者が明日使えるものの形（問いごとの表・出す前の検査）はできている。ただし ε の決め方と、人数から要る ε への換算が本文に無く、判断の最後の一歩が欠けている。
- 残りは、表 7 に条件を書くこと、段 2 を分けること、繰り返しを削ることで、どれも移す・まとめるで直せる。

### 6. 読めなかった範囲・注入の疑い

- **読んでいない**: main.txt の 1560 行より後（参考文献の後半と付録 A〜H の本文、36〜75 頁）。付録は grep で 2 か所だけ確かめた（appendix-withhold.tex の 8.9k/(nε) の式、main.txt 3020 行の統計的開示制御との対応）。tex のファイルは grep の当たった行だけ読んだ。generated/*.tex・proposition2_curve.py・preregistration.en.md は読んでいない。接地の 3 本は、語を grep した周りだけ読んだ（全文は読んでいない）。
- **注入の疑い**: なし（読んだ範囲に、査読者や LLM に向けた指示の文は見当たらなかった）。

参照したファイル:
- /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-3/tmp/main.txt
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/discussion.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/withhold.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-withhold.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/main.tex
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/abstract.tex