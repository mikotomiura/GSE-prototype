# 次のセッション: 段 1 の条件（conditions.md）を書き、コードと門を作る（凍結の前まで）

> 作成: 2026-11-30（G-GEAR のセッション）。枝 `docs/per-person-power-survey`（先端 438da9a1 以降）。worktree は G-GEAR なら `C:\wt\per-person-power-survey`、Mac なら新しく作る。
> 前の引き継ぎ: `next-session-per-person-power-stage1.md`（手順 0〜2 は済んだ）。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-stage1-conditions.md を読んで、その手順を行って。
```

## ここまでの状態（一次で確かめる場所）

- 作業記録: `.steering/20261130-per-person-power-stage1/`。requirement.md・design.md（採用案）・decisions.md の判断 1〜6・tasklist.md。
- 判断 1: O1 のデータは使わない（ADR-039 D2・D3）。長さの上端は設計の値（110 セッション ≒ 20 時間）。
- 判断 2: 取り置きの人数の数えは「開けた」に数えない。数え方を先に conditions.md に書いてコミットする。
- 判断 3: PR は `exp/gse-per-person-weight-eye` へ向ける。
- 判断 4・5: 記録した検索で止める条件に当たった（[V582] Zheng ら・[V583] Adam）。研究者は A（続ける・主張を検出力の地図に絞る）を選んだ。カードは `docs/literature/20261130-identifiability-vs-personalization-recorded-search.md`。
- 判断 6: 設計はハイブリッド。土台は R（名札を混ぜた CoAuthor の取り置きでないセッション）と P（隠れたモードのパラメトリック）。差は打鍵の面（速さ・直し・休止・混ぜ）。時間の構造・量の帰無・共有 115 の頑健性。2 つの物差しは変えずに SHA-256 で読み込む。

## 手順

### 1. conditions.md を書く（コードより前にコミット）

`experiments/20261130-per-person-power-stage1/conditions.md` に、design.md の値を全部決めて書く。
- SEED。
- Σ の各成分。
- P の中心と、記号の門（5 つの特徴量の中央値の範囲・出る記号の種類の数）。
- 神託の長さ（100 時間・10 時間）。
- 較正の書き手の数と二分法の回数。
- 種の番号と乱数の流れ。
- 読み込む先の SHA-256（E1 の `eye.py`・sens の `pinned.py` が照らす tau-extend の 4 本・D の `ten.py`・記号化キット）。
- 時間の規則と削る順。
- 読みの形（L80・分かれる領域・偽陽性率 0.1）。
- 「読まないこと」（合成の結果を実データの個人差の大きさとして読まない・GSE の SSOT の根拠にしない・O1 を使わない）。

あわせて、判断 2 の取り置きの数え方も書く。取り置きの一覧（`~/gse-public-data/landscape/holdout.json`）と、セッションごとの `worker_id` だけを使い、20 セッション以上の書き手の人数だけを出す。ID も分布も出さない。

### 2. 取り置きの人数を数える（Mac か HP Z2）

conditions.md をコミットした後、Mac か HP Z2 で人数だけを数え、notes に書く。数えのコードもコミットする。

### 3. コード

`scripts/base_p.py`・`transform.py`・`oracle.py`・`rep.py`・`selftest.py`・`check_mutations.py` を書く。土台 R は `base_r.py` で、Mac か HP Z2 の実データでだけ動く。repo には袋の SHA-256 と集計だけを置く。

### 4. 門

selftest と変異を通す。
- 照らし: 薄い呼び出し口と sens の `run_rep` が同じ値を返す。
- 陽性・陰性対照。
- R の名札を混ぜた帰無の門。

最初の複製の時間を測り、全体を見積もる（design.md の削る順）。

### 5. attack-me（凍結の前）

`attack-me` で conditions.md を攻め、minor まで round を重ねる。凍結の前に計算した値を全部開示する。

## 機械

- 公開データ（`~/gse-public-data/`）は Mac と HP Z2 にある。G-GEAR と Surface には無い（G-GEAR は 2026-11-30 に `~/gse-public-data` が無いことを確かめた）。
- P-XMACH を門にするなら Python 3.11.9・numpy 2.4.4。G-GEAR は 2026-11-30 の時点で numpy 2.4.6。
- 複数の機械で並行するなら、判断の番号（この枝の decisions.md は 6 まで）と枝を先に割り当てる。

## してはいけないこと

- 打鍵の中身・NDJSON の生ログ・実データの書き手ごとの値・袋の中身を、外部の LLM（Codex を含む）に送らない。`/cross-review` に渡すのはコードと条件の diff だけ。
- 書き手の名や ID を notes・コミット・報告に出さない。
- 取り置きを、手順 1 の記録の前に開けない。合成の段では取り置きに触れない。
- O1 のデータを使わない（判断 1）。
- 論文 3・重みを見る目・sens・D・tau-extend を書き換えない。読み込むファイルは SHA-256 で固定する。
- 段 2 の方策を研究として作らない。
- `git add -A` や `git add <dir>` を使わない。ファイルを名指しする。
- `references.md` の番号を付け替えない（append-only）。この枝の V は [V584] まで。
- Windows の python で書き戻すと CRLF が混ざる。コミットの前に blob を確かめる（git は LF に直している）。
- 応答・報告・AskUserQuestion の引数は日本語で書く。★ や ⚠️ を多用しない。
- サブエージェントには model を明示し、入れ子を禁じ、範囲・禁止事項・締切を書く。
