# panel — 3 つの立場・編集者・接地の文献（attack-me・stage `manuscript`・round 4）

作成: 2026-12-22（G-GEAR・メイン）。対象物は commit `c0a60606`。

Skill「round 2 以降は同じ立場・同じ文献で回す」に従い、R1〜R3・E の立場・下位人格・接地の文献は round 3 と同じ（`round-3/panel.md`）。

## 原本の照合（2026-12-22）

- 10 本の原本と本文テキストは `round-3/tmp/` から写した。原本の SHA-256 は 10 本とも `round-3/panel.md` の記録と一致した（pinet2016 `5b22bf8d…`・plant2016 `7913cbac…`・giavarina2015 `b4bb3195…`・conijn2019 `76b0a804…`・monaco2018 `af13534f…`・crotti2026 `f17f901b…`・wicherts2016 `26d1f9f6…`・gebru2021 `c7f59598…`・koo2016 `48a54fb5…`・mensh2017 `f02a2c14…`）。
- 本文は印字していない。
- `git check-ignore -q round-4/tmp/sources/pinet2016.txt` は真（root の `.gitignore` の `tmp/`）。

## 立場・文献・原本と本文の置き場

- 原本: `C:\wt\ime-brm-shorten\.steering\20260927-ime-observation-paper-eval-design\attack-me\manuscript-ime-observation\round-4\tmp\raw\`
- 本文テキスト: `C:\wt\ime-brm-shorten\.steering\20260927-ime-observation-paper-eval-design\attack-me\manuscript-ime-observation\round-4\tmp\sources\`

| 役 | 立場 | 文献（本文のファイル名） |
|---|---|---|
| R1 | 手法の核: 打鍵の時刻を測る道具の検証と方法の比較（計測の伝統）・懐疑家 | Pinet ら 2017（`pinet2016.txt`）・Plant 2016（`plant2016.txt`）・Giavarina 2015（`giavarina2015.txt`） |
| R2 | 隣接分野: 打鍵記録を使う書字過程の研究者（非アルファベットの書字と記録の公開の安全を含む）・実務家 | Conijn ら 2019（`conijn2019.txt`）・Monaco 2018（`monaco2018.txt`）・Crotti ら 2026（`crotti2026.txt`） |
| R3 | 投稿先の方法論と再現性の番人・過剰主張と検証できない手順の摘発者 | Wicherts ら 2016（`wicherts2016.txt`）・Gebru ら 2021（`gebru2021.txt`）・Koo & Li 2016（`koo2016.txt`） |
| E | BRM の担当編集者・忙しい読者 | context-A の Aims & Scope と規程・Mensh & Kording 2017（`mensh2017.txt`） |

## 機械の上の封印物と秘密のファイル

round 3 と同じ: この機械（G-GEAR）には Windows のパイロットの生ログと封印（`C:/ime-pilot-win/runs/*/sealed/`）・Windows の本計測の run（`papers/ime-observation/experiment/runs/`・git の外）・Zenodo のトークンがある。依頼文で読んでよいファイルを限り（`experiment\runs\` と `sealed\` を名指して禁じる）、応答の保存の検査（絶対パスの突き合わせ）で止める。研究者には起動の前の報告で知らせる。

## Codex

研究者が加えると答えた（判断 246）。並列の 5 本が返った後に直列で回す。既知の未決の一覧（研究者が保留した論点）を添える: 比例誤差・差対平均の図（判断 241 で保留）・題（結果の前に固めたので変えない）・区間を「不確かさの下限」と読む言い方（登録 §6.1 の言い方で直さない）。
