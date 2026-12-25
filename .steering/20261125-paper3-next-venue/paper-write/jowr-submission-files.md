# JoWR の投稿の材料（置き場は `C:\jowr-submission\`）

作り直したら、この表に版と SHA-256 を足す（古い行は残す）。

| 日 | ファイル | 元 | SHA-256 |
|---|---|---|---|
| 2026-12-25 | `1_article-blind.pdf`（53 頁・メタデータの Author と Title は空・本文に氏名とメールなし） | commit 541d8351 の `jowr.tex` を latexmk で組んだ写し | 9dca3a846a25f60137ba90b7cbdab9b262db8a5db81bdfc7fed5a2bcffd436ed |
| 2026-12-25 | `3_figures.zip`（Figure1〜4 の PDF と 600 dpi の PNG） | `make_jowr_figures.py`（541d8351 の `jowr.tex`） | cc4ab855de9bc99ea11a81268dab289d8b5a30c21ea27d31ce008305edd9265c |
| 2026-12-25 | `2_title-page.pdf`（1 頁・住所なし・連絡先はメール・判断 49） | `jowr-titlepage.tex`（to_jowr.py が生成）を pdflatex で組んだ写し | eafda61dc64113e371c7123baeb5345ef504bb81309ad889bb223f0093b08182 |
| 2026-12-25 | `4_cover-letter.txt`（添え状の本文・@@ なし・版の DOI 10.5281/zenodo.25628972） | `jowr-cover-letter.md` の `---` より後 | e4aff8a9071afb6b70c492c5faec8d4fd27f9b5bc5d48c47747ffa555419b096 |

| 2026-12-25 | `5_code-anonymized.zip`（1,357 ファイル・16.4 MB・著者を示す語は references.bib の JoWR の誌名と DOI だけ＝原稿が引く文献で著者は示さない） | 公開リポジトリのタグ v1.3.0（コミット 86e926b5）から `make_anon_zip.py` | e1e678ff8e2cfa8512dcccaf67a7826c28cc09e7e4d16728e7b6e7c7eb2eb628 |

材料はこれでそろった（判断 50）。

## 2026-12-25 夜の追記（投稿の画面の 5 MiB の上限・判断 51）

JoWR の OJS は 1 ファイル 5 MiB まで（画面の表示 "File is too big (15.66MiB). Max filesize: 5MiB."）。研究者の選択で、匿名のコードを 4 つの独立した zip に分け、添え状の同封の文を直した。

| 日 | ファイル | 元 | SHA-256 |
|---|---|---|---|
| 2026-12-25 | `4_cover-letter.txt`（同封の文を "is enclosed as supplementary files (four zip parts, because of the journal's 5 MB file limit)." に） | `jowr-cover-letter.md` の `---` より後（md も同じく直した・両者の一致を確かめた） | e5adbf6b6c27e500d8e13270ece81fc8854b32bd1dcce94e0f64f14c260aefaf |
| 2026-12-25 | `5_code-anonymized-part1of4.zip`（255 項目） | `5_code-anonymized.zip` を `split_zip.py`（scratchpad）でフォルダごとに分けた。4 つの和が元の 1,357 項目と名前・CRC・大きさで一致 | 161928f132e166cfc42bb203928364a7009483173ae1d9379d6d0150ec82e795 |
| 2026-12-25 | `5_code-anonymized-part2of4.zip`（576 項目） | 同上 | 29dba1a69594f2291eb74b17dfcdc7a8d5357b672601d308a03dca8c4c395486 |
| 2026-12-25 | `5_code-anonymized-part3of4.zip`（495 項目） | 同上 | 40fcab3d4c6b3e6e9f7a96cf55076c41d0d4370c40bd10bf379a5dfa56c42ae1 |
| 2026-12-25 | `5_code-anonymized-part4of4.zip`（31 項目） | 同上 | 189e48cbcc0a87183886ec9e7368688bb7944b652e4088ef5925f58e2ce17749 |

投稿の画面（下書き 2534）に上げた 8 つ（1・2・3・新しい 4・5 の part1〜4）を、サーバーから読み戻した SHA-256 が上の値と一致した。
