# panel（stage manuscript・round 3・2026-12-15）

書誌の確認: OpenAlex の記録（`https://api.openalex.org/works/doi:<DOI>`）で題・筆頭著者・年・DOI が一致し、`open_access.is_oa` が真。本文は `oa_url` か OpenAlex の locations の PDF（無ければ Europe PMC の全文 XML）から取り、題が本文にあることを確かめた（読めた）。本文は `round-3/tmp/sources/`（round 1 の本文と原本を写した。同じ立場・同じ文献）（git が無視する・`git check-ignore` で確かめた）。本文は印字していない。

| 役 | 立場 | 下位人格 | 接地の文献（確認済み・読めた） |
|---|---|---|---|
| R1 | 人ごとの時系列モデルと、その測定回数・標本の大きさの計画の方法論の専門家 | 「その測定（大きさの軸・2 つの検定）は本当に主張の量を測っているか」を疑う懐疑家 | Revol, Lafit & Ceulemans 2024（doi:10.3758/s13428-024-02413-4・PsyArXiv の著者版 `https://psyarxiv.com/2geh4/download`・SHA-256 5053029e…・`tmp/sources/revol2024.txt`）／Mansueto et al. 2023（doi:10.1037/met0000466・`https://pure.uva.nl/ws/files/152008472/00060744-202310000-00003.pdf`・SHA-256 6990ad19…・`tmp/sources/mansueto2023.txt`） |
| R2 | 個人化・機械学習の評価の実務の専門家（応用・利用者の側） | 「で、読者は何に使えるのか」と問う実務家・冗長さに厳しい | DeMasi et al. 2017（doi:10.1371/journal.pone.0184604・PLoS の PDF・SHA-256 b6283a99…・`tmp/sources/demasi2017.txt`）／Saeb et al. 2017（doi:10.1093/gigascience/gix019・Europe PMC の全文 XML PMC5441397・SHA-256 0aa80408…・`tmp/sources/saeb2017.txt`） |
| R3 | シミュレーション研究の方法論・事前登録・再現性の番人 | 過剰主張と検証できない手順の摘発者 | Morris, White & Crowther 2019（doi:10.1002/sim.8086・arXiv:1712.03198 の PDF・SHA-256 da384112…・`tmp/sources/morris2019.txt`）／Siepe et al. 2024（doi:10.1037/met0000695・OSF の著者版 `https://osf.io/ufgy6/download`・SHA-256 478cfe0f…・`tmp/sources/siepe2024.txt`） |
| E | 投稿先（BRM）の担当編集者 | 忙しい読者。最初の 2 頁で貢献が分からなければ読むのをやめる | context-A の Aims & Scope と規程の抜粋／Mensh & Kording 2017（doi:10.1371/journal.pcbi.1005619・PLoS の PDF・SHA-256 f02a2c14…・`tmp/sources/mensh2017.txt`） |

- 3 つの立場の角度: R1 は計画の方法論（検出力と予測の精度の推奨の分かれ）、R2 は応用の評価の実務（比べの相手の弱さ・分け方の誤り）、R3 はシミュレーション研究の報告と事前登録。系譜が違う。
- 対象物が引く文献（Revol 2024・Morris 2019・Siepe 2024）を接地に入れた。自分たちの論文・内部の文書は入れていない。
- 試して取れなかった候補: Conijn et al. 2019（打鍵の記録の課題の効き・DOI の誤りで OpenAlex が 404）。
- Codex は加えない: 引き継ぎ（`.steering/_handoff/next-session-per-person-power-paper-step2.md`「してはいけないこと」）が、未公開の結果の数を含む原稿を Codex に送ることを禁じている。研究者に問う前提が無いので問わず、ここに記録する。

round 2 の注（2026-12-15）: 立場・下位人格・接地の文献は round 1 と同じ（attack-me Step 1「round 2 以降は同じ立場・同じ文献で回す」）。本文テキストと原本は round 1 の `tmp/` から写した（SHA-256 は上の表のとおり・取り直していない）。R2 の接地の Saeb 2017 と DeMasi 2017 は、round 1 の指摘（R2-6）を受けて原稿が引くようになった。Codex は加えない（理由は上と同じ）。

round 3 の注（2026-12-15）: 立場・下位人格・接地の文献は round 1・2 と同じ。本文テキストと原本は round 2 の `tmp/` から写した（取り直していない・SHA-256 は上の表のとおり）。Codex は加えない（引き継ぎ `next-session-per-person-power-paper-attainable-gain.md` の「してはいけないこと」が未公開の結果の数を含む原稿を Codex に送ることを禁じている）。
