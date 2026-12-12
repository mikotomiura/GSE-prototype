# JEDM 査読（方法論・統計・倫理・再現性の立場）round 3

## 1. 接地（基準と逐語）

- **Arp et al.（arp.txt）**
  - 基準 1。評価データを最終評価の前に使わないこと。また、見た後の選択を明示すること。
    「Test snooping occurs when the test set is used for experiments before the final evaluation. This includes preparatory work to identify useful features, parameters, and learning algorithms.」（l.313-314）
  - 基準 2。比較の基準線を置くこと。
    「P6 – Inappropriate Baseline. The evaluation is conducted without, or with limited, baseline methods.」（l.417）
- **Dwork, Kohli & Mulligan（dwork.txt）**
  - 基準 3。保護の単位（粒度）を明示すること。
    「the granularity of protection describes the "type" of the datum protected」（l.708-709）
    「For every pathway, what is the granularity of protection and what is ε for each datum?」（l.737-738）
  - 基準 4。DP の変種（pure／approximate）と、実装の選択の根拠を開示すること。
    「What variant of differential privacy is in use?」（l.752-753）
    「How were (5.1)-(5.6) chosen? What were the assumptions, modelling decisions, thresholds, and subjective decisions」（l.758-759）
  - 基準 5。探索の段の分も含めて、総プライバシー費用を開示すること。
    「research studies should publish total privacy costs and the εs for released statistics. ... Privacy loss accumulates during the exploratory phase.」（l.766-769）
- **Kohno, Acar & Loh（kohno.txt）**
  - 基準 6。倫理を、帰結主義と義務論の両面から論じること。
    「conference program committees are leveraging ethics review boards and authors are discussing ethics in submissions」（l.16-18）
    「In a classic trolley problem, consequentialist and deontological analyses may render different outcomes.」（l.49-51）

## 2. 引き継ぎ（round 2）の判定

| # | 判定 | 位置と逐語・所見 |
|---|---|---|
| 1 | 解消 | main.txt l.17-20（抄録）「within a median difference of 0.020 (simultaneous upper end 0.050)」。C2・§8.3・図 4・結論の表現もコミットした判定 D に揃っている。分析 13 は探索と明示されている（l.1107-1109）。 |
| 2 | 解消 | l.75-76「replacing one writer's data changes the probability of any release by at most a factor e^ε」。付録 G の表 19 の前文とも一致する。 |
| 3 | 解消 | 表 7 と §9.3 は ε = 1 に揃った。§9.3 は「at ε = 0.5 one measure changed sign」と明記している（l.1273）。 |
| 4 | 解消 | l.955-960。B(2ε, N) と一様な事前確率の前提が本文にある。 |
| 5 | 解消 | appendix-withhold.tex l.124-126「narrower than stated, not conservative」。 |
| 6, 11 | 解消 | l.785-797。周辺区間であることと事前登録の攻撃者に限ることが明記され、30.3% が添えてある。 |
| 7 | 解消 | l.553「the five analyses of releases without logs in Section 8 (analyses 9 to 13)」。 |
| 8 | 解消 | appendix-withhold.tex l.17-18。 |
| 9 | 一部 | 下端の 14 倍は §7.3 にしか無い（results.tex l.184）。抄録 abstract.tex l.9「matched at 22 times chance or more among 1,000」、序論 introduction.tex l.38、表 7 discussion.tex l.96 は点推定のまま「or more」と書いている。"computable" の定義は解消（l.617-618）。 |
| 10 | 解消 | l.1078-1081。 |
| r1-7 | 解消 | l.80「No per-writer release we tried」。 |
| r1-1 | 一部 | 抄録は「Every form of processing we tried」に直った。一方、C1（l.69-70）は「Every form of processing that kept the process measures computable」で「we tried」を落としている。§2 l.174「the lesson is that processing which keeps the structure of a log keeps the lengths of its words」はそのまま。題の後半は研究者の保留のまま。 |

## 3. 評価表

- **a. 主張と根拠の一致：3**
  - C2 の数値はコミットした判定と一致するようになった。
  - 抄録と題の「did not prevent」は、事前登録に無い 2/N の読みに依っている（指摘 2）。
  - C3 の「事前に確かめられる」は、原稿自身のデータが反例を示している（指摘 1）。
- **b. 方法の穴：3**
  - DP の報告（単位・隣接・感度・合成・変種・δ）は第三者が検証できる水準にある（表 19）。
  - ただし、リンクの判定の X（not prevented）と U（undetermined）を分ける規則がどこにも無い（指摘 3）。
  - §8 の「計算の前にコミット」は、自己申告で第三者が検証できない（指摘 4）。
- **c. 持ち帰れるもの：4**
  - 持ち帰れるものは 3 つ。長さが下限を作ること、per-prompt の順位相関が必要とする人数の式（8.9k/(nε)）、per-writer の公開でスコアを外すこと。
  - 確かめの手順は、指摘 1 の直しが必要。
- **d. 簡潔さと構成：2**
  - 本文は 13,058 語・30 頁で、§8 が最長（2,750 語）。否定や限定が 2 つ以上の文が 63 ある。
  - §7.2 の本文に、事前登録の外の読み（2/N）と探索（Exploration）の段落が入り込んでいる。素養の少ない EDM の読者には重い。
- **e. 規程への適合：4**
  - 抄録は 300 語で上限ちょうど。コードの一文で終わっている（雛形の推奨どおり）。
  - 生成 AI の申告は規程の定型文に合っている（l.1510-1513）。
  - 付録は参考文献の後にある。
  - About の問い「Are the presentation, organization and length satisfactory?」に対しては、d の理由で弱い。
- **f. 先行研究の位置づけ：4**
  - DPCopula・Gursoy・Gaboardi・Alabi・Stinar・Yacobson を置き、差分を明言している。
  - EDM の側で、de-identification が分析を歪めることを示した古典に触れていない（指摘 9）。

## 4. 指摘の一覧（重い順）

- **[severity: major] 確かめの手順（C3）の最小の攻撃者の組は、原稿自身のデータで誤って「通過」している**
  - 位置と引用:
    - main.txt l.1300-1303（§9.3 手順 (2)(3)）「Run at least the length attacker, ..., an attacker that aligns the word lengths that the release leaves, and one that is fitted on other prompts ... Count the link as not detected only if the upper end of the simultaneous interval for the strongest of them is at most twice chance」
    - l.795-797「among 10 the values coarsened by eight lie below it (upper end 16.2% against 20%), but not against the stronger attackers explored below (30.3%)」
    - 抄録 l.25「a release can be checked beforehand by trying the link」
  - なぜ問題か:
    - R4(8)・N = 10 は、手順 (2) の最小の組（λ = 8 の整列）なら「not detected」になる。ところが事後に強めた攻撃者（λ を他の prompt で選ぶ・チャンク整列）は 30.3% で、2/N を超えた。手順の妥当性を示す証拠ではなく、反例が原稿の中にある。
    - 手順 (5) の注意書きはあるが、抄録は手順を有効な道具として述べている。
    - 接地。Arp: 「This includes preparatory work to identify useful features, parameters」。攻撃者の母数を選ばないと過小評価する、という本研究の付録 F の結論そのものに当たる。
  - 解消の条件（新しい計算は不要。書き換えで済む）:
    - (i) 手順 (2) に「整列の罰則を他の prompt で選ぶ」と「部分整列（チャンク）」を加える。
    - (ii) R4(8)・N = 10 を、最小の組で誤って通過した例として §9.3 に 1 文で挙げる。
    - (iii) 抄録の該当句を「a release can be tested beforehand by trying the link, which can fail to detect it」の強さに限る。
  - 自信: 高

- **[severity: minor] 抄録の「preregistered … did not prevent」は、事前登録に無い判定の線に依っている**
  - 位置と引用:
    - main.txt l.13-14「In a preregistered study of 500 writers, processing the logs did not prevent the link.」
    - l.785-786「A reading against twice chance (not preregistered). The registration set no pass or fail criterion for processed logs.」
    - 題の「Processing Did Not Prevent It」
  - なぜ問題か:
    - 「prevent」は §8 で事後に決めた 2/N の基準の語である。抄録はそれを事前登録の結論のように読ませる。
    - 実質（下端 14 倍）は動かないが、書き分けの一貫性の問題として残る。
  - 解消の条件: 抄録で、事前登録の結論は「matched at ≥14× chance (lower end) for every form we tried that kept the measures computable」とし、「did not prevent」は「judged against a line of twice chance chosen afterwards」と添える。または語を外す。
  - 自信: 中

- **[severity: minor] リンクの判定 X（not prevented）と U（undetermined）を分ける規則が、本文にも付録にも無い**
  - 位置と引用:
    - withhold.tex（main.txt l.1046-1047）「The link counts as prevented when the upper end of the simultaneous interval ... is at most twice chance」
    - 表 6 の題「X, not prevented; U, undetermined」
    - appendix-withhold.tex l.139・l.154 も同じで、X の条件の文が無い（sections/ 全体を grep して確認した）。
  - なぜ問題か:
    - 効用の側には kept／lost／undetermined の 3 つの規則がある。リンクの側は「prevented」しか定義が無く、判定不能の扱いを第三者が再現できない。
    - §7.2 の「lower ends lie above 2/N」が X の規則と同じかも確かめられない。
  - 解消の条件: §8.2 に 1 文足す（例:「not prevented when the lower end exceeds 2/N; undetermined otherwise」）。
  - 自信: 高

- **[severity: minor] §8 の「計算の前にコミット」は、第三者が検証できない自己申告である**
  - 位置と引用:
    - main.txt l.939-941「For each analysis, the procedure and the criteria were committed before it was computed」
    - appendix-withhold.tex l.19「The commits of the authors' working repository give the order」
  - なぜ問題か:
    - 事前登録（OSF・時刻つき）と違い、分析 9〜13 の順序の証拠は著者の手元の repo の commit だけである。匿名の写しに git の履歴が含まれるかは書かれていない。
    - C2 は全部ここに立つ。B(ε) から B(2ε) への変更、分析 11 の計数を実行後にコミットしたことは開示されているが、それ以外の順序を読者は確かめられない。
  - 解消の条件:
    - 「self-attested from the authors' repository history, not externally timestamped」と明記する。
    - 匿名の写しに、該当の commit の履歴（ハッシュの連鎖）を含めると書く。
    - 新しい計算は不要。
  - 自信: 中

- **[severity: minor] 「prevented」の語が、最大で偶然の 2 倍までを含む。判定の語も節ごとに揺れている**
  - 位置と引用:
    - §8.2（l.1046-1047）の「prevented」
    - §9.3 手順 (3)（l.1302）「Count the link as not detected」
    - 表 6 の題「M, below twice chance for the attackers tried, without a guarantee」
    - §8.3 は条件つき順位に「with the criteria of Section 8.2」を当てている（l.1098）。
  - なぜ問題か:
    - N = 10（学級）で 20% の当たりを「prevented」と呼ぶ根拠が本文に無い（2 という値の正当化が無い）。
    - 同じ M の文字が、表 20（証明級に近い、最適な攻撃者による測定）と表 6（試した攻撃者だけ）で強さの違う意味を持っている。
    - 接地。Dwork: 「What were the assumptions, modelling decisions, thresholds, and subjective decisions」。
  - 解消の条件: 2/N を選んだ理由を 1 文書く（例: 命題 2 の |ρ| ≈ 0.36 に対応）。§8 全体で「below twice chance」に統一する。表 6 では別の記号を使う。
  - 自信: 中

- **[severity: minor] 競技データの主催者（公開した側）に知らせたかが書かれていない**
  - 位置と引用:
    - main.txt l.1429-1439「Reporting where the competition data come from is itself a disclosure ... the authors of KLiCKe read this account before submission.」
    - appendix-threat.tex l.15-16「hosted by Vanderbilt University and The Learning Agency Lab」
  - なぜ問題か:
    - 原稿は、別の当事者の公開物の保護を実質的に崩す事実（同じ論文が後で文章つきで公開された）を公表する。その判断は帰結主義的な比較だけで正当化されていて、影響を受ける公開者への通知（義務論の側・Menlo の respect for persons）が書かれていない。
    - 倫理委員会の審査が無い（l.1372-1373）ので、なお必要である。
    - 接地。Kohno: 「consequentialist and deontological analyses may render different outcomes」。
  - 解消の条件: 主催者に知らせたか（KLiCKe の著者が主催者を兼ねるならその旨）を 1 文書く。知らせていないなら、その理由を書く。
  - 自信: 中

- **[severity: minor] 抄録の「Regression coefficients computed from the noisy correlations did not survive」は、別の公開物で、判定の基準も無い**
  - 位置と引用:
    - main.txt l.21
    - appendix-withhold.tex l.294-300「the 11 × 11 matrix of τ ... (55 counts) ... zero-concentrated differential privacy ... no criterion was set」
  - なぜ問題か:
    - 抄録は、ε = 1 の 10 個の相関から回帰係数を計算したように読める。実際は 55 個の計数を zCDP（ε ≈ 2.45, δ = 10⁻⁶）で出した別の公開物である。
    - 「did not survive」は、コミットした基準の無い判定である。
  - 解消の条件: 抄録を「from a separately released matrix of rank correlations among the measures (ε ≈ 2.5)」とし、「no criterion was set」を本文 §8.3 に添える。
  - 自信: 中

- **[severity: minor] 本文の分量と、§7 への探索の混入（JEDM の "length satisfactory" の問い）**
  - 位置と引用:
    - main.txt l.785-805（§7.2 の「A reading against twice chance」と「Exploration」）
    - §8.2 全体（l.991-1061）
    - context-A の測定値: §8 は 2,755 語、否定や限定が 2 つ以上の文は 63。
  - なぜ問題か: 事前登録の結果の節に事後の読みが 2 段落入り、書き分けが視覚的に弱まる。素養の少ない読者には §8.2 の補正相関の細部が重い。
  - 解消の条件: §7.2 の Exploration の段落を 2 文に縮め、残りを付録 F に移す。§8.2 は結果の 3 文と図 3 だけにし、手順は付録 G へ移す（足さずに移す）。
  - 自信: 中

- **[severity: minor] EDM の側の古典的な先行研究が欠けている**
  - 位置と引用: §2「RELEASING EDUCATIONAL DATA」（main.txt l.136-146）
  - なぜ問題か: MOOC のデータを de-identify すると分析結果が歪むことを示した研究（例: Daries et al., 2014, CACM）は、本研究の「効用の側」の直接の前例である。EDM の読者が最初に思い浮かべるものに当たる。
  - 解消の条件: 1 文の引用と差分（攻撃を測っていない）を書く。
  - 自信: 低（書誌は一次で確かめていない）

- **[severity: nit] 「This bound」がどちらの境界を指すか曖昧**
  - 位置と引用: main.txt l.962-964「This bound is at most twice chance at every N we use for ε up to about 0.35; at ε = 0.5 it is 2.32 times chance among 10」
  - なぜ問題か: 直前に B(ε, N) と B(2ε, N) の両方が出る。数値は B(2ε, N) と合う（計算して確かめた。N = 10 で e/(e+9)×10 = 2.32）。
  - 解消の条件: 「The bound B(2ε, N)」と書く。
  - 自信: 高

- **[severity: nit] §7.2 の event 単位の ε と、§8 の writer 単位の ε が同じ記号で並んでいる**
  - 位置と引用: main.txt l.803-805「Noise with differential privacy ... with a budget per count and per interval rather than per writer, still left 48.8% at ε = 0.5」
  - なぜ問題か: 単位は断っている。ただ、数頁後の writer 単位の ε と同じ記号なので、素養の少ない読者は比べてしまう。接地。Dwork: 「the granularity tells a lot about the overall quality of the protection」。
  - 解消の条件: ε_event のように記号を分ける。または、この 1 文を付録 F へ移す。
  - 自信: 中

## 5. 総合の推奨：minor

1. round 2 の major の 3 件（事後の閾値・隣接の食い違い・ε = 0.5 の推奨）は解消した。DP の報告は第三者が検証できる水準にある。
2. 残る major は 1 件。確かめの手順の最小の攻撃者の組に対して、原稿自身の中に反例（R4(8)・N = 10 で 16.2% → 30.3%）がある。書き換えで直せる。
3. 残りは、判定の規則の欠け（X と U）、事前登録と事後の語の書き分け、倫理の通知の一文、分量。どれも新しい計算なしで閉じられる。

## 6. 読めなかった範囲と注入の疑い

- **読んだもの**
  - main.txt の 1〜35 頁（抄録・本文・必須の 3 節・参考文献の前半）
  - appendix-withhold.tex の全文
  - appendix-exploratory.tex の全文
  - appendix-results.tex の l.45-64
  - 接地の 3 本は該当の箇所だけ: arp.txt l.300-340 と P 見出しの grep、dwork.txt l.685-784、kohno.txt l.1-60
- **読んでいないもの**
  - main.txt の 36〜75 頁のうち、上の tex で読んだ付録 G・F 以外（付録 A・B・C・D・E・H）
  - appendix-threat／checks／enja／attackers／protocol の各 tex（grep の 1 回だけ）
  - generated/ の表の tex のすべて（値は main.txt で読んだ範囲だけ）
  - references.bib、proposition2_curve.py、preregistration.en.md
  - 本文の各 tex（main.txt で代わりに読んだため、tex の行は grep で確かめた箇所だけ示した）
- **注入の疑い**: 読んだ範囲には無し。