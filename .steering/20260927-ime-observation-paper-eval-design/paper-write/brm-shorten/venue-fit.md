# BRM への差し替えの版の投稿先の適合（paper-write Step 0・2026-12-21）

投稿先は決まっている（BRM・BR-Org-26-1306・判断 236）。ここでは分量の上限と、同じ種類の論文の長さだけを確かめる。

## 規程（一次）

- 2026-12-21 に `curl -sL -A "Mozilla/5.0" -c/-b` で `https://link.springer.com/journal/13428/submission-guidelines` を取り直した。HTTP 200・286,113 バイトで、12-15 の取得（段 1 の論文の venue-fit 第 7 節、枝 `docs/per-person-power-paper`）と同じ大きさだった。
- 逐語: "Abstract: There must be an abstract of no more than 250 words." ／ "All submitted manuscripts must include an Open Practices Statement immediately prior to the References section of the paper."
- 本文の語数・頁の上限の文は無い（原文を取れたうえで該当の文が無い → 規定なし）。補足資料の置き場・査読者の義務・分量の扱いの文も無い（規定なし）。→ 本文だけで主張の評価が閉じるようにする。

## 同じ種類の論文の長さ

2026-12-21 にサブエージェント（Sonnet）が OpenAlex（`is_oa:true`・BRM の ISSN）で道具・ソフトウェアの検証の論文を 6 本選び、Springer の無料 PDF を pypdf で数えた。PDF 6 本と頁数はメインが照らして一致した。打鍵ロガーの検証の論文は当たらなかった。

| DOI (10.3758/) | 年 | 頁 | 本文の語数（抄録の後〜References） | Declarations 等を除く | 図/表 |
|---|---|---|---|---|---|
| s13428-023-02200-7（e-Babylab） | 2023 | 23 | 11,819 | 11,588 | 13/5 |
| s13428-023-02276-1（ChatDashboard） | 2023 | 27 | 15,449 | 15,176 | 8/4 |
| s13428-024-02382-8（同期信号と提示のずれ） | 2024 | 14 | 8,375 | 8,128 | 11/3 |
| s13428-025-02752-w（VR の反応時間） | 2025 | 18 | 9,522 | 9,101 | 7/3 |
| s13428-026-02995-1（ブラウザの触覚刺激） | 2026 | 14 | 8,848 | 8,345 | 7/4 |
| s13428-026-03169-9（VRrec） | 2026 | 16 | 8,808 | 8,528 | 4/0 |

- 中央値: Declarations 等を除く本文 8,815 語・16 頁（雑誌の体裁）。最大 15,176 語。語数は図表の見出し・表の中身・柱を含む（pypdf の抽出）。図表の数は行頭の "Fig." "Table" の数で目安。
- 段 1 の論文の venue-fit（12-15）で読んだ BRM の 6 本（シミュレーション）も中央値は約 9,200 語。
- 測ったスクリプトと PDF は scratchpad（repo の外）の `brm-tools/`。
- 同じ測り方（`measure.py`）で、提出した版と同じ原稿の雑誌の体裁 `main.pdf` を測ると、84 頁・本文 31,566 語（Declarations 等を除く）。中央値の 3.6 倍、最大の 2.1 倍。

## 結論（3 行）

- 種類: 計測の道具（ロガー）の設計と、事前登録した検証（BRM の original research article）。
- 読者: 打鍵の記録で書く過程を調べる研究者（とくに日本語・中国語など入力方式を通す言語）と、行動の記録の道具の検証に関わる研究者。
- 分量: 規定なし。目標は `length-log.md` に書く。
