# 文献カード: 人ごとのモデルの検出力と予測で、必要な記録の長さを比べた研究（段 1 の論文の新しさの比べ）

- **トピック**: per-person-power-vs-prediction-length
- **日付**: 2026-12-15
- **用途**: 設計根拠の補強（段 1 の論文の序論と C1 の「何に比べて新しいか」）。GSE の主張（`research-positioning.md`）の根拠にはしない。
- **作業記録**: `.steering/20261215-per-person-power-paper/`（判断 4・5・6）

## 動機

`.steering/20261215-per-person-power-paper/decisions.md` 判断 4（Q15〜Q19 は記録した検索の 1 ラウンドではない）と判断 5（`20261130-identifiability-vs-personalization-recorded-search.md` のやり残し 1〜4）。11-30 の検索は「見分けと予測のずれ」を探したもので、新しさの本体である「人ごとのモデルの検出力・必要な記録の長さ」の先行を探していなかった。

## 下位問い

- (A) 人ごとのモデルについて、必要な記録の長さを、検出力の分析と予測の精度の分析で比べた研究はあるか。特に (A-ii) 人と人の間の見分け（個人差の検出）と、人ごとのモデルが共有のモデルに予測で勝つことの両方の検出力や必要な長さを、同じ枠で比べた研究はあるか。
- (B) 打鍵や行動の記録で、個人差を検出する検出力や、見分けに要る量・人ごとのモデルが共有に勝つのに要る量を測った研究はあるか。特に (B3) その 2 つを同じデータで測った研究はあるか。
- 反証の angle (C): 機械学習の個人化・脳の接続の指紋・EMA で、データ量 × 差の大きさ × 種類の格子で、見分けと予測の得の 2 つの検定の検出力と偽陽性率を同じ複製で比べた研究（見つかれば段 1 の新しさを崩す）。

## 検証状態

- angle ごとに Sonnet のサブエージェントを 3 本（A: 心理測定の idiographic の検出力と予測の精度・B: 打鍵と行動の記録・C: 反証側〔機械学習の個人化・脳の指紋・EMA〕）並列に回した。A は OpenAlex で 16 本（4 本の被引用と Revol 2024 の参考文献 74 件の辿りを含む）、B は OpenAlex と Semantic Scholar で 6 本、C は OpenAlex・arXiv で 20 本余り（Semantic Scholar は 429・Google Scholar は人間確認で取れず）。B は抄録の逐語を返せなかった（WebFetch の要約のため）。
- メインが直接確かめたこと: 新しく登録した 5 件と既登録の [V577]・[V637]・[V638] の抄録を OpenAlex・Semantic Scholar・arXiv の API の JSON から逐語で取った。[V583] の再現の zip を Zenodo から取り（md5 は Zenodo の記載 6ace975a… と一致・SHA-256 b6dff0ff…）、中身を読んだ（下のカード 6）。Google Scholar を Chrome で 5 本引いた（下の記録した検索）。
- 新しく登録したのは 5 件（[V639]〜[V643]）。既登録の [V636]〜[V638]・[V105]・[V577]・[V103]・[V250]・[V561] は登録し直していない。
- 3 票の判定（内的妥当性・段 1 の論文への外挿・別の説明の有無）はメインが回した。
- `research-positioning.md` への還元: 不要（段 1 の論文の新しさの比べで、GSE の主張ではない）。

## 要点（下位問いごとの温度）

| 問い | 温度 | 一言 |
|---|---|---|
| (A) 1 人の中の母数で、検出力と予測の精度の推奨の長さを比べた研究 | **確定** | Revol ら [V636]（本文を読んだ）と Zhang ら [V637] が、1 人ごとの VAR で 2 つの分析を並べ、推奨の範囲が違うことを示した |
| (A-ii) 見分けと人ごとの予測の得の両方の検出力・必要な長さを同じ枠で比べた研究 | **判定不能（調べた範囲で 0 件）** | 最も近いのは、人ごとと多水準のモデルの予測の比べ（[V638]・[V577]）と、異質性に合わせて縮める予測（[V643]）で、どれも見分けの検出力を測らない |
| (B) 打鍵で見分けに要る量 | **確定** | 自由文の認証は数百の打鍵の単位で議論されている（[V642]・[V250]） |
| (B) 打鍵で人ごとのモデルが共有に勝つのに要る量 | **判定不能（0 件）** | 人ごとと共有の比べ [V641] はあるが、本人のデータの量を振っていない |
| (B3) 打鍵で 2 つを同じデータで測った研究 | **判定不能（0 件）** | 11-30 の検索（Q1〜Q14）と合わせて 0 件 |
| (C) 反証: 同じ複製・同じ格子で 2 つの検定の検出力と偽陽性率を比べた研究 | **判定不能（0 件）** | 個人化の得の検定 [V639]（介入の方策）と、記録の長さと予測の精度の関係 [V640]（人の間の表現型の予測）が一部近いが、どちらも見分けとの比べではない |

## gate 判定（用途は設計根拠の補強）

- 段 1 の論文の C1 の新しさ（2 つの既存の検定の検出力の地図・記録の長さ × 差の大きさ × 種類・同じ複製・キー押下のレベルの差）を崩す研究は、調べた範囲で見つからなかった。
- 序論の比べの相手は 3 つの系統になる: (1) 見分けと予測の得が分かれることの先行（[V559][V560][V582][V583]・既出）、(2) 1 人の中の母数で検出力と予測の精度の推奨が分かれることの先行（[V636][V637]、関連 [V105]）、(3) 人ごとと共有（多水準）のモデルの予測の比べが記録の長さと異質性に依ることの先行（[V638][V577]、関連 [V643]）。加えて、打鍵の見分けは少ない打鍵で成り立つこと（[V642][V250]）を背景に置く。
- outline の C1 の「Compared with」に (3) と打鍵の見分けの量を足す（判断 6）。

---

### カード 1: 1 人ごとの VAR で、検出力の分析と予測の精度の分析は推奨の長さが違う **[検証済 3-0]** [V636][V637]

1. **どんなもの**: 1 人ごとの VAR(1) の測定回数の計画を、効果を検出する検出力の分析と、その人の未見のデータの予測の精度の分析（PAA）の 2 通りで行う提案 [V636]。同じ 2 つを idiographic な時間のネットワークの質の点検に当て、既存の研究の時点の数を振り返った [V637]。
2. **先行と比べてどこがすごい**: 検出力だけで長さを決める慣行に対して、予測の側の基準を足した。[V636] の抄録の逐語 *"The range of recommended sample sizes is smaller for predictive accuracy analysis than for power analysis."*。
3. **技術・手法の肝**: 母数を固定した生成でシミュレーションし、長さごとに検出力と予測の誤差を測る。
4. **どう有効と検証したか**: シミュレーションと既存の研究の振り返り（[V637] の抄録 *"Results confirmed the observation that the sample sizes in past network studies are often insufficient"*）。
5. **議論はあるか**: どちらも 1 人の中の母数の検出と、その人の予測の精度であり、人と人の間の見分けでも、共有のモデルに対する得でもない。[V636] は多水準への拡張を今後とする（references の逐語）。段 1 の論文との違いは、比べる 2 つの量の種類（人の間の見分けと人ごとの得）と、差の植え方（キー押下のレベル）である。
6. **次に読むべき論文**: [V637] の本文（未読）。

- 判定の 3 票: 内的妥当性 ○／段 1 の論文への外挿 ○（「2 つの物差しで必要な長さが分かれる」ことの最も近い先行）／別の説明 ○。

### カード 2: 人ごとと多水準のモデルの予測の比べは、記録の長さと異質性に依る **[検証済 2-1]** [V638][V577][V643]

1. **どんなもの**: 人ごとと多水準の AR の推定の精度と予測の誤差をシミュレーションで比べた [V638]。1 人あたりの測定回数・人数・変数の数・同時の共線性・個人差の分布の形を振り、多水準の VAR(1) の予測の精度を調べた [V577]。複数の人の VAR を罰則つきで同時に推定する方法 [V643]。
2. **先行と比べてどこがすごい**: [V638] の抄録 *"In these cases, the PS approach is preferable, given sufficient measurement occasions (T ≥ 50)."*。[V577] の抄録 *"multilevel VAR(1) models with random effects have a better predictive performance than person-specific VAR(1) models when the sample includes groups of individuals that share similar dynamics."*。
3. **技術・手法の肝**: 生成の母数の異質性を設計の要因にして、予測の誤差を比べる。
4. **どう有効と検証したか**: シミュレーション（抄録の範囲）。
5. **議論はあるか**: 予測の側だけで、人の間の見分けの検出力を測らない。予測の比べは誤差の大きさで、得が 0 でないかの検定の検出力と偽陽性率ではない。3 本とも本文は読んでいない（留保の 1 票）。
6. **次に読むべき論文**: [V577] の本文（無料の版は KU Leuven の Lirias）。

- 判定の 3 票: 内的妥当性 ○／段 1 の論文への外挿 △（人ごとの得が記録の長さに依ることの先行だが、検出の地図ではない）／別の説明 ○。

### カード 3: 打鍵の見分けは少ない打鍵で成り立つが、人ごとのモデルの得に要る量は測られていない **[検証済 3-0]** [V642][V250][V641]

1. **どんなもの**: 自由文の打鍵の認証に要る量を減らした手法 [V642]。大規模な自由文の打鍵の識別 [V250]。打鍵と言語の特徴で認知の負荷を見分ける人ごとのモデルと共有のモデルの比べ [V641]。
2. **先行と比べてどこがすごい**: [V642] の抄録 *"Keystroke dynamics systems on free-text data have previously required 500 or more characters to achieve reasonable performance."*、100 と 200 の digraph で EER 9.7% と 7.8%。[V641] の抄録 *"The AUCs for personalized models ranged from 0.679 to 0.953 (Mean=0.826, SD=0.085), significantly higher than chance (p < 0.0001) and the 0.714 AUC for the generic model (p=0.002)."*。
3. **技術・手法の肝**: 見分けは打鍵の時間の特徴（digraph など）とキーの区分を使う。[V641] は人ごとに特徴を選ぶ。
4. **どう有効と検証したか**: 公開のデータでの EER（[V642]）、9 人の人ごとのモデルと 20 人の共有のモデル（[V641]）。
5. **議論はあるか**: 見分けに要る量と、人ごとのモデルが共有に勝つのに要る量を同じデータで測った研究は 0 件（B3）。[V641] は本人のデータの量を振っていない。段 1 の記号化は押下の時刻とキーの区分だけで、digraph の時間を持たないので、[V642] の量の数を段 1 の地図の長さと並べない。
6. **次に読むべき論文**: Acien ら 2020（IJCB・TypeNet の会議版・doi:10.1109/IJCB48548.2020.9304908・登録はしていない）の抄録の逐語 *"TypeNet obtains an equal error rate of 4.8% using only 5 enrollment sequences and 1 test sequence per user with 50 keystrokes per sequence"*（雑誌版は [V250]）。

- 判定の 3 票: 内的妥当性 ○／外挿 ○（背景として）／別の説明 ○。

### カード 4: 1 人あたりの記録の長さと予測の精度（脳の画像）**[検証済 2-1]** [V640]

1. **どんなもの**: 1 人あたりのスキャン時間と人数で、人の間の表現型の予測の精度がどう変わるかの理論モデルと 9 つのデータでの照合。
2. **先行と比べてどこがすごい**: 抄録の逐語 *"individual-level phenotypic prediction accuracy increases with sample size and total scan duration (sample size × scan time per participant)"*。
3. **技術・手法の肝**: 総スキャン時間の対数に対する精度の曲線。
4. **どう有効と検証したか**: 76 の表現型で R² = 0.89（抄録）。
5. **議論はあるか**: 予測は人の間の表現型（行動の得点など）の予測で、人ごとのモデルの得ではない。見分け（指紋）との比べも検出力もない（抄録の範囲・留保の 1 票）。神経画像の識別と予測の関係の総説（Ramduny & Kelly 2024/2025・Neuropsychopharmacology・doi:10.1038/s41386-024-01962-8）は抄録が API に無く、読んでいない（登録しない）。
6. **次に読むべき論文**: Ramduny & Kelly の本文（PMC11525788）。

- 判定の 3 票: 内的妥当性 ○／外挿 △（記録の長さの軸の先行だが、比べる量が違う）／別の説明 ○。

### カード 5: 個人化の得の仮説検定（介入の方策）**[検証済 3-0]** [V639]

1. **どんなもの**: 過去のデータから、個人化した介入の方策が最良の単一の介入を上回るかを検定する方法。
2. **先行と比べてどこがすごい**: 抄録の逐語 *"The test maintains strict type-I error control while achieving asymptotic normality with the minimal possible variance under specified conditions."*。
3. **技術・手法の肝**: 方策の価値の差の検定。
4. **どう有効と検証したか**: 職業訓練・うつの治療・教育・推薦のデータ（抄録）。
5. **議論はあるか**: 得が 0 でないかの検定と type I の誤りを扱う点で段 1 の予測の物差しに近いが、介入の方策の比べで、系列の予測の人ごとのモデルではなく、見分けとの比べも記録の長さの格子もない。
6. **次に読むべき論文**: 本文（未読）。

- 判定の 3 票: 内的妥当性 ○／外挿 ○（「個人化の得を検定する」先行として関連研究に置ける）／別の説明 ○。

### カード 6: [V583] の合成は検定を持たず、記録の長さを差のある条件で振っていない **[検証済 3-0]** [V583]

（やり残し 2 を閉じる。メインが zip を読んだ）

1. **どんなもの**: [V583] の再現の包み `The_Individuality_Gap_Reproducibility_17aug.zip`（README・`code/simulations.py`・`code/verify_results.py`・`data/*.csv`）。
2. **先行と比べてどこがすごい**: README の逐語 *"No external empirical dataset is required."*。命題と定理を数値で確かめる 13 の検査を持つ。
3. **技術・手法の肝**: 人ごとの平均を持つ正規分布の合成（n = 2,000・T = 8・σ = 1）で、一意の割合（格子の幅を振る）と、素朴な得・縮約の得・神託の得の平均を出す。
4. **どう有効と検証したか**: 異質性の掃引（`heterogeneity_sweep.csv`）は τ ∈ {0, 0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0} で T = 8 に固定。T を振るのは帰無（τ = 0）の `null_simulation.csv` の T ∈ {1, 2, 4, 8, 16} だけ。`simulations.py` に検定・p 値・置換・棄却の語は無い（"power"・"p-value"・"permut"・"reject" の出現 0）。
5. **議論はあるか**: 合成は得の期待値と一意の割合を出すもので、検定の検出力と偽陽性率でも、差のある条件での記録の長さの格子でもない。段 1 の論文の C1 の「Adam 2026 は検出力の計算ではないと自分で書く」を、コードの範囲でも確かめた。
6. **次に読むべき論文**: なし。

- 判定の 3 票: 内的妥当性 ○（一次のコードとデータ）／外挿 ○／別の説明 ○。

---

## 記録した検索（2026-12-15）

サブエージェントの検索（件数は情報源の報告の値）と、メインの Google Scholar の検索。サブエージェントの検索式と件数の全部は、各報告の表のとおり（A: 16 本・B: 6 本・C: 20 本余り）。ここには結論を動かす検索だけを載せる。

| # | 情報源 | 検索式（逐語） | 件数 | 題を読んだ / 抄録を読んだ |
|---|---|---|---|---|
| A1 | OpenAlex | `cites:W4396733461\|W4416527165`（[V636]・[V637] の被引用） | 23 | 11 / 0 |
| A2 | OpenAlex | `cites:W2589321882`（[V638] の被引用） | 55 | 18 / 0 |
| A3 | OpenAlex | `cites:W4396733461\|W4416527165\|W2589321882\|W4225594736` ＋ `title_and_abstract.search:prediction OR forecasting OR out-of-sample OR cross-validation` | 34 | 34 / 8 |
| A5 | OpenAlex | `cites:W4396733461\|W4416527165` ＋ `title_and_abstract.search:power OR sample size OR time points` | 10 | 10 / 1 |
| A16 | OpenAlex | [V636] の参考文献（`referenced_works`） | 74 | 約 60 / 2 |
| B1 | OpenAlex | `title_and_abstract.search:keystroke dynamics free text number of keystrokes` | 28 | 20 / 0 |
| B6 | OpenAlex | `(keystroke OR typing OR "smartphone typing") AND (personalized OR "person-specific" OR "within-subject") AND (generalized OR "between-subject" OR "population" OR "generic")` | 不明（先頭だけ） | 14 / 0 |
| C4 | OpenAlex | `cites:W3172352075`（[V560] の被引用） | 90 | 約 80 / 約 8 |
| C10 | OpenAlex | `cites:W4412479018`（[V640] の被引用） | 128 | 40 / 0 |
| C18 | arXiv | `abs:"personalization gain"` | 33 | 10 / 10 |
| C19 | arXiv | `abs:"benefit of personalization" AND abs:"data"` | 17 | 10 / 10 |
| G1 | Google Scholar | `"power analysis" "predictive accuracy" person-specific pooled model identification` | 約 44 | 10 / 0 |
| G2 | Google Scholar | `keystroke "per-user" OR "user-specific" model "amount of data" identification personalization gain` | 約 2,760 | 10 / 0 |
| G3 | Google Scholar | `"identifiability" "personalization" simulation "statistical power" "false positive" individual differences` | 約 37 | 10 / 0 |
| G4 | Google Scholar | `fingerprinting "behavioral prediction" "scan duration" identification accuracy simulation` | 約 49 | 10 / 0 |
| G5 | Google Scholar | `"person-specific" "pooled" "number of time points" "statistical power" "predictive accuracy" simulation` | 4 | 4 / 0 |

- Google Scholar は 2026-12-15 に Chrome で引いた（人間確認は出なかった）。題を読んで、(A-ii)・(B3)・(C) に当たりうるものは無かった。G1 で Soyster, Ashlock & Fisher 2022（*Psychology of Addictive Behaviors*・共有と人ごとの機械学習のモデルの「並行の効用」）が出たが、抄録を読んでいない（登録しない）。
- Scopus・Web of Science・ACM DL・IEEE Xplore は検索していない（有料・memory の決まり）。「見つからなかった」はこれらの検索の範囲での意味である。
- 投稿の前に、2026-11-30 以降の新しい先行を Q1〜Q19 と G1〜G5 で引き直す（判断 5）。

## 否決リスト

- 「Li & Brunskill 2026 [V639] が段 1 の論文の C1 を崩す」（C の報告で「一部崩す」）: 否決（0-3）。個人化の得の検定ではあるが、介入の方策の比べで、見分けとの比べ・記録の長さ × 差の大きさの格子・同じ複製の比べがない（抄録）。
- 「Ooi ら 2025 [V640] が段 1 の論文の C1 を崩す」（C の報告で「一部崩す」）: 否決（0-3）。記録の長さの軸を持つが、人の間の表現型の予測の精度で、人ごとのモデルの得でも見分けでもない（抄録）。
- 「Vale ら 2026（bioRxiv・スキャン長 × 参加者数で指紋の信頼性）が C1 を崩す」（C の報告で「一部崩す」）: 否決（0-3）。信頼性の評価で、予測の得も検出力もない（C の報告の抄録の抜粋。DOI が一覧に出ず、メインは確かめていない・登録しない）。
- 「Vizer & Sears 2017 [V641] で、人ごとのモデルが共有に負ける人がいる」（B の報告の推測）: 判定不能。抄録は範囲（0.679〜0.953）と平均だけで、人ごとの値を示さない。カードには範囲の逐語だけを置く。
- 「Casale ら 2011（やり残し 1）が (a+b) に当たる」: 判定不能のまま。OpenAlex と Semantic Scholar の両方で抄録が無い。新しさの主張に効かない（判断 5）ので、これ以上追わない。

## やり残し

1. [V577]・[V637] の本文（無料の版がある）。序論で数値を引くなら読む。
2. Ramduny & Kelly（PMC11525788）の本文: 神経画像で識別と行動の予測の必要な長さを並べた記述があるか。
3. 投稿の前の引き直し（上の注）。
4. Casale ら 2011 は追わない（上の否決リスト）。
