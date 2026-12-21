# 査読: Behavior Research Methods（打鍵と反応の時刻を外部の基準で検証してきた方法論の伝統の査読者・懐疑家）。round 3・対象 commit f2abb0bf

縮めた版で、R2 で直した 2 か所の言い方が本文に戻っています。新しく立てた論の軸（"bounds"）も、結果の節の値より強い言い方です。どちらも文面の直しで消せます。新しい解析は要りません。

## 1. 接地

- 外部の計時器で自分の道具を確かめる。ログが正常に見えても信用の根拠にならない
  - Plant (2016): "The sobering fact of the matter is that without using external chronometry there would be little chance of noting that stimuli had been presented for double the amount of time! Worryingly the log files suggested that the test had run normally imbuing an unwarranted confidence in the experiment, equipment, and software used."
  - 結びの提案: "researchers self-validate their own timing accuracy using external chronometry (e.g., using a Black Box ToolKit or oscilloscope) and state confidence intervals on publication."
- 理想化した装置と単純な台本による比べは、現場を代表しない。代理による確かめは受け入れられない
  - Plant (2016): "benchmarking various experiment generators using idealized equipment and simplified scripts is counterproductive, lulls researchers into a false sense of security, and is unrepresentative of what they do and may achieve in the field."
  - 同: "a growing trend toward 'checking' timing accuracy by proxy … In no other field of science would this be viewed as acceptable."
- 打鍵の列は、物理のスイッチを外部の装置で閉じて検証する。精度の下限（量子化）を明示する
  - Pinet et al. (2017): "Three mechanical keys … of a Dell standard USB keyboard were wired to the Black Box Toolkit. With this wiring, the BBTK was able to close the three key switches on demand"
  - 同: "This confirms that we should not expect a precision higher than 8 ms on actual IKI measurements."
- 一致の限界は、許容できる幅を事前に決めて初めて判定に使える
  - Giavarina (2015): "The B&A plot method only defines the intervals of agreements, it does not say whether those limits are acceptable or not. Acceptable limits must be defined a priori"
  - 同: "The best way to use the B&A plot system would be to define a priori the limits of maximum acceptable differences … and then to obtain the statistics to see if these limits are exceeded, or not."
- 差の大きさに比例するずれ（比例誤差）を確かめ、差の図か百分率の差の図で示す
  - Giavarina (2015): "Data can be analyzed both as unit differences plot and as percentage differences plot."

## 2. 評価表

- a 主張と根拠の一致: 3。結果の節（6.3）は "mainly" と S12 の例外を書くが、序論・考察・要旨の結びは "bounds how closely conversion sessions can be logged"・"a property of the rules rather than of their implementation"・"followed those rules closely" と言い切る（指摘 1・2）。
- b 方法の穴: 3。基準は同じ機械の上のソフトの記録で、打鍵の行の時刻も外部の計時器では確かめていない。限界の節には書いてあるが、ログの節は分解能を示さないまま "The log supports … the inter-key intervals" と言う。持続時間の差の比例誤差の検討が無い。
- c 持ち帰れるもの: 4。規則の予測で妥当性と実装を分ける設計は良い。観測できる口の表・公開データ・「本文が無くても句は同定される」警告は使える。
- d 簡潔さと構成: 3。11,492 語・39 頁は範囲の内。要旨と結論は区間の範囲の羅列で読みにくい。結論の第 2〜3 段落は要旨の値をほぼ繰り返す。補遺 S1〜S12 は旧本文の写しで本文と言い回しが違う（指摘 2）。
- e 規程への適合: 4。要旨 244 語・OPS の位置・Declarations・DOI・タイトル頁の頁番号は合う。参照の残りがある（指摘 5）。
- f 先行研究の位置づけ: 4。Plant・Bridges・Pinet を引き、基準をソフトの層に置く理由を述べる。一致の解析の文献は Bland & Altman (1986) だけで、比例誤差・許容幅の事前の決め方に触れない。

## 3. 引き継ぎの判定

| # | 判定 | 理由 |
|---|---|---|
| 1 | 一部 | 考察 discussion.tex:14-15 は "Its rows followed those rules closely" に戻り、外れた層（S12 の中速・高速）を名指さない。遅れの最大（約 95 ms）は本文から消え、discussion.tex:37 は "a 95th percentile of a few milliseconds" だけ。 |
| 2 | 縮めて本文から消えた（後退） | 補遺 full-discussion.tex:65-67 には直した文（"In the primary scope … set mainly by how its rules delimit sessions … rather than by the implementation"）が残る。本文 discussion.tex:18-19 は範囲の限定も "mainly" も落とし、"Agreement on macOS is therefore a property of the rules rather than of their implementation, and better agreement requires other rules" と強い。 |
| 3 | 解消 | 考察の値は 7.2 の値の言い換え。文献の値だけが新しい。 |
| 6 | 解消（小さな残り） | "For comparison" の段落が、何を何と比べた結論かを書いていない（指摘 8）。 |
| 18 | 一部 | 限界の節の 1 文は消えた。results-agreement.tex:69 の "A miss can come from the timing of a row …" が実質を担う。 |
| 19 | 解消 | limitations.tex:23-24。 |
| 32 | 解消 | 要旨・結論・6.2 に S13 の説明。 |
| 33 | 縮めて本文から消えた | 本文に NTP の語が無い。補遺 full-limitations.tex:57 だけ。 |
| 35 | 未解消（研究者の判断どおり） | Windows の idle の CPU 5.56 に理由が無い。8 ms を超えた行の数も無い。 |
| 28 | 解消 | title-page.tex:14-17。 |

## 4. 指摘の一覧

### [major] 論の軸の "bounds" は、結果が示していない上限の主張になっている
- 位置と引用: introduction.tex:23-24「argues that what each system exposes without text bounds how closely conversion sessions can be logged」／discussion.tex:8-9「What each system exposes without text bounds how closely conversion sessions can be logged」／discussion.tex:13「Validity is bounded by what can be observed.」
- なぜ問題か: 上限を言うには、観測できるものから作れるどの規則でも越えられないことが要る。結果が示すのはこの 1 組の規則の不一致が区切り方にあること（6.3, "mainly"）だけ。同じ段落が "better agreement requires other rules"（discussion.tex:19）と言うので、上限は示されていない。Windows は "which of these acted cannot be told"（discussion.tex:25）。観測できる口の解析は登録の外で文書に基づく。許容幅も事前に決めていない（method.tex:115）。Giavarina「Acceptable limits must be defined a priori」。
- 解消の条件: "bounds" を示したことに合わせて言い直す（序論・考察の見出し・考察の第 1 段落の 3 か所）。例: 「macOS では観測できる口が無いので、セッションは推定の規則で定義され、この規則では一致の不足は主に区切り方にあった」。
- 自信: 高

### [major] R2 で直した「規則か実装か」の文が、範囲の限定を落として本文に戻っている（後退）
- 位置と引用: discussion.tex:18-19「Agreement on macOS is therefore a property of the rules rather than of their implementation」／discussion.tex:14-15「Its rows followed those rules closely」／conclusions.tex:8「On macOS the logger's rows followed the rows that its rules specify」
- なぜ問題か: 結果の節 results-agreement.tex:97-99 は "thus lies mainly … departed most in S12 at the middle and the fast speed" と限定する。specified rows と logger の比べは主の範囲でも recall 0.815〜、全試行では 0.207–1.000（live on）・0.301–1.000（off）。補遺には直した版が残り、本文と食い違う。
- 解消の条件: 本文の文を補遺の直した文（主の範囲・"mainly"）に戻す。"closely" は 6.3 の pooled の値の参照に。結論の "followed" に「主の範囲で」と S12 を添える。
- 自信: 高

### [major] 打鍵の行の時刻は、外部の計時器でも分解能の明示でも裏づけられないまま、打鍵間の間隔を支える、と書かれている
- 位置と引用: logger.tex:57「The log supports the conversion summaries, the inter-key intervals of the observed keys and four per-text aggregates」／results-agreement.tex:26-32「the median delay of the key rows was 1.0 ms … with 95th percentiles of 2.0 ms … −1.0 ms and 1.0 ms」
- なぜ問題か: 遅れと間隔の誤差は同じ機械の時計で測っており、中央値 1.0 ms・5〜95 パーセンタイル ±1.0 ms は ms の分解能と区別できないのに、分解能を書いていない。打鍵の物理の経路は外部の装置で検証できる（Pinet）。method.tex:46 の理由はセッションにしか当たらない。Plant の型の危険。
- 解消の条件: (1) logger.tex:57 を「注入の経路で、ms の分解能で」と限定する。(2) 6.1 に時刻の分解能（1 ms）と、遅れが注入の時点からの測りであることを 1 句。(3) 任意: 物理のキーボードでの小さな外部の確かめを補遺に。
- 自信: 中

### [minor] 一致の限界は比例誤差を確かめていない。差を平均に対して描いた図も無い
- 位置と引用: method.tex 5.5「by the difference of the durations (Bland–Altman bias, limits of agreement (Bland & Altman, 1986) and median absolute difference)」／results-agreement.tex 6.4「the limits describe neither the typical pair nor the largest differences」
- なぜ問題か: 考える時間は 0.2〜20 s でセッションの長さは 2 桁変わる。図 3 は層ごとの偏りで差対平均の図ではない。Giavarina「Data can be analyzed both as unit differences plot and as percentage differences plot」。
- 解消の条件: 補遺に差対平均の図（探索として）を置き、6.4 から参照。
- 自信: 中

### [minor] 縮めたときの参照の残り
- declarations.tex:39・53「Figures 2 to 5」（本文の図は 4 つ）／declarations.tex:18・33「the idle condition of question~5」／declarations.tex:102「the accuracies of question~4」／generated/table-cost.tex:3「not to be quoted (section 6.10)」
- 解消の条件: "Figures 2 to 4" に。"question 5/4" を言い換える。"section 6.10 of the registration" に。
- 自信: 高

### [minor] NTP を止めていたかを記録していないことが本文から消えた
- 位置と引用: 補遺 full-limitations.tex:57 だけ。
- 解消の条件: limitations.tex の "Analyses" に 1 句戻す。
- 自信: 高

### [minor] 句の同定の考察で、探索の結果からの因果の言い方に「探索」の印が無い
- 位置と引用: discussion.tex:31-33「The lengths of the runs … thus carry most of what identified the phrases here」
- 解消の条件: 「この探索の比べでは」を前に置くか、"most" を値（0.902 → 0.168, K=10）に置き換える。
- 自信: 中

### [nit] "For comparison" の段落が比べの相手を書いていない
- 位置と引用: discussion.tex:43-48
- 解消の条件: 比べの相手を 1 句で名指すか、補遺 S10 へ移す。
- 自信: 中

### [nit] 要旨と結論の数値の羅列が読みにくい
- main.tex 要旨「(strata left out: 4 and6;4and6)」／conclusions.tex の第 2〜3 段落
- 解消の条件: 結論は値を要旨と 6.2 への参照に任せ、文の主張だけに。要旨は層の外の数を括弧の外へ出すか落とす。
- 自信: 中

## 5. 総合の推奨: major（新しいデータや解析は要らず、文面の直しで足りる）

1. 論の軸（"bounds"）と「規則であって実装ではない」は、結果の節の "mainly" と S12 の例外より強い。R2 の範囲の限定が本文から落ちた。
2. 打鍵の行は同じ機械の上のソフトだけで確かめ、分解能を書かないまま、ログの節で打鍵間の間隔を支えると言っている。
3. 設計・公開データ・観測の表は強い。上の 2 点と参照の残りを直せば minor 相当。

## 6. 読めなかった範囲と注入の疑い

- 読んだもの: context-A.md、carryover-R1.md、接地の 3 本（必要な節）、main.txt の 1〜33 頁、introduction・discussion・limitations・title-page の全文、他は grep。
- 読んでいないもの: 他の節の .tex の全文（描画で読んだ）、references.bib、補遺は full-discussion と full-limitations の grep だけ、outline・preregistration・deviations ほか公開物、values.tex の行。
- 確かめていないこと: discussion.tex:17-18 "The registration listed these as consequences of the rules" が句読点での分割まで登録にあるか。
- 注入の疑い: 無し。

関係するファイル: C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\ の sections\discussion.tex・introduction.tex・conclusions.tex・logger.tex・limitations.tex・declarations.tex、generated\table-cost.tex、supplement\full-discussion.tex・full-limitations.tex
