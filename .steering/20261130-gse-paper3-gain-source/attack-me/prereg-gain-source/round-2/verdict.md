# verdict（prereg-gain-source round 2・stage prereg・対象 commit 1dbe1f4e）

## 1. 判定: major（直して再査読）

R1〜R3 の有効な査読 3 本がすべて major、Codex（別枠・既知の未決 4 行を添えた）も major。判定の推移: round 1 major → round 2 major。carryover は大半が解消（R1 は 10 件中 9、R3 は 11 件中 8）し、新しい穴が出た。

## 2. 一致した指摘（分母 = 3。Codex は別枠）

| 指摘 | R1 | R2 | R3 | 監査 | Codex | 裏取り |
|---|---|---|---|---|---|---|
| Y1 植えた差（3e-2・λ = 1 でも calibration.json の g_hi 0.0572）が S の読みの区切り（実データの得の半分 0.094・0.082）より下で、S の読みは N でほぼ決まり、違いの種類を分けない | M-A | M1 | M1 | — | — | 真（calibration.json と D4） |
| Y2 A／B の文: 片方の k だけ届いた作りや小さなまたぎを "not with"／"arose with" にする | M-B | — | — | C3 | 2 | 真（D4） |
| Y3 同じ種の W・I・P で当てはめの乱数が番号で変わる（run_synth.py 82・96 行の `job["no"]`） | — | — | M2 | — | 1 | 真 |
| Y4 傾けた模型の周辺が p_w に一致しない（p̄ と共有 hmm3 の周辺の食い違い）・τ = ∞ と大きな有限 τ の段差・分母の変異を有限 τ で捕まえる独立の検算 | m-1 | n1 | m1 | C5 | 3・5 | 真 |
| Y5 共有だけの書き手 26 人への I・P の適用と rng7 の引く順 | m-3 | m2 | m4 | — | — | 真（D2 に無い） |
| Y6 「種を 9 から 5 へ」が曖昧・W と本数がずれる | m-2 | m3 | n1 | C4 | — | 真 |
| Y7 貢献 (1) の参照 "what it reflects is examined" と見出しが、節が答えない問いを約束する | — | M3 | — | A2 | — | 真 |
| Y8 結果に依らない文: "most of … is not evidence" の不自然さ・"since … loses to the own chain" の理由づけ・"per-person modelling" の範囲 | n-1 | — | m7 | B1・B2 | — | 真 |
| Y9 門で F か S が止まったときの本文の分岐 | m-4 | m4 | m2 | — | — | 真 |

1 人だけ: 生成が「得 ≫ 2 段の残り」を再現するかを並べる（R2 M2・真）／F の書き手ごとの対の差を本文に（R2 m1）／S14 の頻度だけの基準との関係（R2 m5）／保存済みの N の 1 本を新しい駆動で当て直す門（R2 m6）／writer_job の model（R3 m5・真: run_synth.py 101 行）／P の指紋 M(15)/M(5)（R3 m6）／F の語を "as large as" に（R3 m3）／N の予想の経路（R1 m-5）／ゼロの語を "zero median gain"（Codex 4）／context-B・requirement・design が古い（監査 C2・真）／要旨の置き換えと第 8 版（監査 B3: 第 8 版は要旨の置き場を変えない規則で、要旨の post hoc の一覧の文は第 7 版の固定文ではない〔要旨は判断 8 の 1 の凍結の外〕。偽陽性ではないが触れない形に直せる）／"planted at" の掛かり（監査 C7）。

## 3. 直す順

1. major: Y1 S の読みの作り（設計）・Y3 当てはめの乱数（設計）・Y4 傾け方（設計）
2. major: Y2・Y7・Y8・Y9
3. minor: Y5・Y6・1 人だけの指摘
4. 記録: context-B・requirement・design の更新

## 5. 逸脱

- Codex を 4 本と並べて走らせた（手順では後に直列）。Codex の入力に他の役の指摘は含めていないので独立は保てた。
- 応答の保存は要約の写し（接地の引用は逐語のまま・本文に在ることを Grep で確かめた: saeb "Subject identification…"・varma "be included as part of the classifier training…"・monaco "template aging"）。注入の疑い: 無し。

## 6. 研究者に問うこと

Y1・Y3・Y4 の設計と、それ以外の直す一覧の承認。
