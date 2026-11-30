# verdict（prereg-gain-source round 3・stage prereg・対象 commit e01661a8）

## 1. 判定: major（直して再査読）

R1 major・R2 major・R3 minor、Codex（別枠）major。判定の推移: round 1 major → round 2 major → round 3 major（R3 は minor へ）。carryover はほぼ全部解消し、新しい合成の乱数の流れには 3 人とも穴を見つけなかった。今回の major はどれも条件の文と規則の直しで閉じる型（計算の作りの変更ではない）。

## 2. 一致した指摘（分母 = 3。Codex は別枠）

| 指摘 | R1 | R2 | R3 | 監査 | Codex | 裏取り |
|---|---|---|---|---|---|---|
| Z1 結果に依らず弱めた貢献 (1) の文が、括弧で確かめを参照し、確かめが文を支えるように読ませる（"shows that the shared … is weak" の断定も残る） | M1 | minor | major | A1 | — | 真 |
| Z2 A・R の語が種の揺れで決まりうる。同じ種で対にできるのに中央値どうしの差。A_W が小さな正で R が揺れる | M2 | M-C | major | C5 | — | 真（N は種 0〜14 で当てはめの乱数も W と違う） |
| Z3 結果の後の凍結し直しで本文の語を差し替えられる（137・182 行） | m4 | M-A | major | — | — | 真 |
| Z4 I は本人の当てはめが使えない違いで、生成の変化の対照に当たる。A は植えた違いと生成の変化（と共有モデルの変化）を分けない | m8 | M-B | — | — | 3 | 真 |
| Z5 負の値・φ ≥ 1・R ≤ 0・片方の k だけ A_W ≤ 0 の文が無い | m3 | — | minor | — | — | 真 |
| Z6 "cannot plant … could not reach" が測った量（40 人の中央値）や結果しだいで偽に読める | m2 | — | major | B3 | 1（g* は較正の目標） | 真 |
| Z7 傾けの型の限界（共通の v・q の重み・解けないときの扱い） | m1 | minor | minor | — | 2・4 | 真 |
| Z8 SEED のファイル（2026110401）と S の種（2026111001） | m5 | — | — | C2 | — | 真 |

1 人だけ: 節 3.5 と補足 S8 の数え方（"fourteen later checks"・"six changes" が残る・監査 C1・真: main.tex 204 行・supplement.tex 305・322 行）／Code availability（監査 A2・真）／"size" の括りに S が入る（R2）／M_c の中央値の取り方（R2・真）／削りの判断で値を見ない（R2）／F を person-specific frequency baseline の系列版として（R2）／hmm3 の行を読む変異（R1 m6）／P-PERSIST の番目（R1 m7・R2 nit）／ν_N を本文に（R3）／線形の仮定（R3）／本人と共有それぞれの評価の変化を並べる（Codex 3・R2 M-B）／oracle の差の診断（Codex 1）／語数が 360 の外でも増える（監査 B2・真）／context-A・context-B の版と語数の記載（監査 C3・C4・真）。

## 3. 直す順

1. major: Z1・Z2・Z3・Z4（Z2・Z4 は S の主の量の作り）
2. minor: Z5〜Z8・節 3.5 と S8・Code availability・1 人だけの指摘
3. 記録: context の版と語数

## 5. 逸脱

- Codex を 4 本と並べて走らせた（round 2 と同じ・独立は保てた）。応答は要約の写し（接地の引用は逐語・本文で確かめた: singer の "biased towards models with more" は改行で分かれていた）。注入の疑い: 無し。

## 6. 研究者に問うこと

Z1・Z2/Z4 の設計と、それ以外の直す一覧の承認。round 4 を回すか（Step 5: major なので回す基準）。
