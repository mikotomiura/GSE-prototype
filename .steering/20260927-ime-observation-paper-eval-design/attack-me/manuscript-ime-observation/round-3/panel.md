# panel — 3 つの立場・編集者・接地の文献（attack-me・stage `manuscript`・round 3）

作成: 2026-12-22（G-GEAR・メイン）。対象物は縮めて組み直した原稿（commit `f2abb0bf`）。

Skill「round 2 以降は同じ立場・同じ文献で回す」に従い、R1〜R3 の立場・下位人格・接地の文献は round 1・2 と同じ（`round-2/panel.md`）。編集者の役 E は 2026-10-24 に Skill に加わったので、この round から入る。

## 原本の照合（2026-12-22）

- 7 本（pinet2016・plant2016・conijn2019・monaco2018・crotti2026・wicherts2016・gebru2021）は、外枠の round 2 の `tmp/`（`C:\GSE-prototype\.steering\...\attack-me\outline-ime-manuscript\round-2\tmp\`）から写した。原本の SHA-256 は 7 本とも `round-2/panel.md` の記録と一致した。本文テキストの文字数も round 2 の記録と同じ。
- giavarina2015 は `oa_url`（誌の PDF）から取り直した。原本の SHA-256 は記録と一致（`b4bb3195…`）。本文 11 頁・38,484 字（round 2 は 38,486 字。抽出の差）。
- koo2016 は PubMed Central の版（`https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/`）から取り直した。HTML の SHA-256 は `48a54fb5…` で、round 2 の記録（`767ec4ce…`）と違う（ページの体裁の変化）。本文の題と DOI が一致したので「読めた」とする。31,110 字。
- 本文は印字していない（先頭の数語・頁数・文字数だけ）。
- `git check-ignore -v round-3/tmp/sources/pinet2016.txt` → root の `.gitignore` 244 行の `tmp/` が無視する。

## 立場・文献・原本と本文の置き場

- 原本: `C:\wt\ime-brm-shorten\.steering\20260927-ime-observation-paper-eval-design\attack-me\manuscript-ime-observation\round-3\tmp\raw\`
- 本文テキスト: `C:\wt\ime-brm-shorten\.steering\20260927-ime-observation-paper-eval-design\attack-me\manuscript-ime-observation\round-3\tmp\sources\`

### R1 — 手法の核: 打鍵の時刻を測る道具の検証と、方法の比較（計測の伝統）

- 立場・下位人格: round 2 と同じ（基準そのものの妥当性・基準と測定の独立性・合成入力の代表性を疑う懐疑家）。

| 文献 | 原本 SHA-256 | 本文 |
|---|---|---|
| Pinet ら（2017）BRM・doi:10.3758/s13428-016-0776-3 | `5b22bf8d38958e8d0526d0465bd0079cb2bc213156ffa41b28a576be42943ec2` | `tmp\sources\pinet2016.txt` |
| Plant（2016）BRM・doi:10.3758/s13428-015-0577-0 | `7913cbac645fcf6858e0282e4253e73f9e53a35cea3a609ca53824806ad61fef` | `tmp\sources\plant2016.txt` |
| Giavarina（2015）Biochemia Medica・doi:10.11613/BM.2015.015 | `b4bb31955724c37682eb7d3d68ec1f9d2b0c239258473edc306e26f004961321` | `tmp\sources\giavarina2015.txt` |

### R2 — 隣接分野: 打鍵記録を使う書字過程の研究者（非アルファベットの書字と記録の公開の安全を含む）

- 立場・下位人格: round 2 と同じ（「で、読者は何に使えるのか」と問う実務家・冗長さに厳しい）。

| 文献 | 原本 SHA-256 | 本文 |
|---|---|---|
| Conijn ら（2019）Reading and Writing・doi:10.1007/s11145-019-09953-8 | `76b0a8042dc7a5834a9d4b93a4844254ef083e3d3e1adbb1e1772fd2c7555196` | `tmp\sources\conijn2019.txt` |
| Monaco（2018）IEEE S&P・doi:10.1109/SP.2018.00026 | `af13534fea80e2cb2b75713da2c4d4ca05d27c87590dbfd296d9be54e8524aa5` | `tmp\sources\monaco2018.txt` |
| Crotti ら（2026）IEEE Access・doi:10.1109/ACCESS.2026.3718565（arXiv の accepted version） | `f17f901b5b406c02c48d65641e208b1999c35362630e210cf63db33bfacb9d52` | `tmp\sources\crotti2026.txt` |

### R3 — 投稿先の方法論と再現性の番人（統計の報告・事前登録・データと材料の公開）

- 立場・下位人格: round 2 と同じ（過剰主張と検証できない手順の摘発者）。

| 文献 | 原本 SHA-256 | 本文 |
|---|---|---|
| Wicherts ら（2016）Frontiers in Psychology・doi:10.3389/fpsyg.2016.01832 | `26d1f9f6fc49b5f60bc05a3830a150051396e69c0b7f4bea7500b8195b3f46bb` | `tmp\sources\wicherts2016.txt` |
| Gebru ら（2021）CACM・doi:10.1145/3458723（arXiv の版） | `c7f595988ee2c109631d5173fdae37ff1774c68ec17add51bd012f2a6e8792d0` | `tmp\sources\gebru2021.txt` |
| Koo & Li（2016）J Chiropr Med・doi:10.1016/j.jcm.2016.02.012（PMC の版） | `48a54fb58871593311cd9f95e05a745006600a1d145a685661ca15b59c3cef8f`（HTML・2026-12-22 の取得） | `tmp\sources\koo2016.txt` |

### E — 投稿先の担当編集者

- 立場: BRM の担当編集者。査読者に回す前に本文だけを読み、この投稿先の読者に届く貢献があり、査読者の時間を使う価値がある形かを決める。この round は差し替えの版なので「縮めたことで貢献が見えるようになったか・本文だけで主張の評価が閉じるか」も見る。
- 下位人格: 忙しい読者。最初の 2 頁で貢献が分からなければ読むのをやめる。
- 接地: (1) context-A.md の Aims & Scope と規程の抜粋（2026-12-21・22 に一次で取り、照合済み）、(2) 次の文献 1 本。

| 文献 | 原本 SHA-256 | 本文 |
|---|---|---|
| Mensh & Kording（2017）PLoS Comput Biol・doi:10.1371/journal.pcbi.1005619 | `f02a2c14c630369f2058403a448f94e7aaeafb3c1cc681c9d6862812590b7b6c` | `tmp\sources\mensh2017.txt`（9 頁・30,731 字） |

- 書誌の確認（2026-12-22・OpenAlex `works/doi:10.1371/journal.pcbi.1005619`）: 題 "Ten simple rules for structuring papers"・筆頭著者 Brett D. Mensh・2017・`is_oa` = true・`oa_url` = 誌の PDF → 確認済み。本文の題が一致 → 読めた。

## 立場が違う角度であること

R1 は計測の道具の妥当性と方法の比較、R2 は指標を使う側と先行の道具との比べ方・公開の安全、R3 は推論の固定・統計の報告・データの公開。E は本文だけを読み、貢献の見え方と分量と構成を見る。

## 機械の上の封印物と秘密のファイル

この機械（G-GEAR）には、Windows のパイロットの生ログと封印（`C:/ime-pilot-win/runs/*/sealed/`）と、Windows の本計測の run（`papers/ime-observation/experiment/runs/`・git の外）がある。Zenodo のトークンも別の dir にある。査読者役の `Read` は構造では縛れないので、依頼文で読んでよいファイルを限り（`experiment\runs\` と `sealed\` を名指して禁じる）、応答の保存の検査（絶対パスの突き合わせ）で止める。round 1・2 と同じ扱いで、研究者には起動の前の報告で知らせる。
