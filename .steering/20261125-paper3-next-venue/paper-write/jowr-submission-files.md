# JoWR の投稿の材料（置き場は `C:\jowr-submission\`）

作り直したら、この表に版と SHA-256 を足す（古い行は残す）。

| 日 | ファイル | 元 | SHA-256 |
|---|---|---|---|
| 2026-12-25 | `1_article-blind.pdf`（53 頁・メタデータの Author と Title は空・本文に氏名とメールなし） | commit 541d8351 の `jowr.tex` を latexmk で組んだ写し | 9dca3a846a25f60137ba90b7cbdab9b262db8a5db81bdfc7fed5a2bcffd436ed |
| 2026-12-25 | `3_figures.zip`（Figure1〜4 の PDF と 600 dpi の PNG） | `make_jowr_figures.py`（541d8351 の `jowr.tex`） | cc4ab855de9bc99ea11a81268dab289d8b5a30c21ea27d31ce008305edd9265c |
| 2026-12-25 | `2_title-page.pdf`（1 頁・住所なし・連絡先はメール・判断 49） | `jowr-titlepage.tex`（to_jowr.py が生成）を pdflatex で組んだ写し | eafda61dc64113e371c7123baeb5345ef504bb81309ad889bb223f0093b08182 |
| 2026-12-25 | `4_cover-letter.txt`（添え状の本文・@@ なし・版の DOI 10.5281/zenodo.25628972） | `jowr-cover-letter.md` の `---` より後 | e4aff8a9071afb6b70c492c5faec8d4fd27f9b5bc5d48c47747ffa555419b096 |

まだ無いもの: 匿名のコードの写し（公開リポジトリ v1.3.0 の本当のタグから作る・同封する＝判断 49）。
