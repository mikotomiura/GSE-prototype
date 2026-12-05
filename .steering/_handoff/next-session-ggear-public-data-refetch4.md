# G-GEAR のセッション: 公開データの残り 4 件を tar で受け取って照合する

作成: 2026-12-05（Mac）。2026-12-06 に書き直した（Drive の同期が直らなかったので、tar に固めて web から上げた）。実行するマシン: G-GEAR。

## 入口の文

```
.steering/_handoff/next-session-ggear-public-data-refetch4.md を読んで、4 件を tar から取り直して照合して。結果を記録して。
```

## いきさつ
- Mac の再起動の後も、Drive の側の `mirror-desk/` の 4 件（seg10・seg62・states10・states62）は 0 バイトのままだった。Drive for desktop のログに 4 件を上げようとする記録も無かった。
- そこで Mac で 4 件を一覧のハッシュと照合してから `mirror-desk-4-20261205.tar.gz`（20,154,738 バイト）に固め、9,000,000 バイトずつ 3 個に分けて、Chrome から Drive の web でマイドライブの直下に上げた（同期の外の道）。
- Mac の側で、マイドライブから 3 個を読み戻してつなぎ、SHA-256 が元の tar と同じことを確かめた。

## やること
1. `G:\マイドライブ\` に次の 3 個があり、大きさが合うかを見る。違えば止めて研究者に伝える。
   - `mirror-desk-4-20261205.tar.gz.part-a` 9,000,000 バイト
   - `mirror-desk-4-20261205.tar.gz.part-b` 9,000,000 バイト
   - `mirror-desk-4-20261205.tar.gz.part-c` 2,154,738 バイト
2. git-bash で、この順につないで SHA-256 を測る。`da874d16ee7fe200bb5e85b2afa1ab50a5a5731dbd24588bf6c3645791385ad3` でなければ止める。
   ```bash
   cd /c/gse-public-data
   cat "/g/マイドライブ/mirror-desk-4-20261205.tar.gz.part-"{a,b,c} > /tmp/mirror-desk-4-20261205.tar.gz
   sha256sum /tmp/mirror-desk-4-20261205.tar.gz
   ```
3. `C:\gse-public-data` で展開する（`mirror-desk/` の 4 件を上書きする）。macOS の拡張属性の警告が出ても中身には関係しない。
   ```bash
   tar -xzf /tmp/mirror-desk-4-20261205.tar.gz -C /c/gse-public-data
   ```
4. `C:\gse-public-data` で `sha256sum -c MANIFEST-20261205.sha256` をもう一度回し、14,778 件すべて OK かを見る。
5. 結果を `.steering/20261205-public-data-to-ggear/verification-ggear.md` に「2 回目（4 件の取り直し）」の節として足し、`tasklist.md` の G-GEAR の照合に印を付ける。
6. `/tmp` の tar を消す。Drive の 3 個は消さない（Mac の側で、消し方と一緒に研究者が決める）。

## 守ること
- 前回と同じ（`next-session-ggear-public-data-intake.md` の「守ること」）。中身を開かない・外部の LLM に渡さない。
- push は研究者に確かめてから。PR は作らない。
