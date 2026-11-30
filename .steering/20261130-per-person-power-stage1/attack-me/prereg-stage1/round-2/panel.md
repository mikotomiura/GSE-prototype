# panel（round 2・prereg・2026-11-30・G-GEAR・round 1 と同じ立場と文献）

書誌は OpenAlex の記録（`https://api.openalex.org/works/doi:<DOI>` を curl で JSON のまま取得）で題・筆頭著者・年・DOI・`is_oa` を確かめた。本文は下の版から取得し、pypdf（XML はタグを除いた文字列）でテキストにした。題が本文で一致したものを「読めた」とした。本文は印字していない（先頭の約 110 字と頁数・文字数だけ）。

| 役 | 立場 | 下位人格 | 文献（確認済み・読めた） |
|---|---|---|---|
| R1 | 打鍵の記録の手法（keystroke logging・書きの過程の研究と打鍵の生体認証） | 「その差の入れ方と記号化は、本当に打鍵の個人差に当たるものを測っているか」を疑う懐疑家 | Conijn et al. 2019, Reading and Writing, doi:10.1007/s11145-019-09953-8（oa_url の Springer の PDF・raw SHA-256 76b0a804…）／Teh et al. 2013, TSWJ, doi:10.1155/2013/408280（oa_url は Hindawi が HTML を返したので NCBI efetch の PMC3835878 の全文 XML に替えた・bcbaacff…） |
| R2 | 個人化と人ごとのモデル・見分け（指紋）と予測の違い | 「で、この地図で、人ごとのモデルに上げるかの何が決まるのか」と問う実務家 | Mantwill et al. 2022, Communications Biology, doi:10.1038/s42003-022-03185-3（oa_url の Nature の PDF・b70898a3…）／Taylor et al. 2017, IEEE TAC, doi:10.1109/TAFFC.2017.2784832（oa_url の PMC7266106 を NCBI efetch の全文 XML で・2dd6f9c9…） |
| R3 | シミュレーションによる手法評価・並べ替え検定・事前登録の番人 | 過剰主張と、検証できない／分析者の自由度が残る手順の摘発者 | Morris et al. 2019, Stat Med, doi:10.1002/sim.8086（arXiv 1712.03198・da384112…）／Siepe et al. 2024, Psychological Methods, doi:10.1037/met0000695（UCL Discovery の受理版・478cfe0f…・oa_url の OSF は使わず OpenAlex の locations にある UCL の版）／Phipson & Smyth 2010, SAGMB, doi:10.2202/1544-6115.1585（arXiv 1603.05766・127e1c24…） |

- 3 つの立場は、打鍵の測定の側・個人化の利用の側・シミュレーションの方法論の側で、互いに違う角度にした。
- Mantwill 2022 は対象物が先行として引く文献の 1 つ（[V559]）だが、自分たちの論文ではないので接地に使う。
- 本文の保存先: `C:/wt/per-person-power-survey/.steering/20261130-per-person-power-stage1/attack-me/prereg-stage1/round-2/tmp/sources/<名>.txt`（conijn・teh・mantwill・taylor・morris・siepe・phipson。git が無視する）。
- 本文は round 1 で取得した原本と抽出をそのまま round-2/tmp/ に写した（SHA-256 は上と同じ）。
- Codex を 5 人目に加える（研究者の承認・判断 9）。4 本が返った後に直列で回す。
