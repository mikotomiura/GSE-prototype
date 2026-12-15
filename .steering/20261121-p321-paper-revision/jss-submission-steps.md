# JSS への投稿の手順（2026-12-16・研究者が行う）

> 2026-12-16 に投稿した（JSSOFTWARE-D-26-03690・判断 36）。実際は下の「上げない: main.pdf」と違い、規程の原文（LaTeX のときはソースと PDF の両方）に従ってプレプリントの PDF を Manuscript として上げ、利益相反の申告の Word（`jss-submission/declaration-of-interest.docx`）も足した。実際に上げたものと入力は判断 36 が一次。

投稿用の一式: このディレクトリの `jss-submission/`（タグ `submission-jss-2026-12-16b` の paper/ から `make_jss_bundle.py` で作った。4 つの \input を main.tex に取り込んだ。Tectonic で組んで 29 頁・本文の文字列がタグの PDF と一致。SHA-256 は decisions.md 判断 35）。
作り直すときは: タグの zip を展開した先を `make_jss_bundle.py` の SRC に向ける（いまは作った日の scratchpad を指している）。

## 上げるファイル
- `main.tex`（原稿・LaTeX ソース。elsarticle と TikZ を使う。図 1 は TikZ で描いてあり別のファイルは無い）
- `refs.bib` と `main.bbl`（システムが BibTeX を回さなくても参考文献が組めるように）
- `highlights.docx`（Highlights・5 項目・すべて 85 字以内。中身は highlights.txt と同じ）
- カバーレター（`cover-letter-jss-draft.md` を研究者が直したもの）
- 上げない: main.pdf・main.aux・main.out・highlights.txt（確かめ用）

## 入力するもの
- 題: When "no help" is not "solved": unconsulted shares and unaided resolution in two public debugging datasets
- 要旨: `jss-submission/abstract.txt`（248 語・記号は U・A・A|R）
- キーワード（6）: Debugging; Help seeking; Measurement; Construct validity; Reanalysis; Reproducibility
- 著者: Mikoto Miura・Independent researcher, Hiroshima, Japan・ORCID 0009-0000-4196-0508
- データ: https://doi.org/10.5281/zenodo.25247257（再現一式・CC BY 4.0 / Apache-2.0）
- プレプリント: https://doi.org/10.5281/zenodo.25247276（CC BY 4.0）
- 生成 AI の申告: 原稿の Declaration の節のとおり
- 利益相反: なし
- Open Science Initiative: 参加（判断 13）

## 推薦する査読者（投稿画面に欄があれば・研究者が決める）
- JSS は 1 本につき査読の依頼を 20 件までにしていて、届かなければ範囲外として desk reject する（arXiv 2601.19217）。推薦は査読者を集める助けになる。
- 候補は `survey-s2.md` の F（抄録と OpenAlex だけ・所属・利害は未確認）。挙げる前に、現在の所属と、研究者本人・原著者との利害（共著・同じ所属）を研究者が確かめる。引いている文献の著者（Sjøberg・Hellas）は避ける方が無難。

## 投稿の後
- 受付のメールの日付と原稿番号を decisions.md に記録する。
- システムが組んだ PDF で、図 1・表・参考文献・タイトル頁の ORCID を確かめてから承認する。
