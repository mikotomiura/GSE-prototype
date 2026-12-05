# 次のセッション（Mac）: メモの欄の macOS の不具合 M1・M2 を直す

作業ツリー `/Users/johnd/GSE-prototype-s1-arms`（枝 `feature/s1-v050`）。書いた日: 2026-12-06。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-memo-macos-focus-fix.md を読んで続けて。
```

## 先に読むもの
- `.steering/20261205-s1-memo-window-fixes/verification-macos.md`（M1・M2 の事実と測り方）。
- 同じフォルダの `decisions.md`（判断 1〜8。とくに判断 4 の macOS の読み・判断 2 の Windows の焦点の戻し）と `tasklist.md`。
- コード: `src-tauri/src/s1_memo_window.rs` の `mod imp`（macOS）の `make_panel`・`hide_now`・`show_now`（`orderFrontRegardless`・`order_out`）と `overlay_panel::convert_overlay_to_panel`。

## 不具合
- **M1**: 欄が Enter・Esc・blur・timeout・表示の「閉じる」で隠れた後、前面のアプリ（テキストエディット）は前面のまま・AX でも本文が focused なのに、打鍵が届かない。そのアプリを一度押すと届く。開いたままタブで戻した（`return`）ときだけは届いた。合成キーで測った。
- **M2**: 戻したときの表示の「閉じる」が 1 回目の押しで効かず、2 回目で隠れる（非アクティブの窓の WebView の最初の押し・`acceptsFirstMouse` の見込み）。

## やること（この順で）
1. `/start-task`（または今のタスクに判断 9 として足す）→ `/fix-bug`。
2. **人の打鍵でも M1 が起きるかを研究者の手で 1 回確かめる**（合成キーだけの事実なので）。研究者の段 1 の gse-next は記録を止めてもらう（12-06 は研究者が終了した。確かめの後に起動し直してもらう）。
3. 原因を確かめる。打鍵の行き先（隠れた欄・どこにも無い・別の窓）を決める。AX の権限がある道具（osascript など）でシステム全体の焦点を読む。
4. 直し方の候補（確かめてから選ぶ）:
   - 出す前に前面のアプリ（`NSWorkspace.frontmostApplication`）を覚え、隠すときにその key の窓を戻す（Windows の不具合 2 と同じ型・判断 2）。他のアプリの窓の持ち主を読む口の禁止（`s1_tab_guard`）に触れない形にする。
   - 隠す前に `resignKeyWindow` などで key を手放す。
   - M2 は、表示の窓の WebView で最初の押しを受ける（`acceptsFirstMouse`）か、表示の閉じ方を変える。
5. 本文の検査（変異つき）・cargo test・clippy・tsc。macOS の開発版で `verification-macos.md` の表をもう一度通す（自動でよい・研究者の 12-06 の指示）。
6. /cross-review（Codex を加える・`</dev/null`）と security-checker。
7. push は研究者に確かめてから。PR は作らない。Windows に変更が及ぶなら G-GEAR で確かめ直す。

## 開発版の作り方と測り方（12-06 に通った形）
- `CARGO_TARGET_DIR=$HOME/.cache/gse-target VITE_GSE_DEBUG=1 npx tauri build --debug --no-bundle --config '{"identifier":"com.johnd.gse-next.devtab"}'`（ビルドは残してある・差分で済む）。CI の macOS のビルドが走っている間は作らない（`pgrep -lf Runner.Worker`）。空きを先に見る（12-06 は 23 GiB）。
- 起動: `HOME=<一時> GSE_DATASET=<一時>/dataset GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1 ~/.cache/gse-target/debug/gse-next`。段 1 の同意は開発版の窓で押す（印は一時の HOME にだけできる）。
- 研究者の gse-next が動いている間は、合成キーを打たない（本人の記録に入る）・AX で押さない（同じ名前の取り違え・memory の jxa-same-name-process-ax-crosstalk）。
- 窓の状態は `CGWindowListCopyWindowInfo` を pid で読む（画面上・`kCGWindowSharingState`・前面のアプリ）。押すのは座標の CGEvent。前面の相手はテキストエディットの新しい書類で、入ったかは書類の本文で読む。12-06 の swift の道具は scratchpad にあったので消えている。作り直す。

## 守ること
- `S1_PROBE_CONSENT_VERSION` はこの枝では `s1-self-trial-1` のまま。
- メモの文字を行・applog・invoke の引数・イベント・コンソールに出さない。
- NDJSON の生ログ・打鍵の時刻列を Codex に送らない。
- 仕上げは /finish-task。

## ほかに残っていること（この作業の外）
- 公開データの残り 4 件は tar にして Drive のマイドライブの直下へ上げた（3 個に分けた）。G-GEAR の取り直しは枝 `docs/handoff-ggear-public-data` の `next-session-ggear-public-data-refetch4.md`。研究者が G-GEAR へ渡す。
- 前のタスク `.steering/20261204-s1-form-schema-memo-check/tasklist.md` の本番の配備と配る版の G-GEAR の確かめは、3 名の配布物ができてから。
