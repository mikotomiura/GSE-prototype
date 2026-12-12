## 1. 接地（この立場の査読者が求める基準・逐語）

- G1 攻撃者の背景知識を事前に限らない（Narayanan & Shmatikov）: "it is impossible to tell in advance which attributes might be available to the adversary; the adversary's background knowledge may even vary from individual to individual."（narayanan.txt:82-83）
- G2 背景知識の誤りに耐えること（同）: "Our de-anonymization algorithm is robust to imprecision of the adversary's background"（narayanan.txt:51）
- G3 保護はどの攻撃者に対しても成り立つことが要る（Stadler et al.）: "A good anonymisation mechanism should result in a high privacy gain for all records in the population and under any potential privacy adversary."（stadler.txt:295-297）
- G4 平均だけでなく記録ごとの最悪の場合を見る（同）: "While individuals that are representative of a large majority of the population are often protected from privacy attacks, outliers or members of minorities largely remain vulnerable. Our framework allows to assess privacy risks both at an aggregate population-level and on a per-record basis."（stadler.txt:315-319）
- G5 差分プライバシーの代価を透明に示す（同）: "Differentially private synthetic data ... protects these targets from inference attacks but does so at a significant cost in utility. Worse, ... synthetic datasets do not give any transparency about this tradeoff."（stadler.txt:163-168）
- G6 閉じた世界での一致は再識別と同じではない。データが不完全なら一致が正しい見込みを推定する（Rocher et al.）: "matching does not equal re-identification: the record could belong to 1 of the 99,000 other people"（rocher.txt:110-111）。また "the likelihood of a specific individual to have been correctly re-identified can be estimated with high accuracy even when the anonymized dataset is heavily incomplete."（rocher.txt:114-116）

## 2. 評価表

| 観点 | 点 | 所見 |
|---|---|---|
| a 主張と根拠の一致 | 4 | round 2 の M1 は直っており、抄録・C2・結論は D と同時区間に揃っている。残る強すぎる要約は 2 か所。(i) 回帰係数の主張（抄録・C2・§8.3・Table 7・結論）は、別の仕組み（Gaussian/zCDP、55 個の数え）から出ている。しかも雑音が少ない方が誤差が大きく、本文の因果の説明と合わない。(ii) 抄録の "simultaneous upper end 0.050" は「10 個すべてが 0.05 以内」と読まれやすい。実際には 21% の引きでしか成り立たない。 |
| b 方法の穴 | 3 | §7 の脅威モデルとその偏りの向き（§3.5）は丁寧で、N の選び方も競技データの 1 プロンプトの大きさから根拠づけている。閉じた世界の限界は認めて書いている。一方 §8 の測定の攻撃者は記録を 1 つずつ照合するだけで、公開の全記録を同時に割り当てる攻撃者を考えていない。それなのに "cannot do better" と書いている。条件つき順位の負の対照は 1.19 倍で、chance を上回っている。 |
| c 持ち帰れるもの | 4 | 次の 3 点は EDM の読者が実務で使える。プロンプトごとの順位相関を DP で出す、作文の点数を記録ごとの公開に含めない、公開の前に長さの攻撃者で確かめる 5 手順。Table 7 にまとまっている。 |
| d 簡潔さと構成 | 3 | 本文は 13,058 語、§8 だけで 2,750 語あり、限定の語が 2 つ以上の文が 63 ある。round 2 の直しで限定節がさらに増え、文が重い（例: §8.3 の結果の段）。付録 G への導線は保たれている。 |
| e 規程への適合 | 4 | 抄録は 300 語で、規程の上限ちょうど。生成 AI の申告は規程の定型文に合っている（ai-use.tex:2-5）。頁・語数の上限は規程に無い。付録は参考文献の後にあり、雛形の指示どおり。 |
| f 先行研究の位置づけ | 4 | Narayanan、Rocher/Sánchez、Stadler（§6.2）、Powar & Beresford、Hanisch に加え、EDM の Stinar・Edwards・Yacobson の位置づけが明快。DP の統計の公開（Gaboardi、Alabi、DPCopula）との差も述べている。 |

### round 2 の指摘の判定（引き継ぎ）
- M1: 解消。abstract.tex:12-13 「within a median difference of 0.020 (simultaneous upper end 0.050) of their noiseless values at $\varepsilon = 1$」。analysis 13 は付録 G の Table 24 にあり、§8.3（withhold.tex:225 付近）と Table 7 から辿れる。抄録に残る読み違いの余地は、下の新しい指摘 4 で扱う（別の論点）。
- m1: 解消。introduction.tex:42 「changes the probability of any release by at most a factor $e^{\varepsilon}$」。§8.3 「Neighbouring datasets differ in one writer's data, replaced by another's」。
- m2: 解消。§7.2 の探索の段（main.txt 803-805 行）「still left 48.8% at ε = 0.5」。
- m3: 解消。abstract.tex:8-9 「Every form of processing we tried」。
- m4: 解消。C2 「No per-writer release we tried was shown both」。
- m5: 解消。§8.3 「We use Kendall's τa, which counts tied pairs as zero」。付録 G にも記載がある。
- m6: 解消。Table 7 は ε = 1 に揃い、「ten one-measure releases spend 10ε」と書いている。図 4 の題も同じ。
- m7: 言い方の限定は解消（abstract.tex:14 「computed from the noisy correlations」）。代替の仕組みは研究者の保留のまま。ただし根拠そのものに新しい問題が見つかった（指摘 1）。
- n1: 解消。命題 1 の後の「A release that is ε-differentially private at the level of the writer meets the condition」。
- r1-4: 未解消（研究者の保留）。記録ごとの最悪の場合と開いた世界での正しさは付録にあり、本文は §7.4 の余白の 1 文だけ。再掲はしない。

## 3. 指摘の一覧

- [severity: major] 回帰係数が「雑音に耐えなかった」という主張は、別の仕組みの 1 つの結果に頼っている。しかも雑音の量に対して単調でない
  - 位置と引用: abstract.tex:14 「Regression coefficients computed from the noisy correlations did not survive.」。withhold.tex:236-238 「computed from a noisy matrix of rank correlations at about $\varepsilon = 2.5$, moved by 0.94 in the median, because the measures are correlated with each other and the regression amplifies the noise」。appendix-withhold.tex:296-300 「released with Gaussian noise under zero-concentrated differential privacy with parameter 0.1 and 0.5 ... (about $\varepsilon = 2.45$ and $5.76$ with $\delta = 10^{-6}$) ... The median absolute difference ... was 0.94 (interval 0.33 to 14.4) with parameter 0.1 and 4.68 (0.41 to 12.6) with 0.5; no criterion was set.」
  - なぜ問題か: (1) 抄録の "the noisy correlations" は、直前で述べた 10 個の順位相関の純粋 ε-DP の公開を指すと読める。実際の根拠は別の公開で、55 個の数えにガウス雑音を足す zCDP（δ = 10⁻⁶ の近似 DP）である。本文はこの違いと δ を書いていない。(2) 雑音が少ない側（パラメータ 0.5、ε ≈ 5.76）の方が誤差の中央値が大きい（4.68 対 0.94）。「回帰が雑音を増幅する」という本文の因果の説明とは逆向きである。正の半定値への射影か、条件数の悪さか、引きの揺れか、どれが効いているかを切り分けていない。判定の基準も置いていない。(3) それでもこの結果は抄録・C2・Table 7・§9.3（「not quantities that combine correlated measures, such as regression coefficients」）・結論で、実務の手引きとして使われている。代価を透明に示すという基準（G5）からは、代価の原因まで示す必要がある。
  - 解消の条件: どちらか一方でよい。(a) 計算を足す: 雑音なしで射影だけを通した基準値、雑音の複数回の引き直し（analysis 13 と同じ形）、パラメータに対する単調性を報告し、本文に仕組み（Gaussian・zCDP・δ・55 個の数え）を 1 文で書く。(b) 計算を足さない: 抄録と C2 と結論から回帰の文を消し、付録 G に「基準を置かない観察で、雑音の量に対して単調でない」とだけ残す。Table 7 と §9.3 の回帰係数への言及も「付録の観察」に格下げする。新しい計算をしないなら (b) の方が筋が通る。
  - 自信: 中（非単調な数値は確か。原因は付録から判断できない）

- [severity: minor] §8.2 の測定の攻撃者を「この雑音に対する最善」としているが、それは記録を 1 つずつ照合する場合に限った話である
  - 位置と引用: withhold.tex:88-89（main.txt 1004-1005）「chooses the candidate whose values are closest to the released ones, the best choice for this noise. An attacker that has only the texts cannot do better.」
  - なぜ問題か: 公開には同じプロンプトの書き手の記録がすべて入っている。N 個のテキストを持つ攻撃者は、記録とテキストをまとめて割り当てる照合（排他を使う）もできる。命題 1 の B(2ε, N) はそうした攻撃者も含めて抑えるが、ε = 1 では 1,000 人の中で約 7.3 倍の chance まで許す。したがって ε = 0.5 と 1 の「M（測定で防いだ）」（defense-writer.tex:3-4、1.22 (1.90)・1.21 (1.90)）は、照合を記録ごとに行う攻撃者に対してだけ成り立つ。§3.5 は §7 の攻撃者について「match each log on its own」を限界として書いているのに、§8.2 は最善と言い切っている。（G3: "under any potential privacy adversary"）
  - 解消の条件: 文を「the best choice for this noise among attackers that match each record on its own」に直し、表 20・21 の M の説明に同じ限定を付ける。記録を同時に割り当てる攻撃者（割り当て問題）を走らせるなら新しい計算になるが、限定の書き直しだけで消える。
  - 自信: 高

- [severity: minor] 条件つき順位の負の対照が chance を上回っているのに、本文から見えない
  - 位置と引用: appendix-withhold.tex:352-353 「The negative control matched at 1.19 times chance among 10 (interval 1.00 to 1.40), the level of H1 on the conditional ranks.」。表 6（withhold.tex:241-）は 1.31 (1.40) M を chance（1.0）との比で読ませている。defense-pit-attackers.tex:2 では H1 = 1.18。
  - なぜ問題か: テキストを含まない候補の集合で 1.19 倍が出るなら、評価の側に照合と無関係な上振れがある。たとえば各再標本で 4 つの攻撃者の最大を取ることによる偏りである。そうだとすると、表 6 の 1.31・1.71・1.88 の一部は「本文にまだ残る結び付き」ではない。安全側に偏る誤りなので結論は覆らない。ただ §8.3 の「They lowered the link but could not be shown to prevent it」の読みが変わる。§7 では負の対照を結果の横に置いているのに、§8 では置いていない。
  - 解消の条件: 表 6 の題か §8.3 の結果の段に、負の対照の値とその原因の見立て（最大を取る統計の上振れなど）を 1 文で足す。計算は要らない。
  - 自信: 中

- [severity: minor] 抄録の「simultaneous upper end 0.050」は「10 個すべてが 0.05 以内」と読まれやすく、21% という値が抄録と結論に無い
  - 位置と引用: abstract.tex:12-13 「kept the ten correlations, averaged over four prompts, within a median difference of 0.020 (simultaneous upper end 0.050)」。これに対し appendix-withhold.tex:237-238 は「a release of ten correlations kept all ten within 0.05 in 21\% of draws at $\varepsilon = 1$ ... and within 0.1 in 93\% at $\varepsilon = 1$」。
  - なぜ問題か: 想定読者は DP の専門家ではない。「同時区間の上端 0.05」を個々の相関の誤差の上限と取り違えやすい。Table 7 と §9.3 には 21% が書かれているので、抄録と結論だけが強く読める。
  - 解消の条件: 抄録の括弧の中身を「all ten within 0.1 in 93% of noise draws」などの単純な値に差し替えるか、括弧ごと消す（語数は増えない）。結論も同じにする。
  - 自信: 中

- [severity: nit] 「the worst case」は最悪の場合ではない
  - 位置と引用: withhold.tex:170 「the fourth is the same with the publisher's own $\hat F$ applied to each candidate, the worst case.」。直後の結果は「was not the strongest」で、1.52 倍。
  - なぜ問題か: 4 つの攻撃者の中で最強でもなく、上界でもない。G3 の意味の最悪の場合と取り違えられる。
  - 解消の条件: 「an attacker that also knows the publisher's estimates」に置き換える。
  - 自信: 高

- [severity: nit] 抄録だけ「we tried」が落ちている
  - 位置と引用: abstract.tex:15-16 「No release of per-writer values was shown both to prevent the link among 1{,}000」。序論と結論（conclusion.tex:11）では「we tried」が付いている。
  - 解消の条件: 抄録にも「we tried」を足す（2 語。抄録が 300 語の上限にあるので、他の 2 語を削る）。
  - 自信: 高

- [severity: nit] 解析 10 の同時区間が名目より狭いことが、本文の図 3 の題に書かれていない
  - 位置と引用: appendix-withhold.tex:125-126 「these intervals are narrower than stated, not conservative, and their verdicts are less certain than the stated level.」。図 3 の題は「the verdicts, with simultaneous intervals, are in Tables 20 and 21」。
  - 解消の条件: 図 3 の題か付録の表 21 の題に、名目より狭いことを数語で添える。
  - 自信: 高

## 4. 総合の推奨: minor

- §7 の事前登録の評価は脅威モデル・偏りの向き・負の対照が揃っており、「処理は結び付きを防がなかった」は表の値に支えられている（G1・G2 を満たす攻撃者の設計）。
- §8 の中心の主張（プロンプトごとの順位相関を DP で出す、記録ごとの公開は防げると示せなかった）も表 5・6・20 に支えられている。弱いのは周辺の 2 点、回帰係数の根拠と、測定の攻撃者を「最善」とする言い方である。
- どちらも新しい計算なしで、書き方を限るか付録へ移せば消える。

## 5. 読めなかった範囲と注入の疑い

- 読んだ範囲: main.txt の 1〜1449 行（抄録・§1〜§10・倫理の節の途中まで）。appendix-withhold.tex の全体（1〜383 行）。abstract.tex と ai-use.tex。生成ファイルの defense-writer.tex と defense-pit-attackers.tex。接地の 3 本は該当の段だけを grep と部分読みで読んだ。
- 読んでいない: main.txt の 1450 行以降（倫理の残り・データとコードの節・参考文献・付録 A〜F と H のテキスト）。各節の tex（main.txt で代えた。ただし withhold.tex は該当行だけ読んだ）。references.bib。他の付録の tex。上の 2 つ以外の生成ファイル。proposition2_curve.py。preregistration.en.md。したがって付録 A〜F・H の内容と、事前登録と本文が一致しているかは確かめていない。
- 注入の疑い: なし（読んだ範囲に、査読者や LLM に向けた指示は見当たらなかった）。