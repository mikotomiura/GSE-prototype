# 次のセッション（Mac）: 段 1 のメモの欄の直しの残り（Windows の実機の確かめは済んだ）

作業ツリー `/Users/johnd/GSE-prototype-s1-arms`（枝 `feature/s1-v050`）。書いた日: 2026-12-05（同じ日の夜に書き直した）。

前提: 研究者が (1) Drive for desktop を起動し直し、(2) この Mac を再起動した後に始める。どちらかが済んでいなければ、先に研究者に確かめる。

## 入口の文

どのチェックアウトからでも読めるように、フルパスで渡す。

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-memo-after-windows-ok.md を読んで続けて。
```

## 先に読むもの

- `.steering/20261205-s1-memo-window-fixes/decisions.md`（判断 1〜8）と `tasklist.md`。
- `.steering/20261205-s1-memo-window-fixes/verification-windows.md`（1 回目・2 回目）。

## ここまでで済んだこと
- 直したもの:
  - 不具合 1〜3。
  - 戻しの前に届く blur。
  - 不具合 A（2 回目以降の欄が見えない・判断 7・0c6ed9d6）。
- G-GEAR の実機の 2 回目（840d9b71）で、引き継ぎの項目はすべて通った。
  - 欄を続けて出しても毎回見える。affinity は出している間 `0x11`。
  - 閉じた後の前面は元の窓に戻る。Tab では閉じない。戻すと `return`、外を押すと `blur`。
  - 見せる表示の後に挟んだ欄も見える。Alt+F4 で固まらない。
  - 研究者の手で確かめたもの: 変換中の Tab、閉じた直後の打鍵、2 回目の自動入力の候補、Snipping Tool。
  - 記録に文字は残らない。
  - 画面の共有は今回は行わない（研究者の判断）。
- この Mac のディスクは研究者と空けた（12-05 に空き 14 GiB）。`~/.cache/gse-target` を消したので、次の cargo は一からのビルドになる。

- 2026-12-05 の夜のセッションで済んだこと:
  - tao の WARN の出どころを読んだ（判断 8・直さない）。
  - 前のタスクの引き継ぎ `next-session-gse-s1-form-schema-and-memo-check.md` を `_used/` へ移した。
  - CI run 47517667273 で macOS の check（自前ランナー）が緑になった。
  - 公開データを G-GEAR へ移し始めた（研究者の決定）。記録は枝 `docs/handoff-ggear-public-data` の `.steering/20261205-public-data-to-ggear/`。
    - G-GEAR の照合は 14,774 / 14,778 件が OK。残りの 4 件（`mirror-desk/` の seg10・seg62・states10・states62）は、Drive for desktop が 12-02 から上げる途中で詰まっていた。

## やること（この順で）

1. **状態を測る**。
   - `df -h /` と `sysctl vm.swapusage`。再起動の前は空き 9.2 GiB・スワップ 6.5 GB だった。
   - 研究者の gse-next（`~/Desktop/S1_実施用_macOS/`・段 1）が動いているか（`pgrep -lf gse-next`）。動いていなければ研究者に伝える。自動で起動するかは確かめていない。
2. **Drive の 4 件**。
   - `~/gse-public-data/.tmp.driveupload` が空になったかと、Drive のログ（`~/Library/Application Support/Google/DriveFS/Logs/drive_fs.txt`）に `ITEM_UPLOAD_ALREADY_IN_PROGRESS` が新しく出ていないかを見る。
   - Drive の側の大きさを Drive の MCP で確かめる。フォルダ `mirror-desk` の id は `1bc9QjailSG33JBplYLuxc7ppfajYa8y-`。期待する大きさは、seg10 9,535,286・seg62 25,651,329・states10 28,528,639・states62 58,755,970 バイト。
   - 合えば、研究者に G-GEAR へ `next-session-ggear-public-data-refetch4.md`（枝 `docs/handoff-ggear-public-data`）を渡してもらう。
   - 合わなければ、4 件を tar に固め、Drive の同期の外から送る案を研究者に聞く。
   - 枝の `tasklist.md` に結果を書く。
3. **macOS の開発版でメモの欄を確かめる**（`tasklist.md` 3 の未チェック・前のタスクの判断 3 も一緒に）。
   - 空きの条件: 一からのビルドで約 5 GiB を使うので、13.5 GiB 以上あるときだけ作る。足りなければ止めて研究者に聞く。候補は VS Code の古い拡張（`openai.chatgpt-26.1123.91003` 約 1 GB・`anthropic.claude-code-2.1.333` 約 0.4 GB）。`ps -axo command | grep .vscode/extensions/` で動いていないことを確かめてから聞く。
   - `CARGO_TARGET_DIR=$HOME/.cache/gse-target` で作る。CI の macOS のビルドが走っている間は作らない（`pgrep -lf Runner.Worker`）。
   - 研究者の gse-next は止めない。同じ名前のプロセスへ AX を送らない（memory の jxa-same-name-process-ax-crosstalk）。
   - この Mac の研究者のアカウントで新しい段 1 の同意を押さない（`HOME` を一時フォルダにする）。
   - 確かめること: 挟む → 欄が出て焦点を取る → 日本語で打てる（変換の Enter で閉じない）→ Enter で閉じて焦点が元のアプリへ戻る → 戻すとメモが一度出る → 閉じると消える。2 回目以降の欄も出る。Tab で閉じない。共有外しが出すたびにかかる。
   - 終わったら `cargo clean`（`CARGO_TARGET_DIR` を付けて）で空きを戻すかを研究者に聞く。
4. 前のタスク `.steering/20261204-s1-form-schema-memo-check/tasklist.md` の残りのうち、本番の配備と配る版の G-GEAR の確かめは、3 名の配布物ができてから。今は手を付けない。

## 守ること
- `S1_PROBE_CONSENT_VERSION` はこの枝では `s1-self-trial-1` のまま。
- メモの文字を行・applog・invoke の引数・イベント・コンソールに出さない。
- NDJSON の生ログ・打鍵の時刻列を Codex に送らない。
- push は研究者に確かめてから。PR は作らない。
- 仕上げは /finish-task。/cross-review には Codex を加える。Codex は標準入力を閉じて（`</dev/null`）回す。閉じないと入力待ちで止まる（12-05）。
