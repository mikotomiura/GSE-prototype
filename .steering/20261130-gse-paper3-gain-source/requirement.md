# 得 0.19 の出どころを確かめる 2 つの計算（論文 3 の判断 8 の 2）

## 背景

論文 3 の attack-me revision-integrated round 2 で、査読者が「得（本人 hmm3 − 共有 hmm3）が何を測っているか」は特定されていないと見た。研究者は査読者の案 2 つを両方足すと決めた（論文 3 の判断 8 の 2）。引き継ぎは `~/GSE-prototype-paper3/.steering/20261125-paper3-next-venue/handoff-gain-source-computations.md`。

## ゴール

(F) 共有 hmm3 の放出を本人の頻度へ傾けたモデルの得を、同じ共有に対する本人 hmm3 の得と並べ、(S) 違いの無い・書き手の安定な違い・持ち越すセッションの違い・持ち越さないセッションの違いの合成で、得が植えた違いの何倍に増えるかを測る（判断 2・3 で第 1 版の R1・R3 から作り直した）。条件を先にコミットし、事後の印を付けて論文 3 に要約を入れる。

## スコープ

### 含むもの
- `experiments/20261130-gain-source/`（条件・コード・門・本計算・notes）
- 条件の attack-me（stage prereg・Codex を加える）
- /cross-review（Codex を加える）
- 論文 3 への要約（論文の枝）と attack-me round 3・venue-fit の当て直し

### 含まないもの
- 窓の歩みの比べ（第 8 版）と S14 の英文・数の変更
- 公開 repo への S14・S15 の追加（並行してよいが別の作業）

## 受け入れ条件

- [ ] conditions.md をコードと実データより前にコミットし、attack-me で minor が 2 回続くか accept で凍結した
- [ ] 合成の門・陽性対照・変異が通った
- [ ] 本計算の notes の読みが機械で組み立てた文の逐語
- [ ] /cross-review を通した
- [ ] 論文 3 に要約を入れ、attack-me round 3 を回した

## 関連ドキュメント

- 論文 3 の判断 8（`~/GSE-prototype-paper3/.steering/20261125-paper3-next-venue/decisions.md`）
- `experiments/20261113-null-from-shared/`・`experiments/20261104-timeseries-tau-extend/`
