# G-GEAR のセッション: 公開データの残り 4 件を取り直して照合する

作成: 2026-12-05（Mac）。実行するマシン: G-GEAR。前提: Mac の側で、Drive の 4 件の大きさが手元と合ったことを確かめてから渡す。

## 入口の文

```
.steering/_handoff/next-session-ggear-public-data-refetch4.md を読んで、4 件を取り直して照合して。結果を記録して。
```

## やること
1. `G:\その他のパソコン\マイ Mac\gse-public-data\mirror-desk\` の 4 件の大きさが次のとおりかを見る。違えば止めて研究者に伝える。
   - `seg10.jsonl` 9,535,286 バイト
   - `seg62.jsonl` 25,651,329 バイト
   - `states10.jsonl` 28,528,639 バイト
   - `states62.jsonl` 58,755,970 バイト
2. 4 件を `C:\gse-public-data\mirror-desk\` へ写す（上書き）。
3. `C:\gse-public-data` で `sha256sum -c MANIFEST-20261205.sha256` をもう一度回し、14,778 件すべて OK かを見る。
4. 結果を `.steering/20261205-public-data-to-ggear/verification-ggear.md` に「2 回目（4 件の取り直し）」の節として足し、`tasklist.md` の G-GEAR の照合に印を付ける。

## 守ること
- 前回と同じ（`next-session-ggear-public-data-intake.md` の「守ること」）。中身を開かない・外部の LLM に渡さない。
- push は研究者に確かめてから。PR は作らない。
