## 1. 接地（この立場が論文に求める基準）

G1（不完全な補助情報に耐えるか）。Narayanan & Shmatikov（narayanan.txt 84–87 行）: "our algorithm is robust. It works even if the published records have been perturbed, if only a subset of the original dataset has been published, and if there are mistakes in the adversary's background knowledge."
→ 攻撃者が補助情報を正確に持つ前提だけで評価せず、補助情報の誤りや一部だけの公開に対しても測ること。

G2（照合の確信を測るか）。Narayanan & Shmatikov（275–277 行）: "the matching criterion requires that the top score be significantly above the second-best score. This measures how much the identified record "stands out" from other candidate records."
→ 平均の正答率だけでなく、個々の照合がどれだけ確かかを示すこと。

G3（保護は加工前のデータを基準に、どの攻撃者に対しても）。Stadler et al.（stadler.txt 289–297 行）: "A high privacy gain indicates that publishing S in place of R substantially reduces the privacy risk modelled by adversary A" / "A good anonymisation mechanism should result in a high privacy gain for all records in the population and under any potential privacy adversary."
→ 加工の効果は加工前のデータとの差で測ること。「防いだ」と言えるのは、すべての記録とすべての攻撃者について成り立つときだけ。

G4（最悪の場合を見るか）。Stadler et al.（313–319 行）: "While individuals that are representative of a large majority of the population are often protected from privacy attacks, outliers or members of minorities largely remain vulnerable. Our framework allows to assess privacy risks both at an aggregate population-level and on a per-record basis."
→ 集団の平均だけでなく、記録ごとの結果を報告すること。

G5（一致と再識別を混同しないか）。Rocher et al.（rocher.txt 110 行・114–116 行）: "matching does not equal re-identification" / "Our paper shows how the likelihood of a specific individual to have been correctly re-identified can be estimated with high accuracy even when the anonymized dataset is heavily incomplete."
→ 閉じた世界の正答率と、開いた世界で一つの照合が正しい見込みは別物として扱い、後者を推定すること。

## 2. 評価表 a〜f

- **a 主張と根拠の一致: 3**
  - 題・抄録・結論は "Processing Does Not Prevent It" と判定の形で言い切っている。一方 §6 は "No pass or fail criterion is set" と書く。§8 には 2/N という判定の基準があるが、§7 には当てていない。
  - 抄録の "kept the correlations ... within 0.1" は、元の相関が 0.07 しかない測度で 0.17 動いた事実（§8.3）を中央値に隠している。
  - 床（floor）である、受け身の攻撃者である、と限定する文はよく書かれている。

- **b 方法の穴: 3**
  - 閉じた世界・事前に固定した攻撃者・加工前の基準と、方法の骨組みは丁寧である。
  - 穴は 3 つ。
    - 命題 1 の「どの攻撃者でも」は、おとりが同じ公開物に入っている場合（脅威モデル上そうなる）の同時照合を扱っていない。
    - 開いた世界の指標は、すべての照合を合算した AUC だけである。
    - 記録ごとの最悪の場合が本文の主要な量になっていない。

- **c 持ち帰れるもの: 4**
  - 「本文を持つ者が補助情報になる」という見方、総文字数が床を決めるという点、命題 2（本文から推定できる値は本文を指す）、表 7 の公開の選び方は、EDM の公開実務にそのまま使える。

- **d 簡潔さと構成: 2**
  - 本文は 13,078 語で、3 つの研究（加工した記録・日本語の記録・記録を出さない出し方）が並ぶ。§8 は 2,213 語と密である。
  - R0〜R7・A0〜A4 の記号が表の主語で、EDM の読者には重い。C1 は探索的な分析なのに、寄与の筆頭に置かれている。

- **e 規程への適合: 4**
  - 抄録は 300 語で、上限（100〜300）の端にある。生成 AI の申告の節があり、コードの文が抄録の末尾にある。本文の長さに規定はない。
  - 減点は 2 点。抄録が上限の 300 語ちょうどであること、そして題が判定を言い切っていること（JEDM の問い "Does the title ... clearly and sufficiently reflect its contents?" に照らすと、2.2% の形式があることと合わない）。

- **f 先行研究の位置づけ: 4**
  - Narayanan、Rocher、Stadler、Hanisch、Powar、Stinar、Edwards、Yacobson を適切に配置している。
  - 差分プライバシーそのものの基礎の文献と、ランク相関を差分プライバシーで公開する先行例への言及が見当たらない（references.bib の題を見た範囲）。

## 3. 指摘の一覧（重い順）

**[severity: major] 命題 1 の「どの攻撃者でも」は、おとりが同じ公開物の中の書き手である場合の同時照合で破れうる**
- 位置と引用: main.txt 982–995 行（§8.1）「A release that is ε-differentially private at the level of the writer meets the condition, whatever the attacker knows about the candidates.」。appendix-withhold.tex 24–27 行「A writer-level ε-differentially private release has p(v | ℓ) ≤ e^ε p(v | ℓ′) for any two logs」。§8.2（1027–1028 行）「Where the bound is at most twice chance, the link is prevented by proof.」
- なぜ問題か:
  - 証明は、標的の書き手の公開値 v_i だけを見る攻撃者についての議論である。
  - 脅威モデルでは、おとりは同じ問いに答えた他の書き手（§6.1）で、その書き手の値も同じ公開物に出ている。全員の公開値を見て割り当てを同時に推す攻撃者にとって、「t が i の本文」と「t′ が i の本文」の 2 仮説は、2 人分の記録の入れ替えになる。尤度比の上限は e^{2ε} まで緩む。
  - 本文は「each log on its own」を照合の制約として挙げている（§3.5）。しかし命題は「every attacker」と言っている。
  - 接地 G3: "under any potential privacy adversary"。
- 解消の条件: 命題 1 を「標的の公開値だけを使う攻撃者」に限るか、おとりが同じ公開物にいる場合の上限 e^{2ε}/(e^{2ε}+N−1) を併記する。§8.2 の「by proof」の判定（P）を、それに合わせて再計算する。新しい照合の計算は要らない（上限の式の差し替えだけ）。
- 自信: 中

**[severity: major] 有用性の基準 0.1 が、守る相手の量そのもの（相関 0.03〜0.43）に比べて緩い。抄録は中央値でそれを隠している**
- 位置と引用:
  - 抄録（main.txt 18–19 行）「kept the correlations, in the median over measures, within 0.1 of their values without noise from ε = 0.5」
  - §8.3（1133–1135 行）「The median hides one measure at ε = 0.5: the deletion proportion moved by 0.17.」
  - utility-score.tex 8–10 行: 加工前の相関は削除の割合 0.07、挿入の割合 0.07、平均の休止 −0.11。
- なぜ問題か:
  - 元の相関が 0.07 の測度で 0.1 以内なら「保った」とする基準では、符号が反転しても「kept」になる。ε=0.5 では、削除の割合が自分の値の 2 倍以上動いている。
  - EDM の読者が持ち帰るのは「ε=0.5 で使える」という一句であり、根拠より強い。
  - §7.3 は、相関が 0.1 を超えて動いた測度を「a measure can change sign or strength」として欠点に数えている。同じ 0.1 を §8 では「保った」側の基準に使っており、扱いが揃っていない。
- 解消の条件:
  - 抄録・C1・結論の主張を「every correlation within 0.05 from ε = 1」（C1 に既にある）に置き換える。
  - 中央値の基準は表 5 にとどめる。
  - 符号の一致を条件に加えた基準での判定を 1 行添える。これは既存の値から再集計できる。
- 自信: 高

**[severity: major] 題と結論の判定（「防げない」）に、§7 で判定の基準が当てられていない。2.2% の床は総文字数だけで決まっている**
- 位置と引用:
  - 題「Processing Does Not Prevent It」
  - §6（531–532 行）「No pass or fail criterion is set」
  - §7.3（919–920 行）「The floor on the forms that compute measures was thus 2.2%, 22 times 1/N, reached by the total length alone」
  - §8.2（1034 行）「The link counts as prevented when the upper end of the simultaneous interval ... is at most twice chance (2/N).」
- なぜ問題か:
  - 加工前の 100% から R7(0.5) の 2.2% への低下は、Stadler の意味での保護の利得（privacy gain）がほぼ最大であることを意味する（接地 G3: 加工前を基準に測る）。
  - それでも「防げない」と言えるのは、総文字数という、どの書き手ごとの公開にも残る量が 22 倍を与えるからである。この論理は §8 の 2/N 基準と命題 2 でつながるはずだが、§7 は基準を持たないまま判定を下している。
  - 読者には「加工が効かない」と「総文字数は消せない」の区別がつかない。
- 解消の条件:
  - §8 と同じ 2/N 基準（同時区間の上端）を §7 の主表にも、事前登録の外の判定として明示して当てる。
  - 題・抄録で「防げない理由は、測度を計算できる形式すべてに総文字数が残ること」と一句で言う。
  - 題を判定ではなく問いの形にする、という代案もある。
  - 新しい計算は要らない（既存の区間に当てるだけ）。
- 自信: 高

**[severity: major] 記録ごとの最悪の場合と、開いた世界での照合の正しさが、本文の主要な量になっていない**
- 位置と引用:
  - §3.5（271–273 行）「the accuracy is an average that can understate the risk for the writers matched most easily」
  - §6.5（662–663 行）「This is an area under the curve ... it is not a rate of false matches」
  - §9.3（1347–1348 行）「the few matches on segment values coarsened to two and on the half suppression concentrated on a few writers, matched in every draw (exploratory)」
- なぜ問題か:
  - 境界の形式（R7(0.5)、R4(8)）について「平均は低い」と読ませている。しかし実際には、少数の書き手が毎回照合されている。これは接地 G4（"outliers ... largely remain vulnerable"）が警告する形そのものである。
  - 開いた世界の指標は合算の AUC だけで、本文自身が「within each log」の判断より弱いと認めている。接地 G5（一つの照合が正しい見込みを推定せよ）と G2（top と second の差）に照らすと、余白の分析（探索的）こそが実際のリスクの量であり、付録にしかないのは逆である。
- 解消の条件:
  - 主表 4 に、書き手ごとの正答率の上位（たとえば 90 パーセンタイル、または毎回照合される書き手の割合）の列を 1 つ加える。付録 E の値の移設で足りる。
  - 余白で閾値を置いたときの、開いた世界での照合の精度（真の本文を抜いた候補集合での誤照合率）を、境界の形式について示す。これは既存の 2 種のコストから計算できる。
- 自信: 中

**[severity: minor] 補助情報が正確であるという前提を、攻撃者に有利な側としてしか述べていない**
- 位置と引用: §4.1（318–319 行）「The final draft rebuilt from the unprocessed log then matches the distributed text for 97.0% of the writers.」。§3.5 の有利・不利の列挙には、本文の版が違う場合が入っていない。
- なぜ問題か: 教室や採点者が持つ本文は、提出版・清書版・採点用の写しなど、公開物の最終稿とずれうる。接地 G1 は、補助情報の誤りに耐えるかを攻撃の評価の要件とする。一致型の照合は、正確な本文に過敏かもしれない。
- 解消の条件: §3.5 に「保持者の本文が最終稿と異なる場合は未検討」と 1 文足す。あるいは、本文に軽い摂動（語の挿入・削除を数 %）を入れた N=1,000 の頑健性の計算を付録に置く（新しい計算）。
- 自信: 中

**[severity: minor] 条件つき順位の「prevented by measurement」という語が、本文自身の命題 3 の注意と食い違う**
- 位置と引用: 表 6「M, prevented by measurement」。§8.3（1190–1191 行）「Among 10 candidates, the strongest attacker matched at 1.31 times chance, prevented by measurement.」。命題 3（1010–1011 行）「a release built for it is judged by the attackers tried, without a guarantee」
- なぜ問題か:
  - 発行者自身の F̂ を与えた「worst case」の攻撃者（1.52 倍）が線形の攻撃者より弱い。これは、試した攻撃者の力が足りない兆候でもある。
  - 本文の依存は残っている（距離相関 0.10、片方の組で有意）。
  - Hanisch の弱い攻撃者の警告（§2 で引用）に照らすと、「防いだ」は強すぎる。
- 解消の条件: 判定の語を「not detected by the attackers tried」に改め、「worst case」の呼称をやめる（最強ではなかったため）。
- 自信: 中

**[severity: minor] 「one measure」の ε は単独の公開としての値であり、10 個を並べた公開の合計ではない**
- 位置と引用: §8.4（1205–1206 行）「and from ε = 0.25 for one measure」
- なぜ問題か: 読者は「10 測度をそれぞれ ε=0.25 で出せる」と読みかねない。10 個を同じ書き手について出せば、合成で 2.5 になる。
- 解消の条件: 「ただし 1 つの測度だけを公開する場合」と明記する。
- 自信: 高

**[severity: minor] 寄与の順序と探索の地位**
- 位置と引用: §1 の C1（60–75 行。探索的、標準の 2 つの機構が失敗した後に決めた 2 設計）が寄与の筆頭にある。抄録では事前登録の結果の後に置かれ、「with a guarantee」で締めくくられている。
- なぜ問題か: 差分プライバシーの保証は探索とは無関係に成り立つが、有用性の判定（0.1、中央値）は、失敗の後に選んだ量の上で下されている。分かれ道の多い分析の結果を最も強い語で売っている。
- 解消の条件: C1 と C2 の順を入れ替えるか、C1 の見出しに「exploratory」を入れる。
- 自信: 中

**[severity: minor] 本文の量と記号**
- 位置と引用: 表 4 の行見出しが「R3-t(1,000)」「R4(2)」、攻撃者が「A1′」などの記号である。§8 は 2,213 語。
- なぜ問題か: 想定読者（EDM の研究者）にとって表 2・表 3 との往復が要る。JEDM の問い "Are the presentation, organization and length satisfactory?"
- 解消の条件: 主表の行見出しを形式の名前にする（記号は括弧へ）。§7.4 の窓と §7.5 の日本語の記録は結論を変えないので、要点の 1 段落を残して付録へ移す。
- 自信: 中

**[severity: nit] 表 4 の長さの攻撃者が R7(0.5) で 2.2%、R0 で 1.8%**
- 位置と引用: 表 4(a)「R7(0.5) 2.2」と「R0 1.8」
- なぜ問題か: 押下を半分落とした推定のほうが、正確な長さより当たっている。区間の幅（N=1,000 は 5 回の抽出）で説明できるかもしれないが、本文に説明がない。しかも床の「22 倍」はこの値である。
- 解消の条件: 1 文の説明、または全 4,992 人での値を添える。
- 自信: 低

**[severity: nit] 誤植**
- 位置と引用: main.txt 151 行「It it does not evaluate matching to texts」
- 解消の条件: 「It does not」に直す。
- 自信: 高

## 4. 総合の推奨: major

- 評価は事前登録・加工前の基準・床の限定と誠実である。テキストを持つ者を補助情報とする見方は、EDM の公開実務に持ち帰れる。
- ただし、命題 1 の「どの攻撃者でも」は、同じ公開物の中のおとりとの同時照合を扱っていない。§8 の「by proof」の判定は、上限の差し替えが要る。
- 抄録・題・結論は、有用性の緩い基準（中央値と 0.1）と、基準を当てていない「防げない」という判定で、表の値より強く言っている。記録ごとの最悪の場合と開いた世界の精度を本文の量にすれば、実際のリスクに近づく。

## 5. 読めなかった範囲と注入の疑い

- **読んだ範囲**: main.txt の 1〜1,399 行（抄録・本文 §1〜§10・倫理の節の途中、およそ 1〜30 頁）。appendix-withhold.tex の 1〜190 行。utility-score.tex と defense-tau.tex の全体。references.bib は題の行だけを grep で見た。
- **読んでいないもの**:
  - main.txt の 1,400 行以降（倫理の節の残り、データとコードの節、生成 AI の節、参考文献、付録 A〜E・G）
  - appendix-withhold.tex の 191 行以降（条件つき順位の手順の残り）
  - 他の付録の tex
  - generated/ の他の表
  - proposition2_curve.py
  - preregistration.en.md
  - 本文の各節の tex。位置は main.txt の行で示した。
- **接地の文献**: 3 本とも grep と部分の読みで、該当の箇所だけを読んだ（全文は読んでいない）。
- **注入の疑い**: 読んだ範囲には無し。