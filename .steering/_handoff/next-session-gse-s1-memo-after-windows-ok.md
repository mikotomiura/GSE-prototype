# 次のセッション（Mac）: 段 1 のメモの欄の直しの残り（Windows の実機の確かめは済んだ）

作業ツリー `/Users/johnd/GSE-prototype-s1-arms`（枝 `feature/s1-v050`）。書いた日: 2026-12-05。

## 入口の文

```
.steering/_handoff/next-session-gse-s1-memo-after-windows-ok.md を読んで続けて。
```

## 先に読むもの
- `.steering/20261205-s1-memo-window-fixes/decisions.md`（判断 1〜7）と `tasklist.md`。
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

## 残っていること

（2026-12-05 の続きのセッションで 2 と 4 は済んだ（判断 8・`_used/` へ移した）。1 は空きが 9.6 GiB で行えなかった。CI run 47517667273 で macOS の check は緑。）

1. **macOS の開発版での確かめ**（`tasklist.md` 3 の未チェック・判断 4 で読んだだけ）。
   - ビルドの前に `df -h /` を見る。一からのビルドは数 GiB を使うので、下限 8 GiB を割りそうならやめる。
   - `CARGO_TARGET_DIR=$HOME/.cache/gse-target` で作る。
   - 研究者の gse-next（`~/Desktop/S1_実施用_macOS/`）は止めない。同じ名前のプロセスへ AX を送らない（memory の jxa-same-name-process-ax-crosstalk）。
   - この Mac の研究者のアカウントで新しい段 1 の同意を押さない（`HOME` を一時フォルダにする）。
2. **（任意）tao の WARN**。G-GEAR の applog に `NewEvents emitted without explicit RedrawEventsCleared` の対が出た。時刻は、見せる表示の「閉じる」のときと、開いたまま戻したとき。
   - 動きに害は無かった。
   - `w.hide()` を足したことで増えたのかは分かっていない。
   - 見るなら tao 0.34.5 の Windows のイベントループで、どこから出る警告かを読む。
3. 前のタスク `.steering/20261204-s1-form-schema-memo-check/tasklist.md` の未チェック:
   - HOME を一時フォルダにした開発版での確かめ（判断 3）。1 と一緒に行える。
   - 本番の配備（3 名の配布物ができたとき）。
   - 配る版での G-GEAR の確かめ。
4. `.steering/_handoff/next-session-gse-s1-form-schema-and-memo-check.md` がまだ `_handoff/` にある。済んでいれば `_used/` へ移す（前のタスクの tasklist を読んで判断する）。

## 守ること
- `S1_PROBE_CONSENT_VERSION` はこの枝では `s1-self-trial-1` のまま。
- メモの文字を行・applog・invoke の引数・イベント・コンソールに出さない。
- NDJSON の生ログ・打鍵の時刻列を Codex に送らない。
- push は研究者に確かめてから。PR は作らない。
- 仕上げは /finish-task。/cross-review には Codex を加える。Codex は標準入力を閉じて（`</dev/null`）回す。閉じないと入力待ちで止まる（12-05）。
