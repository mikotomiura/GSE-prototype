# 次のセッション（G-GEAR）: 2 つの作業 —— 公開データの残り 4 件の取り直し と 3 名の候補版 v0.1.53 の Windows の確かめ

実行するマシン: G-GEAR（Windows）。書いた日: 2026-12-06（Mac）。前の 2 本（`next-session-ggear-public-data-refetch4.md`・`next-session-ggear-s1-n3-2-candidate-windows.md`）をこの 1 本にまとめた。作業 1 と作業 2 は互いに依存しない。結果を書く枝が違うので、作業ごとに枝を切り替える。

## 入口の文

```
git fetch origin && git checkout release/s1-n3-2-rc して、.steering/_handoff/next-session-ggear-20261206.md を読んで、作業 1 から進めて。修正はしないで、結果を記録して。
```

# 作業 1: 公開データの残り 4 件を tar から取り直して照合する（短い）

記録の枝: `docs/handoff-ggear-public-data`（`git checkout docs/handoff-ggear-public-data`）。⚠️ この枝に切り替えるとこのファイルは作業ツリーから消える。読み返すときは `git show origin/release/s1-n3-2-rc:.steering/_handoff/next-session-ggear-20261206.md` で読む。作業 1 の結果を push してから作業 2 へ進む。経緯は同じ枝の `.steering/_handoff/next-session-ggear-public-data-refetch4.md` の「いきさつ」。要点: Drive の同期で 0 バイトのままだった `mirror-desk/` の 4 件（seg10・seg62・states10・states62）を、Mac で tar に固めて 3 個に分け、Drive の web でマイドライブの直下に上げた。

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

守ること: 中身を開かない・外部の LLM に渡さない（`next-session-ggear-public-data-intake.md` の「守ること」と同じ）。push は研究者に確かめてから。PR は作らない。

# 作業 2: 3 名の候補版 v0.1.53（同意 s1-n3-2）を Windows の実機で確かめる

記録の枝: `release/s1-n3-2-rc`（`git checkout release/s1-n3-2-rc`）。

### 背景
- 同意文書 `s1-n3-2`（`.steering/20261203-s1-consent-revision-adr060/consent-draft-s1-n3-2.md`・12-04 承認）の配る前の条件のうち、「配る版の Windows の実機で」と残っているものを確かめる。
- v0.1.53 は確かめ用の候補版（プレリリース・配らない）。`feature/s1-v050` の上で同意の版の定数を `s1-n3-2` に上げただけ（`.steering/20261206-s1-n3-2-candidate-build/`）。事前登録の凍結で値が変われば作り直す。
- メモの欄の 3 件の不具合と不具合 A は、12-05 に開発版で直ったことを確かめ済み（`.steering/20261205-s1-memo-window-fixes/verification-windows.md`）。今回は配る版のバイナリで崩れていないかを見る。

### 準備（記録は一時フォルダ・送信しない）
1. `gh release download v0.1.53 --repo mikotomiura/GSE-prototype -p gse-next.exe -D <一時フォルダ>\app`。SHA-256 を記録する。
2. 同じフォルダに `o1.mode`（0 バイト）と `s1.mode`（中身 `audience=participants` の 1 行）を置く。`g1-submit.json` は置かない（送信しない）。手跡の割付のファイルも置かない（無いときの振る舞いを見る）。
3. `USERPROFILE`・`HOME`・`GSE_DATASET` を一時フォルダの下にして起動する（前回のメモの欄の確かめと同じ切り離し）。研究者の本番の `~/.gse` には触れない。
4. 起動したら、同意の画面が出る（新しい一時フォルダなので印が無い）。研究者がその中でだけ「問いに同意する」を押す。

### 確かめること（条件の番号は同意文書の「配る前の条件」）
1. **同意の画面（条件 6・18）**: 文が 12-06 に直した版（「夕方から夜に」「1 日の終わりの問い」「自動で起動する設定を切って」「後半の期間なら画面の表示も出ます」）であること。Windows のキーの名前が「Ctrl＋Alt」。押した後の印のファイル（一時フォルダの `.gse\s1_probe_consent`）の `consent_version` が `s1-n3-2`。
2. **4 択のカードと答え方（条件 13・14）**: カードが崩れずに出る。Ctrl＋Alt＋数字で答えられる。作業中のアプリ（メモ帳）に文字が入らず、前面が動かない。キーで答えた直後にメモ帳にキーの案内（F・E・V など）が出るかを、実際のキーで見る（12-05 は合成の入力で出た）。出たら、そのことだけを記録する。
3. **ポインタ（条件 15）**: 実際のマウスで `pointer_bin` の行が出る（行の数だけを書く）。
4. **しおりのタブとメモの欄（条件 16・21）**: タブで挟む・戻すが動く。欄が出て日本語で打てて、Enter で閉じると前面がメモ帳に戻る。Snipping Tool（全画面）でタブと欄が写らない（対照に後ろの窓は写る）。画面の共有は研究者に聞いてから。
5. **トレイ（条件 10・22）**: 通知領域のメニューの項目の名前を書き写す（「やめる」「描く」の場所と、「カーソル」「クリック」が出ないこと）。
6. **一時停止（条件 12）**: 一時停止の間に、後半の表示が出続けるか・動くかを見る（割付のファイルが無いので出ないなら、そう書く）。
7. **日の終わりの問いと鏡の課題（条件 20・23）**: Windows では課題が出ない設計（`capabilities.rs` の `HAS_MIRROR_TASK` は macOS だけ）であることを、出ないことで確かめる。問いのカードは 17〜23 時に出るので、時間が合わなければ見送ってよい。
8. 終える: トレイの「GSE を終了」で終え、記録の終わりの行があること。

### 守ること
- 修正はしない（収集だけ）。直す点が見つかったら記録に書いて Mac 側へ返す。
- 研究者の本番の記録・同意の印に触れない。研究者の gse-next が動いていたら、合成のクリックやキーをその窓へ送らない。
- NDJSON の生ログ・打鍵の時刻列・メモに打った文字を Codex や外部に送らない。結果は行の種類・数・はい/いいえで書く。
- 結果は `.steering/20261206-s1-n3-2-candidate-build/verification-windows.md` に書き、枝 `release/s1-n3-2-rc` に push してよいかを研究者に確かめる。
- 一時フォルダは確かめの後に消す。
