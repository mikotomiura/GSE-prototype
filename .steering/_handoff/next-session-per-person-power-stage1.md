# 次のセッション: 段 1（合成の個人差で、見分けと予測の 2 つの物差しの検出力を測る）を GSE の補足の研究として始める

> 作成: 2026-11-30（Windows・Surface のセッション）。枝は `docs/per-person-power-survey`（`exp/gse-per-person-weight-eye` の先端 f11d86c3 から切った）。worktree は `C:\wt\per-person-power-survey`。
> 研究者の決定（2026-11-30）: 段 1 を **GSE の補足の研究の 1 つ**として始める。論文 3 の改訂には入れない。論文にするかは段 1 の結果を見てから決める。

## 入口の文（次のセッションの Claude Code に）

```
.steering/_handoff/next-session-per-person-power-stage1.md を読んで、その手順を行って。
```

（Mac なら worktree を作ってから。下の「機械」の節を先に読む。）

## 位置づけ（何のための研究か）

- 問い: 1 人あたりどれだけの記録があれば、どの大きさの個人差が、見分けの物差し（重みを見る目の E1）と予測の物差し（論文 3 の、他の人で選んだ強い共有モデルに対する人ごとの得）のそれぞれで検出できるか。2 つの物差しが同じ仕込んだ差に対してどこで分かれるか（見分けは拾うのに予測は拾わない領域）を地図にする。
- GSE にとっての用途: O1 でどれだけ集めれば人ごとのモデルに上げる価値が出るかの設計値（ADR-008 の「ラベル 20〜100 件」の見込みを、記録の長さの曲線で置き換える）。
- 主張の扱い: GSE の SSOT（`research-positioning.md`・ADR）の根拠にはまだしない。結果は `experiments/` の notes に置く。
- 段 2（この生成器の上で昇格と停止を学ぶ方策）は、研究の貢献としては行わない（下の gate 判定）。

## ここまでの状態（一次で確かめる場所）

1. **論文 3**（`papers/per-person-learning/`・枝 `docs/gse-paper3-per-person-learning`・worktree `C:\wt\gse-paper3`）: CoAuthor で、同じ構造の共有モデルに対する人ごとの 3 状態 HMM の得は最大 0.19 nats/記号だが、本人の 1 次マルコフ連鎖に全員で負ける。他の人で選んだ強い共有モデルと比べると得は k = 5・15 で約 5×10⁻⁴（平滑も他の人で選ぶと 3.4×10⁻³・5.2×10⁻³）。合成の書き手に仕込んだ 3×10⁻² までの差は確実には検出できなかった。最新は fbef3f75（補足 S14 に重みを見る目 v2 の実データを入れた・判断 5）。投稿先は `.steering/20261125-paper3-next-venue/`。
2. **重みを見る目 v2**（`experiments/20261126-per-person-weight-eye-v2/notes.md`・枝 `exp/gse-per-person-weight-eye`）: CoAuthor k = 5（主のセル）で p = 0.0005、書き手ごとの AUC_v の中央値 1.0、rank-1 0.824。CS1 は評価側の遷移が 48 しかない書き手がいて、4 セルとも量の範囲の外（下）。v2 は v1 を見てから作った探索の版。
3. **今回のサーヴェイ**（bd25d4ce・`docs/literature/20261130-per-person-power-and-promotion-policy.md`）の gate 判定:
   - 段 1: go。新しさは組み合わせだけ（キー押下のレベルの生成器・同じ仕込んだ差での 2 つの物差しの較正・取り置きでの確認）。シミュレーションによる検出力の計算（[V577][V578][V103]）と、見分けと予測の乖離という発想（[V559]）は新しいと書けない。予測の側の最も近い先行は [V577]（Lafit, Meers & Ceulemans 2022・1 人あたりの測定回数を振った人ごとと多水準の VAR の予測精度）で、必ず引く。
   - de-risk: Q1 の残りの分野（打鍵の個人化・推薦・歩容）の記録した検索を、事前登録の凍結の前に回す。
   - 段 2: 研究の貢献としては no-go。HB-PVI [V576] が実データ 47 人で、人ごとにするか・共有のままか・ラベルを買うかを EVSI で逐次に決めている。
4. **未読のデータ**: 論文 3 は各データの書き手の 3 割を分析の前に取り置き、読んでいない（作り: `experiments/20261102-public-data-landscape/conditions.md` C2。CoAuthor は `worker_id` を昇順に並べた一覧から `random.Random(20261103).sample(一覧, round(0.3 × 人数))`、一覧は `~/gse-public-data/landscape/holdout.json`。CS1 は `experiments/20261104-cs1-landscape/results/holdout_summary.json`: 2021 は 44 人中 13 人を取り置き・一覧の SHA-256 `a5a32fce…`）。重みを見る目の実データの段も取り置きを外したことを確かめている。

## 手順

### 0. 始める

- `git fetch` してから、この枝（`docs/per-person-power-survey`）の先端を確かめる。並行のセッション（Mac・HP Z2 の重みを見る目・窓の歩み）が進んでいるかを `git log origin/exp/gse-per-person-weight-eye origin/exp/gse-per-person-window-overlap -3` で見る。
- `/start-task` で `.steering/[YYYYMMDD]-per-person-power-stage1/` を作る（実装系なので必須）。requirement.md に上の「位置づけ」を、ゴールと受け入れ条件として書く。
- 読む Skill: `reproducibility-discipline`（experiments/ を作る）・`citation-ssot`・`subagent-delegation`（サーヴェイを投げる前）・`verify-before-claiming`・`data-privacy`（公開データでも書き手の ID を出さない）・`hmm-analysis`（記号化と HMM）。

### 1. de-risk: Q1 の記録した検索（実験の設計より先）

- `/literature-review` を 1 ラウンド。問いは「同じ記録で、個人の見分け（識別・照合）と、人ごとのモデルの予測の得の両方を測った研究はあるか」。分野は打鍵の個人化・推薦・歩容（と、時間があれば心理測定の信頼性と予測妥当性）。
- 論文 3 の補足 S1 の「Recorded search」と同じ作法にする: OpenAlex の works API と arXiv API で、検索式・日付・件数・題を読んだ数・抄録を読んだ数を表に残す。
- サブエージェントは Sonnet を明示し、入れ子を禁じ、締切 15 分。既出の除外には `docs/literature/20261123-weight-eye-positioning.md` と `20261130-per-person-power-and-promotion-policy.md` を必ず渡す（前回はここを渡し忘れて、11-23 のカードが既に答えていた範囲を探させた）。
- 採番はこの枝の末尾の次（[V582] から）。main は [V553] までで、[V554]〜[V581] はこの枝の系列だけにある。append はメインが直列で行う。
- 結果で止める条件: 同じ記録で両方を測り、ずれを主題にした先行が見つかったら、段 1 の新しさを書き直してから研究者に返す（続けるかは研究者が決める）。

### 2. 設計（/reimagine を挟む）

- 生成器の作りが結論を左右するので、`design.md` を書いた後に `/reimagine` を起動して初回案と比べる。
- 設計に入れること（先例の作りを読み込むだけで変えない）:
  - **生成器**: キー押下のレベル（押下の間隔・削除・連続打鍵・休止）で書き手を合成し、論文 3 の記号化キット（`papers/per-person-learning/kit/symbols/`）にそのまま通す。論文 3 の合成（記号を直接生成）の弱点を、Limitations の「Synthetic check」の項のとおり潰す。生成器は事前に固定し、少なくとも 2 種類で頑健性を見る。
  - **仕込む差の種類**: 重みを見る目 v2 の筋（遷移の用量・構造・揺れ・漂い ρ・量・重ね）をそのまま使える形にする。
  - **2 つの物差し**: 見分けは重みを見る目 v2 の E1（`experiments/20261126-per-person-weight-eye-v2/scripts/eye.py`・code_hash `1665a0b2f83f…`）を読み込んで呼ぶ。予測は論文 3 の手順（他の人で構造と縮約を選ぶ・平滑も他の人で選ぶ対称の当て直し）。どちらも変えない。
  - **記録の長さの格子**: 論文 3 の範囲（1 人 1〜3 時間）から、O1 で現実に集められる長さまで。O1 の現実の長さは研究者に確かめる（推測で置かない）。
  - **出力**: 長さ × 差の大きさ × 差の種類ごとの、2 つの物差しの検出力と偽陽性率。論文 3 の推奨 (3)（その長さで確実に検出できる最小の差と偽陽性率）の形。
- 重い計算の置き場と時間の見積もりを design.md に書く（重みを見る目は Mac と HP Z2 で回した）。

### 3. 取り置きの扱いを先に決める（研究者に確かめる）

- 確認の段で取り置きを開けるなら、その前に「CoAuthor の取り置きのうち 20 セッション以上の書き手が何人いるか」を知る必要がある（少なすぎると確認の検出力が出ない）。
- 数え方の案: 取り置きの一覧とメタデータ（セッションごとの `worker_id` だけ）から人数だけを出し、書き手の ID もセッションの数の分布も出さない。これを「開けた」に数えるかは研究者が決める。数える前に、数え方を `conditions.md` に書いてコミットする。
- 段 1 の合成の部分は取り置きに触れずに進められる。ここが決まらなくても手順 2 と 4 は進めてよい。

### 4. 事前登録と凍結

- `conditions.md` を書き、`attack-me` で攻めてから凍結する（重みを見る目の追記 1 と同じ流れ: round を重ねて minor まで）。凍結の前に計算した値は全部開示する（memory: 凍結の開示は全部並べる）。
- 本計算の前に selftest と変異で門を通す（論文 3 の感度の合成 `experiments/20261110-per-person-sensitivity/` の形）。

### 5. 終わり方

- 区切りごとに `.steering/` の tasklist・decisions を更新し、コミットして push する。
- タスクの完了時は `/finish-task`（code-reviewer と security-checker を並列、加えて `/cross-review`。Codex に渡すのはコードの差分だけ）。
- PR: この枝は weight-eye の未マージの変更を含むので、main に向けた PR を出すと全部が入る。PR の向き（weight-eye の枝へ入れるか、weight-eye の merge を待つか）は研究者に確かめる。

## 機械

- 公開データの中間（`~/gse-public-data/`）は Mac にある。この Windows（Surface）には無い（2026-11-30 に確かめた）。実データを使う段（取り置きの数え・確認）は Mac か HP Z2 で行う。
- 合成だけの段（生成器・selftest・検出力の本計算）はどの機械でも回せるが、重みを見る目と同じく、両機の結果の一致（P-XMACH）を門にするなら Python 3.11.9・numpy 2.4.4 に揃える。
- 複数の機械で進めるなら、引き継ぎを機械ごとに分け、判断の番号と枝を先に割り当てる（memory: handoff per machine）。

## してはいけないこと

- 打鍵の中身・NDJSON の生ログ・実データの書き手ごとの値を外部の LLM（Codex を含む）に送らない。`/cross-review` はコードの差分だけ。
- 書き手の名や ID を notes・コミット・報告に出さない（ID の列は SHA-256 だけ）。
- 取り置きを、手順 3 の決定と記録の前に開けない。
- 論文 3（`papers/per-person-learning/`）と重みを見る目の実験（v1・v2 のディレクトリ・`results/hpz2/`）を書き換えない。読み込むファイルは SHA-256 で固定する。
- 段 2 の方策を研究として作らない（gate 判定）。
- `git add -A` や `git add <dir>` を使わない。ファイルを名指しする。
- `references.md` の番号を付け替えない（append-only）。
- 応答・報告・AskUserQuestion の引数は日本語で書く。★ や ⚠️ を多用しない。
- サブエージェントには model を明示し、入れ子を禁じ、範囲・禁止事項・締切を書く。

## 研究者に確かめること（次のセッションの最初の方で）

1. O1 で現実に集められる 1 人あたりの記録の長さ（記録の長さの格子の上端）。
2. 取り置きの人数を数えることを「開けた」に数えるか（手順 3）。
3. PR の向き（手順 5）。
