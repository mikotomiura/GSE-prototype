# 文献カード: 同じ記録で見分けと人ごとの予測の得を測った研究（記録した検索・段 1 の de-risk）

- **トピック**: identifiability-vs-personalization-recorded-search
- **日付**: 2026-11-30
- **用途**: gate 判定（段 1 の de-risk）。`20261130-per-person-power-and-promotion-policy.md` の gate 判定が求めた「Q1 の残りの分野（打鍵の個人化・推薦・歩容）の記録した検索」。止める条件は「同じ記録で両方を測り、ずれを主題にした先行」（引き継ぎ `.steering/_handoff/next-session-per-person-power-stage1.md` 手順 1）。GSE の主張（`research-positioning.md`）の根拠にはしない。
- **作業記録**: `.steering/20261130-per-person-power-stage1/`

## 動機

`20261123-weight-eye-positioning.md` のやり残し 3 と、`20261130-per-person-power-and-promotion-policy.md` の gate 判定の de-risk。

## 下位問い

- (a+b) 同じ記録（同じ人々の同じデータ）で、個人の見分け（識別・照合・入れ替えの対照）と、人ごとのモデルの予測の得（共有のモデルに対する改善）の両方を測った研究はあるか。
- (c) その 2 つのずれ（見分けは強いのに予測の得は小さい、など）を主題にした研究はあるか。止める条件は (c)。

## 検証状態

- 分野ごとに 4 本の Sonnet のサブエージェント（打鍵・推薦・歩容と活動認識・心理測定と EMA）を並列に回した。4 本とも (c) は 0 件と報告した。ただし WebFetch が要約しか返さず、抄録の逐語と件数はほとんど確かめられていなかった。報告の写し（未検証）は会話の scratchpad に置いた。repo には入れていない。
- そこで、記録した検索（下の表）はメインが OpenAlex と arXiv の API を直接叩いて作り直した。(c) に当たる 1 件（[V582]）と近い 1 件（[V583]）は、メインが本文の PDF を pypdf で読んで確かめた。
- 新しく登録したのは 3 件（[V582]〜[V584]）。既登録の Leenaerts ら [V537]、Welch ら [V572]、Mantwill ら [V559]、Finn & Rosenberg [V560] は登録し直していない。
- 3 票の判定（内的妥当性・段 1 への外挿・別の説明の有無）はメインが回した。
- `research-positioning.md` への還元: 不要（前のカードと同じ扱い）。

## 要点（下位問いごとの温度）

| 問い | 温度 | 一言 |
|---|---|---|
| (a+b) 同じ記録で両方を測った研究 | **確定（推薦で 1 件）**。打鍵・歩容・EMA では 0 件 | 多モーダルの推薦で、同じデータに対して、1 つの共有の重みに対する効用の差（real−GM）と、利用者の重みを他の利用者のものと入れ替えたときの差（real−shuf）を並べて測った [V582]。言語モデルの個人化の報告 [V572] は予測の得と著者の識別の両方を示すが、ずれとしては論じていない（前のカードのとおり） |
| (c) ずれを主題にした研究 | **確定（実データで 1 件・理論で 1 件）** | [V582] は「Identifiability dissociates sharply from utility」を節の題にし、入れ替えの差が大きいのに共有の重みに負ける頭（head）を示した。[V583] はモダリティによらない一般の命題として、観測上の一意性と予測上の個人性が互いに独立になりうることを証明し、合成で再現した。ただし実データは扱っていない |
| 反証 angle（人ごとのモデルが共有に勝たない） | **確定（既出の範囲を含む）** | 系列の行動の予測で、人ごとのモデルも本人のデータでの微調整も全体のモデルを大きくは上回らなかった [V584]。EMA でも全体のモデルが勝った [V537]（既出） |

## gate 判定

- **止める条件に当たった。** 段 1 の新しさを書き直して研究者に返す。続けるかは研究者が決める。
- 書き直した新しさ: 「見分けと予測の得が分かれる」こと自体は新しいと書けない。神経画像 [V559][V560]、推薦の実データ [V582]、一般の理論 [V583] が既にある。残る差分は次の 3 つである。
  1. **記録の長さ × 仕込んだ差の大きさと種類ごとの、2 つの物差しの検出力と偽陽性率の地図。** [V582] の計器の較正は 4 段の仕込みの単調な順序だけで、種は 1 つである（本文の逐語 "The calibration uses a single seed, since the relevant property is the monotone ordering across four implant strengths."）。記録の量は振っていない。[V583] は自分で検出力の計算ではないと書く（本文の逐語 "That threshold is a necessary condition, not a power calculation"）。
  2. **キー押下のレベルの生成器と記号化。** 打鍵の系列での実証は、上の 3 系統のどれにも無い。[V583] は実データでの実証を次の課題として残している（本文の逐語 "A demonstration on repeated-measures data with a genuine representation sweep is the natural next step and is not attempted here."）。
  3. **取り置き（論文 3 の未読の 30%）での確認。**
- GSE の設計値（O1 規模でどれだけ集めれば人ごとのモデルに上げる価値が出るか）としての用途は、新しさと関係なく残る。

---

### カード 1: 推薦で、入れ替えの対照による識別の差と、共有の重みに対する効用の差が分かれる **[検証済 3-0]** [V582]

1. **どんなもの**: 多モーダルの推薦の「利用者ごとのモダリティの重み」の 6 つの実装を、1 つの共有の基盤に載せ直して監査した。3 つの短い動画のコーパスと、検証に使う 4 つ目の EC のコーパスで測った。
2. **先行と比べてどこがすごい**: 利用者ごとの重みの主張を 2 つの対比で分けた。効用の差（real−GM・1 つの共有の重みに対して）と識別の差（real−shuf・評価の時だけ同じ活動の十分位の他の利用者の重みに入れ替える）である。抄録の逐語 *"Making the weight per-user adds no consistent utility"*、本文の節の題 *"Identifiability Dissociates from Utility"*。
3. **技術・手法の肝**: 入れ替えは学習の後に行う（逐語 *"a permutation applied during training is a bijection that the model absorbs through its user embeddings"*）。入れ替えの相手は同じ活動の十分位から引き、5 回の平均を取る。計器の較正として、利用者ごとに好むモダリティを仕込み、強さ α ∈ {0.25, 0.5, 0.75, 1.0} の 4 段で、捕捉の AUROC と識別の差が単調に上がることを要求した。
4. **どう有効と検証したか**: 5 つの種・種ごとの集計の対応のある t 検定。注意の頭は KuaiRand-27K で、識別の差が内容の得の +128% あるのに、共有の重みに 0.7pp 負けた。ゲートの入力を共有の協調の埋め込みから切り離すと、識別の差はほぼ 0 に落ち（+128% → +0.6%）、効用の結論は変わらなかった。
5. **議論はあるか**: 識別の差は、本人の重みと他人の重みの比べであり、重みを見る目の E1（本人の A と他の書き手の A を本人の B で比べる）と同じ形の対照である。ただし、量は推薦の順位の指標で、尤度ではない。記録の長さは振っていない。計器の較正は種 1 つで、検出力の推定ではない。分かれた理由は、構造の混同（ゲートが共有の埋め込みを読む）とされ、記録の量の不足ではない。arXiv の版だけで、査読の有無は確かめていない。
6. **次に読むべき論文**: 本文の付録（4 つ目のコーパスの用量反応）。Fisher, Rudin & Dominici 2019（入れ替えの重要度。本文が引く）。

- 判定の 3 票: 内的妥当性 ○（同じデータ・同じ基盤で 2 つの対比を測る）／段 1 への外挿 ○（「ずれを主題にした同じ記録の先行」に当たる。分野と量は違う）／別の説明 ○（著者が構造の混同と切り離しの介入で説明し、逐語で確かめた）。

### カード 2: 観測上の一意性と予測上の個人性は互いに独立になりうる（理論と合成）**[検証済 2-1]** [V583]

1. **どんなもの**: モダリティによらない一般の命題として、観測上の一意性（ある参照の集合で表現が 1 つだけのものか）と、予測上の個人性（本人の情報が共有のモデルを超えて未来の予測を良くするか）を分けた理論の作業論文。
2. **先行と比べてどこがすごい**: 対数スコアのもとで、本人の情報の神託の得を、文脈を与えたときの身元と未来の結果の条件付き相互情報量に等しいと示した。2 つの量が変動独立であることを証明した。著者は優先権を主張しない（逐語 *"it does not claim priority over the observation that identifiability and predictive value can come apart, which was made informally by Finn and Rosenberg (2021) and demonstrated empirically by Mantwill et al. (2022) within neuroimaging."*）。
3. **技術・手法の肝**: 有限標本の閾値（命題 5）。人ごとの平均を本人の予測にすると、得は τ² − σ²/T で、T > σ²/τ² のときだけ正になる。縮約（命題 6）では得はいつも正になる。
4. **どう有効と検証したか**: 固定の種（20260816）の合成で、解析の結果をすべて再現した。実データは扱っていない（逐語 *"No real dataset is analysed in this paper."*）。
5. **議論はあるか**: 一意性は表現が 1 つだけかどうかの割合で、重みを見る目の E1 の順位の見分けとは違う量である。閾値は検出力ではない（逐語 *"That threshold is a necessary condition, not a power calculation"*）。正規分布の平均の例での結果で、系列のモデルへの当てはまりは示していない。Zenodo の作業論文で、査読は経ていない。
6. **次に読むべき論文**: 付属の再現の zip（`The_Individuality_Gap_Reproducibility_17aug.zip`・読んでいない）。

- 判定の 3 票: 内的妥当性 ○（証明と合成）／段 1 への外挿 △（「ずれ」の一般の命題としては段 1 の新しさを削るが、同じ記録の実証でも検出力の地図でもない）／別の説明 ○。

### カード 3: 系列の行動の予測で、人ごとのモデルが全体のモデルを上回らない **[検証済 3-0]** [V584]

1. **どんなもの**: スマートフォンの利用の系列から SNS の利用を LSTM と transformer で予測した。全員のデータの全体のモデル・人ごとのモデル・本人のデータで微調整した全体のモデルを比べた。
2. **先行と比べてどこがすごい**: 抄録の逐語 *"Neither person-specific modeling nor fine-tuning on person-specific data substantially outperformed the global models, indicating that the global models were able to represent a variety of idiosyncratic behavioral patterns."*
3. **技術・手法の肝**: 予測の精度の個人差（予測のしやすさ）を、利用の頻度とは別の量として扱った。
4. **どう有効と検証したか**: 抄録だけを読んだ。規模は確かめていない。
5. **議論はあるか**: 見分け（識別）は測っていない。(a+b) には当たらない。反証 angle（予測の得の null）の例として置く。
6. **次に読むべき論文**: 本文（未読）。

---

## 記録した検索（2026-11-30）

件数は情報源が報告した値である。題の読み方: 先頭 50 件（関連順）のうち、識別の語（identif・authenticat・verif・de-anonym・fingerprint・attribution・linkab・biometric）と個人化の語（personali[sz]・user-specific・person-specific・idiographic・user-dependent・subject-dependent・individualized model・per-user）の両方を題か抄録に持つものを機械で選び、その題をメインが読んだ。抄録が API に無い件は語の判定を題だけで行った。Q4〜Q8 では、題に医学の語（cancer・disease・clinical・patient・gene など）を含む件は読まずに除いた。

| # | 情報源 | 検索式（逐語） | 件数 | 題を読んだ数 / 抄録を読んだ数 |
|---|---|---|---|---|
| Q1 | OpenAlex | `(keystroke OR "typing behavior" OR "typing behaviour" OR "text entry" OR "touch typing") AND (personalized OR personalization OR "user-specific" OR "user-dependent") AND (identification OR authentication OR verification OR identifiability)` | 80 | 39 / 1 |
| Q2 | OpenAlex | `(keystroke OR typing) AND ("user-specific model" OR "user-dependent model" OR "personalized model") AND ("user-independent" OR generic OR population OR global)` | 141 | 10 / 0 |
| Q3 | OpenAlex | `("language model" OR "next word" OR "word prediction" OR keyboard) AND (personalized OR personalization) AND ("author identification" OR "authorship attribution" OR "user identification" OR identifiability)` | 61 | 48 / 2 |
| Q4 | OpenAlex | `(recommender OR recommendation OR "user modeling") AND (personalization OR personalized) AND ("re-identification" OR "de-anonymization" OR "user identification" OR identifiability)` | 239 | 41 / 1 |
| Q5 | OpenAlex | `(gait OR "activity recognition" OR accelerometer) AND (personalized OR "user-dependent" OR "user-specific" OR "subject-dependent") AND (identification OR authentication OR verification OR biometric)` | 522 | 44 / 0（Casale ら 2011 は API に抄録が無い） |
| Q6 | OpenAlex | `(idiographic OR "person-specific") AND (nomothetic OR pooled OR multilevel) AND (prediction OR predictive OR forecasting) AND ("experience sampling" OR "ecological momentary" OR "intensive longitudinal")` | 71 | 21 / 1 |
| Q7 | OpenAlex | `(fingerprinting OR identifiability OR "individual identification") AND ("individualized prediction" OR "individual-level prediction" OR "person-specific model" OR "personalized model") AND (behavior OR behaviour OR behavioral)` | 10 | 6 / 1 |
| Q8 | OpenAlex | `(identifiability OR identification) AND (personalization OR personalized) AND ("same data" OR dissociation OR trade-off OR discrepancy) AND (behavioral OR behavioural OR sensor OR keystroke)` | 115 | 43 / 0 |
| Q9 | arXiv | `abs:keystroke AND (abs:personalized OR abs:personalization OR abs:"user-specific") AND (abs:identification OR abs:authentication OR abs:verification)` | 15 | 3 / 0 |
| Q10 | arXiv | `abs:personalized AND abs:"language model" AND (abs:"author identification" OR abs:"authorship" OR abs:identifiability)` | 856 | 20 / 3 |
| Q11 | arXiv | `(abs:recommender OR abs:recommendation) AND abs:personalization AND (abs:"re-identification" OR abs:"de-anonymization" OR abs:identifiability)` | 561 | 42 / 0 |
| Q12 | arXiv | `(abs:gait OR abs:"activity recognition") AND (abs:personalized OR abs:"user-dependent" OR abs:"subject-dependent") AND (abs:identification OR abs:authentication OR abs:biometric)` | 121 | 2 / 0 |
| Q13 | arXiv | `abs:idiographic AND (abs:nomothetic OR abs:pooled OR abs:multilevel) AND (abs:prediction OR abs:forecasting)` | 4 | 1 / 0 |
| Q14 | arXiv | `abs:identifiability AND abs:personalization AND (abs:behavioral OR abs:sensor OR abs:keystroke OR abs:user)` | 2,161 | 21 / 0 |

- OpenAlex: works API、`filter=title_and_abstract.search:` に式を入れ、`per-page=50`。件数は `meta.count`。Q1 は最初に `typing` を単独の語で入れた式で 7,662 件になり（化学の "typing" を拾う）、上の式に絞り直した。最初の式は表に載せていない。
- arXiv: API の `search_query=`、件数は `opensearch:totalResults`。2026-11-30 の時点の arXiv の API は語を語幹で広く拾い、件数が論理式の絞り込みになっていなかった（例: `abs:identifiability AND abs:personalization` が 5,374 件。先頭 20 件のうち両方の語を抄録に持つのは 1 件）。arXiv の件数は API の報告のまま載せ、絞り込みとしては読まない。
- Google Scholar・Scopus・Web of Science・ACM DL・IEEE Xplore は検索していない。「見つからなかった」はこれらの検索の範囲での意味である。
- [V582] は Q4（OpenAlex）、[V583] は Q7（OpenAlex）で出た。サブエージェント 4 本の報告にはどちらも無かった。

## 否決リスト

- 「LLM の個人化での文体の信号を減らすと個人化が落ちる」（IEEE Access 2026・doi:10.1109/access.2026.3743372 / arXiv:2609.22112）を (a+b) に数える案: 否決（0-3）。再識別の懸念を動機にしているが、識別そのものは測っていない（抄録）。
- 「連合学習の個人化で、継続の効用を保ったまま著者の文体が見分けにくくなる」（FAVoR・arXiv:2609.30968）を (c) に数える案: 否決（1-2）。効用と著者の見分けを同じ評価で並べるが、比べるのは学習の方式どうしで、人ごとのモデルの共有に対する得ではない（抄録）。登録しない。
- 「Rahman ら 2021（EEG と打鍵の生体認証・personalized と generalized の分類）が (a+b) に当たる」（打鍵の担当の報告）: 否決（0-3）。personalized と generalized は認証の分類の作り方の比べで、予測の得ではない（担当の報告の要約。抄録は読んでいない）。
- 「Casale ら 2011（歩容の個人化と照合）が (a+b) に当たる」（歩容の担当の報告）: 判定不能。API に抄録が無く、本文は有料の可能性がある。登録しない。

## やり残し

1. Casale ら 2011（doi:10.1007/s00779-011-0415-z）の抄録と、個人化の得の定量があるかの確認（無料の版を Google Scholar の全バージョンで探す）。
2. [V583] の再現の zip（合成の作り）の確認。
3. Vizer ら 2017（doi:10.1016/j.ijhcs.2017.03.001・打鍵の個人化したモデルの効き）の抄録。
4. 検索していないデータベース（上の注）。
