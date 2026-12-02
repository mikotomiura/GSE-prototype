# GSE のプロジェクト概要のスライド

誰にでも分かるように、手書き風の図で GSE の概要を説明する 19 枚のデッキ。2026-11-15 に作った。

| ファイル | 中身 |
|---|---|
| `GSE_project_overview.pptx` | できあがったデッキ（話す原稿は各スライドのノート） |
| `GSE_project_detail.pptx` | 詳細版（23 枚）。未踏の提案資料の 8 項目の順（なにをつくるか・出し方・斬新さと効果・進め方と予算・実績・特記事項・将来）。分からない項目は【要記入】 |
| `GSE_project_findings.pptx` | 知見版（20 枚）。公開データ・本人の記録・合成入力から分かったことを、予測・定義・漏れの順に |
| `GSE_project_tech.pptx` | 技術版（21 枚）。全体像・観測・推定・記録とプライバシー・再生・段 1 と手跡・これから作る道具 |
| `GSE_handmark_design.pptx` | 手跡の整理と設計（34 枚・2026-11-20）。手跡とは（全体のコンセプト「手が動けば自分の跡、止まれば同居者」・手跡と招待が解く問題）・今の手跡・文献（S-CX・S-SN）・見いだせる価値・設計（ADR-056 の止まり・守り・日の問い）・これから。出どころは ADR-048/050/051/056 と design-proposal.md |
| `GSE_overall_design_concept.pptx` | GSE の全体の設計と研究コンセプトの現状（47 枚・2026-11-28・内部用・研究者のレビューと議論のたたき台）。何をしたいか（一言・これまでとの違い・何がうれしいか）・分かったこと・系の設計（裏）・人が触れる面（表・余白としおり）・全体のどこが動くか・研究計画（段 1 の問いのカードの作り直しを含む）・弱さと議論（11-28 に決めたこと・判断 16〜24）。組み方は `figs_all.py`・`figs_s1.py` → `build_overall.py`。投稿の状態を内部の文として含むので外に出さない |
| `GSE_stage1_design_plan.pptx` | 段 1（ユーザー検証）の研究設計と計画（26 枚・2026-11-28・内部用・たたき台）。全体・ラベルの作り直し（判断 23: 進みの手応えを一手で）・段 1 の設計・確かめたこと・残りと議論。組み方は `figs_s1.py`・`figs_all.py` → `build_stage1.py` |
| `GSE_redo_concept_design.pptx` | 作り直しのコンセプトと設計の案（26 枚・2026-12-01・2 版で GSE 全体の考え・くじの意義・推定器とのつなぎ・旧と新の比べ・鏡の要る理由・段 1 の後を、3 版で余白としおり・くじを引く内部の流れを足し、選び方の 1 枚を消し、比べの結果を地図の絵にした。5 版で誘いの入口（縁のしおりのタブ・判断 31）を足した。27 枚・内部用・議論のたたき台）。なぜ作り直すか（今の形の弱さ・選び方・比べの結果）・新しいコンセプト（問う／誘う／何もしないの 3 つの腕・問いの代価・誘いの近い効果・鏡）・裏と計画・残すもの。出どころは `.steering/20261126-gse-concept-field-companion/` の判断 26〜29・design.md・redo/。組み方は `figs_redo.py` → `build_redo.py`。図の文字は `textlay.py` でネイティブの文字として重ねる（handdrawn-deck Skill のルール 2b） |
| `GSE_*_v2.pptx`・`.pdf`（5 本） | 2026-12-01 の新しいコンセプト（問う・誘う・何もしないをくじで決める余白・鏡・縁のタブ・推定器は挑戦者・判断 26〜31）に合わせた 2 版。概要版 26 枚・詳細版 43 枚・知見版 36 枚・技術版 45 枚・手跡 49 枚（2026-12-02 から、冒頭は研究者の一文・三層の表・ビジョンの長文・余白としおりの 4 枚と終わりの呼びかけ。「はじまり」の 1 枚は外した・`poemkit.py`・`figs_poem.py`）。組み方は `build_<名前>_v2.py` と `figs_v2<略>.py`（ov・dt・fd・tc・hm）。新しい図は文字をネイティブで重ねた（`textlay.py`）。1 版から引き継いだ図は文字が焼かれたままで、一部は 18pt 未満。1 版は残してある |
| `deckkit.py` | 詳細版・知見版・技術版に共通の部品（build.py の部品を関数にまとめ直したもの） |
| `build_detail.py`・`build_findings.py`・`build_tech.py` | 3 本をそれぞれ組む |
| `tpl.pptx` | 元のテンプレート（`deck_temp_template-original.pptx` の写し）。背景画像・地の色・配色はここから取る |
| `sketch.py` | 手描き風のイラスト（`img/*.png`）を描く。ラフな線のライブラリと図の一式 |
| `build.py` | テンプレートの上にスライドを組む（文字・図の配置・ノート） |
| `img/` | `sketch.py` が描いたイラスト（乱数の種を固定してあるので、同じ環境なら同じ絵になる） |

## 作り直し方

```bash
python3 -m venv .venv && .venv/bin/pip install python-pptx Pillow lxml
.venv/bin/python sketch.py   # img/ を描き直す（図を変えたときだけ）
.venv/bin/python figs.py     # 詳細版・知見版・技術版の図とグラフ（img/fig_*・chart_*）を描き直す
.venv/bin/python figs2.py    # 文字だけだったスライドの図とグラフ（2 巻目。論文 2 の図の数は data/paper2_score.csv）
.venv/bin/python build.py    # GSE_project_overview.pptx を組み直す
.venv/bin/python build_detail.py; .venv/bin/python build_findings.py; .venv/bin/python build_tech.py
.venv/bin/python figs3.py; .venv/bin/python build_handmark.py   # 手跡の整理と設計案
.venv/bin/python figs_s1.py; .venv/bin/python figs_all.py; .venv/bin/python build_overall.py; .venv/bin/python build_stage1.py   # 全体の設計と、段 1（ユーザー検証）の計画（内部用）
.venv/bin/python figs_redo.py; .venv/bin/python build_redo.py   # 作り直しのコンセプトと設計の案（2026-12-01・内部用）
```

- フォントは手書き風の **Klee One**（SIL OFL）。`sketch.py` は `~/Library/Fonts/KleeOne-SemiBold.ttf` を読む（別の場所なら環境変数 `GSE_DECK_FONT`）。
- Klee One が入っていない PC では別のフォントで表示される。他の人に渡すときは PDF に書き出す。
- 確かめるときの描画: LibreOffice（この Mac の headless の版）は Klee One を拾えず日本語が □ になる。`FONTCONFIG_FILE=/opt/homebrew/etc/fonts/fonts.conf` を付ければ拾える。
- PDF の書き出し（2026-12-01）: LibreOffice の PDF は日本語を欧文型の小さなフォントに分けて入れるので、Windows の Edge・Acrobat で字が化けた。`soffice --convert-to pdf` の後に `pdftocairo -pdf <元>.pdf <出力>.pdf` で書き直し、日本語を CID（Identity-H）で入れる。`pdffonts` で日本語が CID TrueType に入ったことを確かめる。Keynote の書き出しも同じ型なので使わない。

## 中身の出どころ

- 位置づけ・問い・設計: `docs/research-positioning.md`（2026-11-15 の現行版）と ADR-043〜054。詳細版は `docs/mitou_submission/core-and-edge-material.md`、技術版は `docs/architecture.md` から。表紙・4・9・11・17・19 枚目は ADR-054（一言を 3 つの検査に改めた）に合わせて 2026-11-15 に直した。
- 数字（AUC 0.49〜0.52・単純な学習器 0.54〜0.57・1 時間に 124〜182 回・6.3〜9.1%・2.2%〜26%）: ADR-047 Context と `research-positioning.md` §1.4（学習器は論文 1）。
- 外に見せる前提で、論文の投稿先と状態・未踏の不採択・参加者のデータは入れていない。

## 更新するとき

位置づけ（headline・一言・新規性の書き方）が変わったら、`build.py` の表紙のサブタイトル・11 枚目「だから、問いを変えた」・17 枚目「大切にしていること」・19 枚目「まとめ」を見直す。研究の決定はスライドで下さず、ADR と `research-positioning.md` を先に直す。

成果物と貢献の一覧（投稿先・状態・見込みと根拠を含む内部用）は `docs/project-outputs.md`。スライドの「成果物と貢献」「これからの貢献の見込み」はその要約。
