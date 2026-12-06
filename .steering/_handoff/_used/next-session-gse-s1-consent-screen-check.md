# 次のセッション（Mac）: 段 1 の 3 名の版（s1-n3-2）の同意の画面と「戻る時の感じ」を開発版で見る

作業ツリー `/Users/johnd/GSE-prototype-s1-arms`（枝 `feature/s1-v050`）。書いた日: 2026-12-06。研究者が選んだ次のタスク。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-consent-screen-check.md を読んで続けて。
```

## 何をするか

12-04 のタスク `.steering/20261204-s1-consent-n3-2-conditions/` の残り 2 行を閉じる。
- `tasklist.md` の「画面を見る（shim のハーネスか開発版）」（条件 6・19 の同意の画面 `src/components/S1ConsentPanel.tsx`）
- 同じく「開発版で画面を見る」（条件 17 の日の問いの「戻る時の感じ」 `src/components/DayQuestionCard.tsx`）
- メモの欄（条件 16）は 12-06 に開発版で見た（`.steering/20261205-s1-memo-window-fixes/verification-macos.md`）。もう一度見なくてよい。

## 先に読むもの
- `.steering/20261204-s1-consent-n3-2-conditions/` の `design.md`（とくに 60 行目の手動の確かめの注意）・`decisions.md`・`tasklist.md`。
- 同意文書の改訂案 `.steering/20261203-s1-consent-revision-adr060/consent-draft-s1-n3-2.md`（画面の文がこれと合うかを見る）。
- memory の `s1-consent-mark-single-file`（新しい版で同意を押すと本人の段 1 の問いが止まる）・`ui-changes-need-eyes`・`macos-app-visual-check-workflow`。

## 決めること（始めに確かめる）
- この枝の `S1_PROBE_CONSENT_VERSION`（`src-tauri/src/submission.rs:106`）は `s1-self-trial-1` のまま（変えない約束）。同意の画面がどの条件で s1-n3-2 の文を出すのか、開発版でその画面と日の問いのカードをどう出すのかを、コードで確かめてから方法を選ぶ。shim のハーネスか、一時の HOME の開発版か。日の問いのカードは、出る条件（挟んだ日・時刻）を満たす必要がある。
- 本人の版（`~/Desktop/S1_実施用_macOS/`・v0.1.49）と本人の同意の印（`~/.gse/s1_probe_consent`）には触れない。

## 開発版の作り方と測り方（12-06 に通った形）
- ビルド: `CARGO_TARGET_DIR=$HOME/.cache/gse-target VITE_GSE_DEBUG=1 npx tauri build --debug --no-bundle --config '{"identifier":"com.johnd.gse-next.devtab"}'`（差分なら 1〜2 分）。CI の macOS のジョブが走っている間は作らない（`pgrep -lf Runner.Worker`）。空きを先に見る（12-06 は約 20 GiB）。
- 起動: `HOME=<一時> GSE_DATASET=<一時>/dataset GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1 ~/.cache/gse-target/debug/gse-next`。一時の HOME なら同意の印はそこにだけできる。起動の直後は開発版が前面を取るので、10 秒ほど待ってから測る。
- 研究者の段 1 の gse-next が動いている間は、合成キーを打たない・AX で押さない（同じ名前の取り違え・memory `jxa-same-name-process-ax-crosstalk`）。12-06 の確かめでは研究者に止めてもらった。今回も止めてもらうか、目で見る確かめ（研究者が見る）にする。
- 12-06 の道具（swift の `focus`・`win`・`click`・`buttons` と sh の台本）は scratchpad にあり、消えている。要れば作り直す。
  - 窓の状態は `CGWindowListCopyWindowInfo` を pid で読む。
  - AX は pid ごとに `AXUIElementCreateApplication` で読む。システム全体の要素は -25204 で読めなかった。
  - 押すのは座標の CGEvent。
- 12-06 に踏んだ測りのワナ:
  - 押す座標が別のアプリの窓に重なると、そちらに当たる（テキストエディットの書式のバーに当たってメニューが開き、Apple Event が止まった）。
  - 台本の出力をパイプで grep に渡すと、台本が終わらずに残った（ファイルへ書いてから読む）。
  - 打つ前に前面のアプリを読み、違えば打たずに止める守りが要る（研究者が VSCode を前に出したことがあった）。
- 画面を見るのは目の確かめが要る（memory `ui-changes-need-eyes`・`feedback-look-before-asking-eye-judgement`）。この Mac では screencapture が使えない（memory `macos-app-visual-check-workflow`）。自分で見られない部分は、研究者に見てもらう点を絞って頼む。

## 守ること
- `S1_PROBE_CONSENT_VERSION` は `s1-self-trial-1` のまま。
- 研究者のアカウントで s1-n3-2 の同意を押さない。
- メモの文字・日の問いの答えを行・applog・コンソールに出さない。NDJSON の生ログを Codex に送らない。
- 直しが要れば `/fix-bug`。push は研究者に確かめてから。PR は作らない。仕上げは `/finish-task`。

## ほかに残っていること（この作業の外）
- 12-08 に本人の版を v0.1.52 へ入れ替える（`.steering/20261202-stage1-v050-overlay-focus/swap-runbook.md`）。v0.1.52 のタグと配布物はできている。v0.1.52 にメモの欄は入っていないが、本人の版の同意は `s1-self-trial-1` で、メモの欄は 3 名の版の機能なので要らない。
- 済んだのに `_handoff/` に残っている引き継ぎがある（`next-session-gse-s1-freeze-tools.md`・`next-session-gse-s1-prereg-adr060.md`・`next-session-gse-s1-main-window-and-consent.md`。どれも済んだかを tasklist で確かめてから `_used/` へ）。
- 12-04 のフォームの本番の配備と配る版の G-GEAR の確かめは、3 名の配布物ができてから（`.steering/20261204-s1-form-schema-memo-check/tasklist.md`）。
- 公開データの残り 4 件の取り直しは G-GEAR（研究者が渡す）。
