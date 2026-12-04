# メモの欄の Windows の実機の確かめ（2026-12-05・G-GEAR・下見）

引き継ぎ: `.steering/_handoff/next-session-ggear-s1-memo-windows-check.md`

## 何で確かめたか（配る版ではない）

- 配る版（同意の版 s1-n3-2）はまだ無いので、研究者の選択で開発版で下見した。枝 `feature/s1-v050` の 060483f4 を `npx tauri build --debug --no-bundle --config '{"identifier":"com.johnd.gse-next.devtab"}'` で作った。同意の版は `s1-self-trial-1`（判断 4 のまま）。配る版ができたら短く確かめ直す。
- 切り離し: `USERPROFILE`・`HOME`・`GSE_DATASET` を scratchpad の一時フォルダに向け、O1 と段 1 の同意の印もそこにだけ置いた。`GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1`。研究者の gse-next は G-GEAR で動いていなかった。
- 進め方: 1 回目（日本語の入力・Enter・戻す）は研究者が手で行った。2 回目以降は研究者の許可を得て自動で行った。scratchpad の PowerShell の道具（アプリのコードではない）で開発版の窓を列挙し、タブの中心を合成クリックで押した。押す前に、押す点の下の窓が開発版のプロセスのものかを確かめた。キーは、前面がメモの窓のときだけ `keybd_event` で送った。閉じ方ごとに起動し直した（下の不具合 1 のため）。最後の焦点の戻りは研究者が手で確かめ直した。
- 結果は行の種類・`closed_by` の値・はい/いいえだけで書く。打鍵の時刻列は見ていない。

## 結果

| 項目 | 結果 |
|---|---|
| 1. 挟むと欄が出て焦点を取る | はい（各起動の 1 回目）。前面がメモの窓になる |
| 1. 日本語で打てる・変換の確定の Enter で閉じない | はい（研究者の手・1 回目） |
| 2. Enter | `enter` |
| 2. Esc | `esc` |
| 2. 欄の外を押す（開発版の本体の窓を押した） | `blur` |
| 2. 30 秒触れない | `timeout`（開いていた長さ 30,010 ms） |
| 2. 開いたまま Alt+F4 | `blur`。窓は壊れずに隠れる（窓の数は変わらない） |
| 2. 開いたまま Tab | `blur`。欄は隠れるが、**隠れたメモの窓が前面のまま残り**、次の Tab もその窓へ届いた（下の不具合 3） |
| 2. 開いたままタブで戻す | `return` にならない。`blur` が先に着き、その後に `shiori`（`on:false`）。タブを押した時点で欄の焦点が外れる（引き継ぎの「見送った指摘」の blur が先に着く件が、Windows では毎回起きる） |
| 3. 閉じた後に焦点が元のアプリへ戻る | **いいえ**（下の不具合 2） |
| 4. 戻すとメモが一度だけ出て、閉じると消える | **いいえ**（下の不具合 1。見せる窓が fail-closed で出ない） |
| 5. 自動入力がメモの文字を残さない | はい。終了の前と後に、WebView2 のユーザーデータ（開発版では exe の隣の `gse-next.exe.WebView2`）を `memo-probe` で UTF-8 と UTF-16 の両方で探して 0 件。`Web Data` は更新されていない（12-02 のまま）。2 回目の欄は出ない（不具合 1）ので、候補が出るかは見られていない |
| 5. 文字が行と applog に出ない | はい。NDJSON と gse-app.log に `memo-probe` は 0 件。`shiori_memo` の行のキーは `type`・`t`・`open_ts`・`closed_by` の 4 つだけ |
| 6. 撮影に写らない | 開いている間ははい。欄の矩形を `CopyFromScreen`（GDI）で撮ると、後ろの文書の窓だけが写り、欄は写らない（後ろの窓が写ることが対照）。Snipping Tool と画面の共有は試していない |

## 不具合（直すのは Mac 側の枝・ここでは直していない）

1. **欄は 1 回の起動で 1 回しか出ない。** 隠した直後に、メモの窓の display affinity を読み返すと `0x0` になっている（出す前は `0x11` = `WDA_EXCLUDEFROMCAPTURE`）。Enter・Esc・blur・timeout・Alt+F4・Tab・戻すのすべてで同じ。次に `show_now` が読み返すと外れているので、fail-closed で出さない。applog は `s1 memo window: could not show: display affinity read back is 0x0, not WDA_EXCLUDEFROMCAPTURE (fail-closed)`（`warn_once` なので 1 走行に 1 行だけ）。行は 2 回目以降すべて `closed_by: unavailable`（手の試しで 6 回連続）。戻したときの見せる窓も同じ理由で出ない。
   - タブの窓と overlay は出したままなので `0x11` が保たれている。メモの窓だけが隠す・出すを繰り返す。どの段で外れるか（`SW_HIDE` か、tao の `show()`/`hide()` か）は切り分けていない。
   - 直し方の候補（Mac 側で判断）: 出すたびに `SetWindowDisplayAffinity` をかけ直してから読み返す。
2. **閉じた後、焦点が元のアプリへ戻らない。** メモ帳を前面にしてタブを押し、Enter・Esc・Alt+F4 で閉じると、前面は開発版のタブの窓（`WS_EX_NOACTIVATE` を持つ）になった（自動で 3 回）。研究者が手で、Enter で閉じた直後に「abc」と打つと、メモ帳にもどこにも入らなかった。
   - 1 回目の手の試しの「すべて期待どおり」は、この点については誤りだった（研究者が後で訂正）。
   - 参加者が書き終えて Enter を押した直後の打鍵が、行き場を失う。
3. **Tab で閉じると、隠れたメモの窓が前面に残る。** 欄の `blur` で閉じるが、前面は隠れたメモの窓のまま。その後の打鍵は見えない窓へ行く。
4. （下見の道具による見込み）Enter の 1 回で `shiori_memo` の行が無かった。欄は隠れていたが、その直後に道具がプロセスを強制終了していた。同じ手順を繰り返すと行は出た。行が書き出される前に強制終了した見込みだが、確かめていない。

## 残したもの・消したもの

- 一時フォルダの記録（NDJSON・applog・同意の印）は確かめの後に消した。
- 確かめに使ったメモ帳のタブ（`fgtarget.txt`・`fg-enter.txt`・`fg-esc.txt`）は研究者のメモ帳のプロセスに残っている。閉じてよい。
- 開発版の exe と `gse-next.exe.WebView2` は作業ツリーのビルドの出力（`target/debug`）に残る。
