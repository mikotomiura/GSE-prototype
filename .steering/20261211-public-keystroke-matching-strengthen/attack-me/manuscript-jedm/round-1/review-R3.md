査読 R3（JEDM の方法論・統計・倫理・再現性の番人。下位人格は、過剰主張と、事後の分析を事前の分析のように読ませる書き方の摘発者）。対象は commit 227d921d の manuscript-jedm、round 1。
位置は主に main.txt の行（L）と頁（p）で示し、確かめた tex のファイルはファイル名と行で示す。

## 1. 接地（文献と逐語）
3 本すべてから基準を抜き出した。

- 基準 G1（Arp et al.、P3 Data Snooping）: 評価に使うデータで先に実験しない。
  - "Test snooping occurs when the test set is used for experiments before the final evaluation. This includes preparatory work to identify useful features, parameters, and learning algorithms."（arp.txt L313-314）
- 基準 G2（Arp et al.、P5 Biased Parameter Selection）: 閾値や設定を評価データで決めない。
  - "over-optimistic results can be easily produced by tuning hyperparameters or calibrating thresholds on the test data instead of the training data."（arp.txt L386-388）
- 基準 G3（Arp et al.、P6 Inappropriate Baseline）: 比べる相手を十分に置く。
  - "providing only results for the proposed approach or a comparison with mostly identical learning models, does not give enough context to assess its impact."（arp.txt L422）
- 基準 G4（Dwork, Kohli & Mulligan）: 保護の単位と方式の変種を明示し、その選び方を正当化する。
  - "the granularity tells a lot about the overall quality of the protection afforded."（dwork.txt L718-719）
  - "What variant of differential privacy is in use?"（L752-753）
  - "How were (5.1)-(5.6) chosen? What were the assumptions, modelling decisions, thresholds, and subjective decisions made in determining the implementation choices above?"（L758-760）
- 基準 G5（Dwork, Kohli & Mulligan）: 探索の段階で使ったプライバシーの損失も含め、総額を出す。
  - "research studies should publish total privacy costs and the εs for released statistics. ... Privacy loss accumulates during the exploratory phase. These losses should be published."（dwork.txt L766-776）
- 基準 G6（Kohno, Acar & Loh）: 審査の手続きを道徳的な判断の代わりにしない。関係者の権利を問う。
  - 審査の手続きだけで足りるとみなすのは見落とし: "the authors assumed that the IRB process was sufficient to cover all aspects of moral decisionmaking."（kohno.txt L476-477）
  - 義務論の問い: "one might ask what rights different stakeholders have"（L133-134）

## 2. 評価表 a〜f

**a. 主張と根拠の一致: 2**
- 事前登録は "No pass or fail criterion is set" で、"The study does not say that a processing step 'works'" とも書いている（preregistration.en.md L6, L35）。
- それなのに題と抄録は合否の判定を述べる。題は "Processing Does Not Prevent It"、抄録は "In a preregistered study ... processing the logs did not prevent the link"。
- 「22 倍」の下限は、総文字数だけを使う攻撃者（length 攻撃者）の値である（Table 4a の R7(0.5) は gain 0.0）。
- 事後の C1 が寄与の 1 番目と題の後半に置かれている。

**b. 方法の穴: 3**
- 事前登録の部分は丁寧に作られている（負の対照、評価に使わない prompt での再選択、同時区間、判定不能の扱い）。
- 一方 §8 には次の穴がある。
  - 有用性の許容幅 0.1 が、守ろうとする相関の大きさと同じくらいある。
  - 「標準の機構」が素朴すぎる。
  - 「計算の前にコミットした」ことを第三者が検証できない。

**c. 持ち帰れるもの: 3**
- 文字を隠すマスキングが単語長を通して破られること、そして公開の前に照合を試して確かめよ、という手順は持ち帰れる。
- 差分プライバシーで出す集計が有用だという主張は、次の 2 点で読者が持ち帰る形になっていない。
  - 許容幅が粗い。
  - 1 つのコーパスで、1 prompt あたり約 1,200 人いることが条件になっている。

**d. 簡潔さと構成: 2**
- 本文は 13,078 語、全体で 69 頁、付録の表は 28。
- §7.2 の 1 段落に、事前登録の結果、λ の副次分析、事後の 3 分析が混ざっている。
- 抄録は語数の上限（300 語）ちょうどで、数値が密である。
- 表 6 の後に置かれた zCDP の 2 文の宙づり（指摘 13）がある。

**e. 規程への適合: 3**
- 守られている点:
  - 抄録は 300 語で、雛形の上限に収まる。
  - 生成 AI の申告は、参考文献の前に規定の文型で置かれている。
  - 抄録の末尾にコードの文がある。
- 疑問の点:
  - 範囲の文 "student data to answer educational questions" に照らすと、データは MTurk で集めた成人の 30 分の作文で、学生のデータではない。題とキーワードにも教育の語が無い。
  - 査読者がコードを見られるかがあいまい（指摘 7）。

**f. 先行研究の位置づけ: 2**
- 照合と加工の先行研究はよく押さえている。
- C1 を支える差分プライバシーの基礎、相関や順位統計を差分プライバシーで出す先行研究、Dwork らのような報告の規範が、参考文献に無い。
- 差分プライバシーの文献は Canonne、Holohan、Kellaris の 3 件だけ。
- 関連研究の検索は 2026-10-11（事前登録の前）に行われており、C1 の新しさを確かめる検索になっていない。

## 3. 指摘の一覧（重い順）

### 指摘 1 [major] 題・抄録・結論の「防げない」は、事前登録が明示的に拒んだ合否の判定であり、その基準は本文のどこにも無い
- **位置と引用**
  - 題: main.tex「Processing Does Not Prevent It」
  - 抄録: main.txt L14-15「In a preregistered study of 500 writers, processing the logs did not prevent the link.」
  - 結論: L1358「a release of such logs needs more than processing.」
  - 手順の節: L531-532「No pass or fail criterion is set」
  - 事前登録: preregistration.en.md L35「The study does not say that a processing step "works".」、L290「No pass or fail is decided.」
- **なぜ問題か**
  - 「防いだ／防げない」の基準が §7 には無い。§8 は "at most twice chance (2/N)" を基準にしているが、これは主結果を見た後に決めたものである（L1034）。
  - 抄録は「事前登録」の直後に判定を置くので、判定そのものが事前登録されたように読める。
  - 接地 G2: "calibrating thresholds on the test data"。
- **解消の条件**
  - 題と抄録は、事前登録の語（「この攻撃者・この N で 1/N の何倍か」）で書き直す。
  - 判定の語を残すなら、その閾値（たとえば 2/N）が事後に決めたものだと、同じ文の中で書く。
  - 新しい計算は要らない。
- **自信**: 高

### 指摘 2 [major] 「22 倍以上」という見出しの数値は、総文字数だけを使う攻撃者の値であり、加工の評価として誤って読まれる
- **位置と引用**
  - L15-17「Every form of processing that kept the measures computable was matched at 22 times chance or more among 1,000.」
  - Table 4a（L781）「R7(0.5) 2.2 2.2 [1.4, 3.4] A0 (75) 22 0.0 [0.0, 1.1]」
  - L919-920「reached by the total length alone」
- **なぜ問題か**
  - 下限は、計測量を計算できる形なら残るしかない総文字数で決まっている。加工の上乗せ（gain）は 0 である。
  - 抄録と Figure 2 のキャプションはこの事実を書かずに「加工は不十分」と読ませる。これは、比べる相手を示さずに効果を語る形にあたる（接地 G3）。
- **解消の条件**
  - 抄録と Figure 2 のキャプションで、22 倍は length 攻撃者の値で、加工が上乗せした分は 0 だと 1 句で書く。
  - あわせて「length を残す限り下がらない」という構造の指摘として述べる。
- **自信**: 高

### 指摘 3 [major] 有用性の許容幅 0.1 が、守ろうとする相関そのものと同じくらい大きく、「kept」の判定でも符号が反転しうる
- **位置と引用**
  - L1071「The utility counts as kept when the upper end of the interval for D is at most 0.1」
  - L1133-1134「The median hides one measure at ε = 0.5: the deletion proportion moved by 0.17.」
  - 処理しない記録での得点との相関（generated/utility-score.tex 2-11 行の 1 列目）は 0.43, −0.04, −0.11, −0.30, −0.08, 0.17, 0.07, 0.20, 0.07, 0.26。
- **なぜ問題か**
  - 10 個の計測量のうち 4 個は |r| < 0.1 である。そのため、許容幅の内側で符号が反転しうる。
  - 削除の割合は r = 0.07 で、ε = 0.5 で 0.17 動いた。それでも中央値で判定するので「kept」になる。
  - 0.1 は事後に決めた分析の判定基準であり、その根拠が書かれていない（接地 G4: "thresholds, and subjective decisions"）。
- **解消の条件**
  - 0.1 を選んだ理由を書く。
  - 計測量ごとの符号の保存を、副次の量として本文の表に出す。値は計算済みなので追加の計算は軽い。
  - 抄録の「kept the correlations」は「中央値で 0.1 以内」と限定する。
- **自信**: 高

### 指摘 4 [major] C1 は事後に、失敗の後で設計した分析なのに、寄与の 1 番目と題の後半に置かれている
- **位置と引用**
  - L60「C1 Releases without logs (Section 8).」が「C2 Processed logs (Section 7, preregistered)」より先にある。
  - 題「and What Can Be Released Instead」
  - appendix-withhold.tex 8-12 行「Analyses 11 (rank correlations) and 12 (conditional ranks) were decided after the results of analyses 9 and 10, when we asked whether the standard mechanisms had failed」
- **なぜ問題か**
  - 4 つの探索の分析（9→10→11→12）のうち、うまくいった 11 が題と見出しになっている。
  - Pearson の和から Kendall の τ への切り替え、ε の格子、k = 10 と 1 の選択は、どれも同じデータで失敗を見た後に決めたものである。
  - 接地 G1: "preparatory work to identify useful features, parameters"。
  - 本文に「exploratory」の印はあるが、構成の上では事前登録の結果より前に出ている。
- **解消の条件**
  - 次の 3 つのどれかを行う。
    - 寄与の順を C2 → C1 に替える。
    - C1 の見出しに「exploratory, designed after two failed analyses」と書く。
    - 題の後半を、探索であることが分かる語にする。
  - 見つかった手順を別の corpus か別の課題で確かめる計画を、限界に 1 文書く。
- **自信**: 高

### 指摘 5 [major] 「手順と基準は計算の前にコミットした」ことを、本文からも付録からも第三者が確かめられない
- **位置と引用**
  - L973-974「For each analysis, the procedure and the criteria were committed before it was computed (Appendix F).」
  - appendix-withhold.tex 4 行は LaTeX のコメント「% ... committed before each computation (2c2a12eb, 12b62a8e, a2292510)」で、PDF には出ない。
- **なぜ問題か**
  - 事前登録は OSF の時刻とハッシュで検証できる。事後の分析のコミットは、著者の repo の中のハッシュにすぎず、しかも読者には見えない。
  - 事後の分析を事前の分析と同じ重みで読ませる書き方になっている。
- **解消の条件**
  - 付録 F の本文に、分析ごとのコミットの ID と UTC の時刻を書き、匿名の repo でその手順書を指す。
  - それができないなら、「the authors' own commits, not an independent timestamp」と明記する。
- **自信**: 高

### 指摘 6 [major] 差分プライバシーの報告に、保護の単位の前提、方式の変種、総額、探索で使った損失が揃っていない
- **位置と引用**
  - L1089-1092「Replacing one writer changes τ by at most 4/n ... makes the release ε-differentially private at the level of the writer」
  - L1184-1185 / withhold.tex 203-205 行「The noise was zero-concentrated differential privacy with parameter 0.1 (about ε = 2.5 with δ = 10−6).」
  - L1024-1025「it is not an implementation to deploy」
- **なぜ問題か**
  - 隣接の定義が「1 人の置き換え」で、n_p を公開とみなしていることが本文に書かれていない。
  - 純粋な ε（離散 Laplace）と zCDP の 2 つの変種が混ざっている。τ の 10 個と τ の行列の両方を出す場合の合成された総額も書かれていない。
  - Table 7 の助言は、公開する側が雑音の無い値で D を確かめることを前提にしているように読める。この探索に使った損失が勘定に入っていない。
  - 接地 G4: "What variant of differential privacy is in use?"。接地 G5: "Privacy loss accumulates during the exploratory phase."。
- **解消の条件**
  - §8.3 に次の小さな表を 1 つ置く: 隣接の定義、単位、変種、感度、k による配分、prompt の間の並列合成、同時に出すものの総額。
  - Table 7 の「check」に、公開の前に雑音の無い値で効用を調べると、その分の保証が外れることを書く。
  - 新しい計算は要らない。
- **自信**: 中〜高

### 指摘 7 [major] 標準の機構が素朴な 1 つの設計だけで、そこから「writer ごとの差分プライバシーは失敗する」と一般化している
- **位置と引用**
  - L69-71「Per-writer measures with writer-level differential privacy lost the correlation with the score wherever the link was prevented.」
  - L1018-1021「eleven values, rounded to a grid of 1,000 steps ... with a share ε/11 of the budget」
- **なぜ問題か**
  - 次の 1 つの設計を試しただけで、writer ごとの差分プライバシー一般の結論として抄録と結論に置いている。
    - 値ごとに独立の雑音を加える。
    - 予算を等分する。
    - 有用性を得点との相関で定義する。
  - その結果、得点も出すしかない設計になっている。
  - 接地 G3: "a comparison with mostly identical learning models, does not give enough context"。
- **解消の条件**
  - 主張を「the mechanisms tried here」に限定する（抄録、L69-71、L1363）。
  - 試していない代替の設計の型を、限界に 1 文で挙げる。たとえば、得点を含めない per-writer の公開での有用性の定義。
  - 新しい計算は要らない。
- **自信**: 中

### 指摘 8 [major] 倫理: 審査を受けておらず、データの著者の返事を待たずにデータを取得し、競技のデータの出どころという新しい開示について、その公開元へ知らせたかが書かれていない
- **位置と引用**
  - L1369-1374「No institutional ethics committee was available to the authors ... the data are acquired without waiting for the reply.」
  - L1424-1427「Reporting where the competition data come from is itself a disclosure. ... would link the competition records ... to public texts.」
- **なぜ問題か**
  - 著者は、競技のデータが KLiCKe から取られたと公表することが、照合の手順なしでの対応づけにつながると自ら認めている。
  - それでも、影響を受けるもう一方の関係者（競技を主催した側）へ事前に知らせたかが書かれていない。
  - 審査の代わりとして、データの著者への「数時間前の問い合わせ、返事を待たない」を置いている。
  - 接地 G6: "what rights different stakeholders have"。
  - 公開データへの攻撃の研究として、JEDM の査読者はここを問う。
- **解消の条件**
  - 競技の主催者へ投稿の前に知らせたか、知らせないならその理由を書く。
  - 審査が無い理由と、外部の審査（たとえば exemption の判断）を求めなかった理由を 1 文で書く。
- **自信**: 中

### 指摘 9 [minor] 査読者がコードを見られるかがあいまい
- **位置と引用**
  - L1480-1482「An anonymised copy of the study repository, which holds the registered plan, its parameters, the record of deviations and the record of data acquisition」
  - L1512-1513「We publish the code ... with a DOI on acceptance.」
- **なぜ問題か**
  - 匿名の repo に解析のコードと §8 の手順書が含まれるかが書かれていない。
  - JEDM の問い "available for inspection and re-use to the reviewers" に答えていない。
- **解消の条件**
  - 匿名の repo の中身として、コード、§8 の手順書、集計の結果を列挙する。
- **自信**: 中

### 指摘 10 [minor] 命題 1 の証明は、候補の他の書き手の記録も同じ公開に含まれる場合の隣接の扱いを述べていない
- **位置と引用**
  - appendix-withhold.tex 24-28 行「p(v | t) is a mixture of p(v | ℓ) over the logs that could have produced t, so the ratio for two texts is also at most e^ε. ... The bound assumes fixed limits and fill values」
  - 本文 L1027-1028「Where the bound is at most twice chance, the link is prevented by proof.」
- **なぜ問題か**
  - 分析 9 の上下限は、データの中の別の prompt の書き手から取られている。
  - 候補の書き手も同じ公開に含まれる。
  - このため「proof」とは厳密には言えない。前提は付録にしか無い。
- **解消の条件**
  - 本文の「by proof」に「under fixed external limits, other writers' records held fixed」と 1 句足す。
- **自信**: 低〜中

### 指摘 11 [minor] §7 の判定の語に、多重比較の扱いが無い
- **位置と引用**
  - L807-808「None has a lower bound above zero on segment values and on suppression of a quarter of the presses or more」
  - L561-564「95% interval ... percentile bootstrap」
- **なぜ問題か**
  - §8 は Bonferroni の同時区間を使っている。§7 は形式約 15 × N 3 の周辺区間で、「上回る／上回らない」と書いている。
- **解消の条件**
  - §7 の区間が周辺区間であることを明記し、判定の語を避ける。または同時区間を併記する。
- **自信**: 中

### 指摘 12 [minor] JEDM の範囲への接続が題とキーワードに出ていない
- **位置と引用**
  - Keywords（L27）「keystroke logging, data release, de-identification, linkage attack, writing process」
  - L1239-1240「crowdsourced writers」
- **なぜ問題か**
  - 範囲の文は "student data to answer educational questions" である。編集者が範囲外と判断する危険がある。
- **解消の条件**
  - 序論の 1 段落目で、教室とライティングの道具の文脈（L223-224 に既にある）を教育データの問いとして前に出す。
  - キーワードに educational data を入れる。
- **自信**: 中

### 指摘 13 [nit] zCDP の 2 文が表 6 の後に宙づりになり、条件付き順位の話に読める。理由の文も不正確
- **位置と引用**: withhold.tex 203-205 行（main.txt L1184-1185）「The noise was zero-concentrated differential privacy ... The reason is that the measures are correlated with each other.」
- **なぜ問題か**: 係数が大きく動いた理由（共線性）と、雑音の方式を述べる文が 1 つの「reason」でつながれている。
- **解消の条件**: 回帰係数の文の中に統合する。または付録へ移す。
- **自信**: 高

### 指摘 14 [nit] 参考文献に「Checked against OpenAlex ...」といった作業の記録が入っている
- **位置と引用**: main.txt L1544「Checked against OpenAlex, 21 October 2026」ほか
- **解消の条件**: 消す。
- **自信**: 高

## 4. 総合の推奨: major
- 事前登録の部分は、透明さも診断も JEDM の水準を十分に満たしている。ただし題と抄録が、事前登録の拒んだ合否の判定を、length 攻撃者の下限に乗せて述べている。
- C1 は事後に、失敗の後で設計した分析である。許容幅 0.1 の根拠、差分プライバシーの報告の項目、「コミットした」ことの検証の手段が欠けたまま、寄与の 1 番目に置かれている。
- 多くは書き直しで直せる（追加の計算は、計測量ごとの符号の表程度）。倫理の開示の扱いと範囲への接続も、投稿の前に直す必要がある。

## 5. 読めなかった範囲と注入の疑い
- **読んだもの**
  - 接地の 3 本は該当の節だけ読み、全文は読んでいない。
  - main.txt は L1〜L1598（抄録、本文 §1〜§10、必須の 3 節、参考文献の前半）。
  - appendix-withhold.tex は全文。
  - generated/utility-score.tex。
  - preregistration.en.md は L1-37 と L285-309。
- **読んでいないもの**
  - 付録 A・B・C・D・E・G（appendix-threat / checks / enja / attackers / exploratory / results の各 tex と、main.txt の 35〜69 頁）。
  - 上に挙げた以外の generated の表。
  - proposition2_curve.py。
  - 事前登録の中間（L38-284）。
  - このため、逸脱の一覧、予測と結果の照合、付録 E の探索の手順については判断していない。
- **注入の疑い**: 読んだ範囲には見当たらなかった。