# 設計（第 3 版・判断 3 の後）

- 条件は `experiments/20261130-gain-source/conditions.md`（D1 F・D2〜D3 S・D4 読み・D5 本文・D6 門・D7 実行）。
- F: 共有 hmm3 を HP Z2 で当て直し（tau-extend の書き手ごとの値と照らす）、放出を周辺が本人の頻度に一致するように傾ける（EM なし）。本人 hmm3 の得は HP Z2 の書き手ごとの値から数え直す。
- S: 第 2 の null の陰性対照（N）と dose の筋（W）は保存済み。P・I は `scripts/drift.py`（sens の build を単位ごとに広げる）で作り、W の番号で当てはめの乱数をそろえる。HP Z2 で約 6 時間。
- 置き場は論文 3 の本文の新しい小節 1 つ（節 4.6 の後）。結果に依らず貢献 (1)・考察の第 1 文を弱める。

## テスト戦略

- Mac で偽の m0 と合成の門・変異 10 個。HP Z2 で P-REPRO・P-REPRO-W・P-G3。

（第 1 版の設計は git の履歴にある）
