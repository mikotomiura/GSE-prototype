---
name: literature-card
description: >
  先行研究・論文・技術ブログを読んでまとめる時に必須参照。落合フォーマットの 6 項目
  (1.どんなもの 2.先行研究と比べてどこがすごい 3.技術・手法の肝 4.どう有効と検証したか
  5.議論はあるか 6.次に読むべき論文) でカードを docs/literature/<YYYYMMDD>-<topic-slug>.md に
  書き、docs/literature/_index.md に追記し、出典を docs/references.md に append-only で登録する。
  「論文を読む」「文献をまとめる」「先行研究を調べる」「サーベイする」「関連研究を整理する」時に起動する。
  カード/索引の SSOT は docs/literature/_index.md、出典 SSOT は docs/references.md。
allowed-tools: Read, Write, Edit, Grep, WebSearch, WebFetch
---

# Literature Card Discipline

## このスキルの目的
文献の精読を、再利用可能な構造化カードに落とす。「やり残し」の抽出を毎回強制し、
research-positioning.md §8（新規性として書ける範囲）に還元できる形にする。
本 skill は規約を再定義せず、`_index.md` の出力契約と `references.md` の登録を発火させる。

## カードの必須 6 項目（落合フォーマット）
1. それはどんなもの?
2. 先行研究と比べてどこがすごい?
3. 技術や手法の肝はどこ?
4. どうやって有効だと検証した?
5. 議論はあるか?
6. 次に読むべき論文は?
+ メタ: 出典 [n]（references.md に登録）、トピック、日付。

## 主要なルール
### ルール 1: 1 文献 = 1 カード、6 項目すべて埋める
「やり残し」（項目 2/5 から導く）を必ず 1 行で書く。これが research-positioning §8 の素材になる。
### ルール 2: ファイルと索引
docs/literature/<YYYYMMDD>-<topic-slug>.md に保存し、_index.md の表に 1 行追記。
### ルール 3: 出典は citation-ssot 経由
各カードの文献を references.md に append-only 登録し、カードに [n] を付ける（書誌未確定は provisional）。
### ルール 4: GSE 文脈への還元
カードの「やり残し」が research-positioning.md §8（新規性として書ける範囲）の主張を補強/反証するかを 1 行で述べる。
### ルール 5: 本文は無料の版を探して読む（「有料なので未読」で止めない）
研究者の指示（2026-11-23・2026-11-29「著者のホームページなどそういった箇所で具体的に探す」「ベストを尽くせ」）。抄録や題だけで読むと、その文献が何を勧めているか・先行が既にあるかを取り違える（2026-11-29、未読のまま「新しい」と書きかけた手法に、学習者モデルの評価で 2010 年からの先行があった）。費用を払う道（購入・個人の購読）は使わない。★ 本ルールは本文の探し方の単一の置き場で、`/literature-review`・`citation-ssot`・`attack-me` はここを指す。

探す順（1 つで止めず、取れるまで下へ進む）:
1. API: OpenAlex の `works/doi:<DOI>` の `locations`（`pdf_url`・`version`・機関リポジトリ）と、Semantic Scholar の `paper/DOI:<DOI>?fields=openAccessPdf`。Europe PMC の REST（`search?query=DOI:"…"` → PMC 版があれば `…/PMCxxxx/fullTextXML`）。
2. Google Scholar（Chrome）: 検索結果の右の PDF のリンクと「全 N バージョン」（cluster）。⚠️ `javascript_tool` で読むときは URL の query を出すと止められるので、host + path と cluster の番号だけを出す。⚠️「クイックリード」は本文でなく Google の要約（本文の代わりにしない）。
3. 著者のページ: 第一著者・共著者の大学のページの業績の一覧（プレプリントや受理稿を置く人が多い）。ページは移転していることがある（転送の頁を辿る）。★ 一覧の中の題の直後の href が本人の版。区間の最初のリンクは前の項目のことがあるので、取った PDF の題を必ず確かめる。
4. 学位論文: 同じ研究が第一著者の学位論文の章に入っていることがある（Scholar で「著者名＋題の語＋thesis＋大学」）。figshare の頁が空でも、公開 API `api.figshare.com/v2/articles/<id>` の `download_url` で取れる。
5. 機関リポジトリ・プレプリントの置き場（arXiv・PsyArXiv・bioRxiv・OSF）。
6. 取り方: 正直な User-Agent の `urllib` で取り、`pdftotext` でテキストにする（この Mac の python に `pypdf` は無い）。本文は scratchpad の新しい dir に置き、`python3 -I` で読む。全文を文脈に入れず、判断に要る節だけを抜き出す。

越えない（回り道をしない）:
- ResearchGate（自動操作の確認）・academia.edu（ログイン）・ログインや購入が要る頁。ブラウザを名乗る curl、ページの中での外部ライブラリの読み込み、自動の判定で止められた取得を別の道具でやり直すこと（2026-11-29、Springer の記事の頁を Chrome で開こうとして止められた）。
- 1〜5 を通っても取れなければ、読めなかったことと試した道をカードと `references.md` の備考に書き（「一次全文未取得・試した道: …」）、研究者に手で開いてもらうよう頼む。

## チェックリスト
- [ ] 6 項目すべて埋めたか
- [ ] 「やり残し」を 1 行で抽出したか
- [ ] _index.md に追記したか
- [ ] 出典を references.md に登録し [n] を付けたか（捏造書誌は provisional）
- [ ] GSE の §4 差分との関係を 1 行で述べたか
- [ ] 本文を読んだか。有料なら、ルール 5 の順（API → Scholar → 著者のページ → 学位論文 → リポジトリ）を試し、取れなければ試した道を書いたか

## 補足資料
- `card-template.md` — 6 項目カードの空テンプレ

## 関連する他の Skill
- citation-ssot — 出典登録で必ず併用
- `/literature-review` — サーヴェイ 1 ラウンド全体の実行コマンド（探索→敵対的 3 票検証→
  複数カード一括生成→references 登録→_index 追記→positioning 還元）。本 skill のカード契約を踏襲する。
  カード 1 枚を書くだけなら本 skill 単体でよい。
