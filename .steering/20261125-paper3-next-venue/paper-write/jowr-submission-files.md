# JoWR の投稿の材料（置き場は `C:\jowr-submission\`）

作り直したら、この表に版と SHA-256 を足す（古い行は残す）。

| 日 | ファイル | 元 | SHA-256 |
|---|---|---|---|
| 2026-12-25 | `1_article-blind.pdf`（53 頁・メタデータの Author と Title は空・本文に氏名とメールなし） | commit 541d8351 の `jowr.tex` を latexmk で組んだ写し | 9dca3a846a25f60137ba90b7cbdab9b262db8a5db81bdfc7fed5a2bcffd436ed |
| 2026-12-25 | `3_figures.zip`（Figure1〜4 の PDF と 600 dpi の PNG） | `make_jowr_figures.py`（541d8351 の `jowr.tex`） | cc4ab855de9bc99ea11a81268dab289d8b5a30c21ea27d31ce008305edd9265c |

まだ無いもの: 題の頁の PDF（`@@MAILING-ADDRESS` が残る）・添え状（`@@AFFILIATION`・`@@MAILING-ADDRESS`・`@@ANON-COPY`）・匿名のコードの写し（同封するなら）。
