# panel（revision-jowr round 1・stage revision・投稿先 Journal of Writing Research）

前の series（revision-mbr round 1〜5・量的方法の雑誌向け）の R1 と R3 は投稿先に依らない角度（系列モデルの構造と比べの基準／選択の偏りと個人への推論の作法）なので、同じ立場・同じ文献で回す。R2 は前の series では個人化した行動のモデルの実務（モバイルの行動センシング）だったが、JoWR の読者に合わせて、打鍵の記録で書く過程を調べる書く研究の研究者に替えた（3 つの立場が違う角度のままであることを確かめた: 模型の方法 / 書く研究の実践 / 評価の作法）。E の接地を JoWR の一次（context-A・2026-12-24 に curl で原文を照合）に替える。

原本は revision-mbr round-4/tmp/raw から写し、SHA-256（先頭 16 桁）が前の表と一致した。R2 の 3 本は 2026-12-23 に JoWR の oa_url から取った PDF（pypdf でテキスト化）。本文は C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-1/tmp/sources/（`git check-ignore` で無視を確かめた）。書誌は OpenAlex の記録で題・筆頭著者・年・DOI・is_oa・oa_url を確かめた（R2 の 3 本は 2026-12-24 に取り直した）。

| 役 | 立場 | 下位人格 | 文献（確認済み・読めた） | 取得元 | SHA-256（先頭 16） | 本文 |
|---|---|---|---|---|---|---|
| R1 | 行動の記号列の系列モデル（HMM・マルコフ連鎖）の方法論 | その測り方が本当に主張を測っているかを疑う懐疑家 | Monaco & Tappert 2018 Pattern Recognition doi:10.1016/j.patcog.2017.11.021 | arxiv.org/pdf/1607.03854 | a70b89f58071d422 | tmp/sources/monaco.txt |
| | | | Pohle ほか 2017 JABES doi:10.1007/s13253-017-0283-8 | arxiv.org/pdf/1701.08673 | 4acaa71d899fa416 | tmp/sources/pohle.txt |
| | | | Singer ほか 2014 PLoS ONE doi:10.1371/journal.pone.0102070 | journals.plos.org（printable） | 9cf1758f75450d26 | tmp/sources/singer.txt |
| R2 | 打鍵の記録で書く過程を調べる書く研究（過程の尺度・書き手の個人差・自動の手続きの妥当性） | で、書く研究者は何に使えるのかと問う実務家・冗長さと書く研究の外の語に厳しい読者 | Dux Speltz ほか 2026 JoWR doi:10.17239/jowr-2026.18.02.02 | jowr.org/jowr/article/download/1753/1041 | 0d490504c461ac18 | tmp/sources/duxspeltz.txt |
| | | | Conijn ほか 2025 JoWR doi:10.17239/jowr-2025.17.02.06 | jowr.org/jowr/article/download/1714/1009 | 2d7cacd6439738a3 | tmp/sources/conijn.txt |
| | | | Ulasik ほか 2025 JoWR doi:10.17239/jowr-2025.16.03.05 | jowr.org/jowr/article/download/1301/977 | 3775c013e1b4ff4f | tmp/sources/ulasik.txt |
| R3 | 評価の偏りと個人への推論の方法論（選択の偏り・再現性） | 過剰主張と検証できない手順の摘発者 | Varma & Simon 2006 BMC Bioinformatics doi:10.1186/1471-2105-7-91 | Europe PMC PMC1397873 fullTextXML | 376cbb34734c73a9 | tmp/sources/varma.txt |
| | | | Liu & Meng 2016 Annu Rev Stat Appl doi:10.1146/annurev-statistics-010814-020310（arXiv 版で代えた） | arxiv.org/pdf/1510.08539v1 | 9f51e95689c46411 | tmp/sources/liumeng.txt |
| E | 投稿先（JoWR）の担当編集者 | 忙しい読者。最初の 2 頁で貢献が分からなければ読むのをやめる。判定は JoWR の読者（書く研究者）と Research methods article の 3 部で行う | Mensh & Kording 2017 PLoS Comput Biol doi:10.1371/journal.pcbi.1005619 ＋ context-A の投稿先の一次（JoWR・照合済み） | journals.plos.org（printable） | f02a2c14c630369f | tmp/sources/mensh.txt |

- R2 の文献のうち Dux Speltz ほか 2026 と Conijn ほか 2025 は対象物が引く文献でもある（自分たちの論文ではない）。書く研究の実践の基準を JoWR に載った方法の論文から取るために選んだ。
- stage revision の round 1: JoWR の査読はまだ受けていない（応答書は無い）。前の series の指摘は直し終えたので再掲させない。引き継ぎ（carryover）は置かず、組み替えで変わった所を context-A に書いた。
- Codex: 研究者の指示（前の series の記録「attack-me には聞かずに加える」）により、5 本が返った後に直列で加える。本文の tex と規程の抜粋だけを渡す（集計の値だけで、書き手ごとの値は無い）。既知の未決を添える。
