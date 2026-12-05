# 重要な設計判断

## 判断 1: 研究者の回答（2026-12-05・AskUserQuestion）

- blur が戻しより先に着く件: **今回直す**。blur の知らせを少し遅らせ、その間に戻しが着いたら blur を捨てる。
- Tab と Alt+F4: **Tab は欄で食べる（Tab では閉じない）・Alt+F4 は `blur` のまま**。`closed_by` の値は 8 個のまま。
- 強制終了で行が無かった件（不具合 4）: **直さず記録だけ**。行は logger のスレッドへ channel で渡すので、強制終了ではどの行種も落ちうる（メモの欄に固有ではない）。研究者の操作では起きない。
- /reimagine: 使わない。

## 判断 2: 焦点の戻しで読むもの（私の判断・2026-12-05）

- 前面の窓は `GetForegroundWindow` の取っ手を比べるだけにした。戻す先が別の窓に入れ替わった（取っ手の使い回し）かを確かめるのに `GetWindowThreadProcessId` を使う案は採らなかった。`s1_tab_guard` が他の窓の持ち主を読む口として禁じている名前で、メモの窓にも同じ線を引く（本文の検査で縛った）。
- 代わりの限界: 欄を開いている間（長くて 5 分）に元の窓が閉じられ、取っ手が別の窓に使い回されると、その窓を前面にしうる。Microsoft Learn の `IsWindow` は「window handles are recycled」と書いている。起きても前面が別の窓になるだけで、記録には影響しない。
- 見せる窓（Read）で覚えた窓は、見せている間にユーザーが別のアプリへ移っていても、「閉じる」を押すと最初に覚えた窓へ戻る（押すまで前面を知る手段を持たない）。

## 判断 3: blur を待つ長さ（私の判断・2026-12-05）

- 600 ms。タブは押して離したときに戻すので、blur（押したとき）から戻しまでに押している長さと IPC が入る。短いと戻しが blur になり、長いと本当に外を押したときの閉じた時刻が遅れる（行の `t` が最大 600 ms 遅れる）。区間は秒の単位で使うので、遅れより戻しの取り違えを避ける方を取った。
- 押している長さが 600 ms を超えると、今までどおり blur が先に着く（`blur` の行の後に `shiori on:false`）。

## 判断 4: macOS は読んだだけ（2026-12-05）

- 共有外しのかけ直しは macOS にも入れた（Windows と同じ約束）。macOS で隠すと外れるかは確かめていない。
- 焦点: macOS の欄は非アクティブの NSPanel で、アプリを前に出さずに key になり、隠すと key は前のアプリの窓へ戻る作りになっている（コードの注釈）。Windows の不具合 2・3 と同じ穴は、読んだ範囲では無い。ただし開発版で確かめていない。
- Tab を食べる・blur を待つ直しは画面の側なので、macOS にも効く。
- 開発版での確かめは、ディスクの空きが 3.4 GiB（下限 8 GiB）のため行っていない。

## 判断 5: /cross-review 1 巡目の指摘の扱い（私の判断・2026-12-05）

Claude（code-reviewer）・Codex（gpt-6-astra・29,964 トークン・本線の台帳に記帳）・security-checker。Codex は本線の台帳の固定の引数で、worktree の未コミットの差分を secrets-filter に通して手で回した（memory の codex-budget-ledger-main-repo）。

- 採用（重なった指摘）:
  - 読み返しが出す前だけ（Claude HIGH・security MEDIUM）→ 出した後にも読み返し、外れていれば Err（呼び出し側が隠して `on_fail`）。両 OS。外れる段を切り分けていないので、出す段で外れても見逃さない。
  - `PREV_FG` を 0 で上書きする（Claude MEDIUM・Codex P2）→ 0 では上書きしない。見せる窓を押して前面にした後に挟んでも、元の窓を失わない。隠すたびに取り出して 0 に戻る。
  - テストが縛り切れていない（Claude MEDIUM・security LOW・Codex P3）→ 読み返しの結果を返す・外れを Err にする・`blurTimerRef` の代入・`BLUR_GRACE_MS` の範囲（200〜2000）・focus の受け手・待つ間の時間切れの停止を縛り、変異を足した（窓 9 本・画面 8 本）。macOS の変異は `show_now` の中だけを変える形にした（`make_panel` に同じ行がある）。
  - 変換中の Tab を食べない（Claude LOW・Codex P2）→ Tab の判定を変換中の判定より前へ。IME が使った Tab は key が "Tab" で届かない（keyCode 229）ので、当たるのは IME が通した Tab だけ。G-GEAR で変換中の Tab を確かめる項目を引き継ぎに足した。
- 採用（Codex だけ）: blur を待つ間に 30 秒の時間切れが先に閉じうる（P2）→ 待つ間は時間切れを止め、焦点が戻ったら数え直す。
- 採らない:
  - 画面のイベント順を fake timer で縛る（Codex P3）: フロントのテストの仕組みが repo に無い（package.json に test が無い）。本文の検査と G-GEAR の実機で見る。
  - `SetForegroundWindow` の失敗を数えて走行の終わりに出す（Claude LOW）: 1 走行 1 回の警告で、下見で再発したかは分かる。

## 判断 6: /cross-review 2 巡目（1 巡目の直しの差分だけ）の指摘の扱い（私の判断・2026-12-05）

Codex（24,048 トークン・本線の台帳で今日 142,112 / 4 回）と Claude（code-reviewer）。対象は 1 巡目に見た差分と直した後の差分の差。どちらも新しい不具合は無し。
- 採用（両者一致）: 焦点が戻った後の時間切れの数え直し（`armIdle`）をテストが縛っていない → 縛り、外す変異を足した。
- 採用（Claude だけ）:
  - Tab の判定に `e.keyCode !== 229` を足した。WebKit（macOS）は IME が使ったキーでも 229 のまま key に本来のキーを入れることがあり、変換中の Tab を食べるおそれがある（Chromium の WebView2 では key が "Process" で届く）。閉じる・漏れる害は無いが、変換の操作を妨げない側に倒した。
  - Tab の判定を変換中の判定の後ろへ動かす変異を足した。
  - 出した後の読み返しが関数の末尾にあることで縛った（Read の分岐の中だけに置いても通っていた）。両 OS。

## 判断 7: 不具合 A（2 回目以降の欄が見えない）の直し方（私の判断・2026-12-05）

- 事実（G-GEAR の確かめ・`verification-windows.md`）: 2 回目以降に出した欄は `WS_VISIBLE` が無いまま前面になり、打鍵を取った。
- 原因（tao 0.34.5 のソースで確かめた・実機では未確認）: `set_visible` は tao の持つ `WindowFlags::VISIBLE` を変え、
  `apply_diff` は旗に差があるときだけ `ShowWindow` を呼ぶ（`platform_impl/windows/window_state.rs`）。
  `WM_SHOWWINDOW` から旗を合わせ直す処理は無い。`set_focus` は旗が立っていれば `force_window_active` を呼ぶ
  （`window.rs`）。こちらは `ShowWindow(h, SW_HIDE)` を直に呼んで隠していたので旗が立ったまま残り、
  2 回目の `window.show()` は何もせず、`set_focus()` が隠れた窓を前面にした。
- 直し: `hide_now` で、焦点を戻して直に隠した後に `w.hide()` も呼んで旗を下ろす（旗が下りていれば何もしない）。
  見せる（Read）は直の `SW_SHOWNOACTIVATE` のままで旗は下りたままなので、隠すときの `w.hide()` は何もしない。
- 却下: 出す方を直の `ShowWindow(SW_SHOW)` にする案。tao の `set_focus` は旗を見て何もしなくなり、
  前面を取る処理（`force_window_active`）を自前で書くことになる。隠す方をすべて tao にする案も採らない。
  見せる（Read）の窓は直に出していて旗が立たないので、tao の `hide()` では隠れない。
- macOS は同じ穴を持たない（出すのは `orderFrontRegardless`・隠すのは `order_out` で、どちらも tao の `show`／`hide` を経ない）。
- 確かめ: 本文の順の検査に「直に隠した後に `w.hide()`」を足し、外す変異で赤になることを検査した
  （この Mac は空きが 610 MiB でビルドしない。同じ論理を Python で写して確かめ、本番は Windows の CI）。
- 前提（code-reviewer の指摘）: 見せる（Read）の間は窓が見えていても tao の旗は下りている。この間に tao の旗を変える呼び出し（`set_always_on_top`・`set_focusable` など）が入ると、`apply_diff` の末尾の `SW_HIDE` で見せている窓が黙って隠れる。今はこの窓に実行中に旗を変える呼び出しは無い（`lib.rs` は emit だけ・2026-12-05 に grep で確かめた）。足すときはこの前提を崩さないこと。
- tauri の `hide()` はメインスレッドから呼ぶと同期で効く（tauri-runtime-wry 2.10.0 の `send_user_message` を code-reviewer が読んだ）。`CloseRequested`（Alt+F4）の中から呼ぶ道は、G-GEAR の次の確かめで固まらないことを見る。
- /cross-review（code-reviewer・Codex 212,082 トークン。Codex がウェブで tauri の版を引いたため 1 回の上限 30,000 を超えた。最初の 1 回は標準入力を待って止まったので止め、`</dev/null` を付けて回し直した）:
  - 採った: 隠す方の検査は直す前の形（取っ手があるときは `w.hide()` を通らない `match`）も通していた（Codex の指摘・P2）。そこで次の 3 つを足した。関数の最後の文が旗を下ろす `if let` であること。`return`・`None =>`・`else` が無いこと。早く抜ける変異。直す前の本文（d8beb5a1）が赤になることを Python で写して確かめた。
  - 前提として書いた: Read の間は旗が下りている（上記）。
  - 採らない: Write が開いている間に Read を出したときに焦点が残る点（Codex の P2・要確認）。戻しは欄を `return` で閉じてから見せるので、開いたまま Read に入る道は今は無い。

## 判断 8: G-GEAR の applog に出た tao の WARN の読み（私の判断・2026-12-05・ソースを読んだだけ）

- 出どころ（tao 0.34.5 `platform_impl/windows/event_loop/runner.rs` の `move_state_to`）:
  - `NewEvents emitted without explicit RedrawEventsCleared` は、状態が `HandlingRedrawEvents`（`WM_PAINT` を配っている間）のときに、描画以外のイベントが同期で届き、`HandlingMainEvents` へ移るときに出る。
  - `RedrawEventsCleared emitted without explicit MainEventsCleared` は、その後に `HandlingMainEvents` から `Idle` へ移るときに出る。
  - どちらの分岐も、欠けた `RedrawEventsCleared`・`MainEventsCleared` を tao が自分で補ってから先へ進む。イベントは捨てない。対で出るのは、この 2 つの遷移が続けて起きるため。
- 当てはまる道: 隠すときの `ShowWindow(SW_HIDE)` と `SetForegroundWindow` は、`WM_SHOWWINDOW`・`WM_WINDOWPOSCHANGED`・`WM_ACTIVATE` などを窓へ同期で送る。これが描画の配りの途中に重なると、tao の窓のイベント（Focused・Moved など）が上の遷移を起こす。
- `w.hide()` を足したことで増えたか: 見せる表示（Read）の「閉じる」でも出ている。Read の間は tao の旗が下りているので、`w.hide()` は何もしない（判断 7）。だから少なくとも Read の対は `w.hide()` からではない。開いたまま戻した（Write の `return`）方は `w.hide()` が `ShowWindow(SW_HIDE)` をもう 1 回呼ぶので、寄与が無いとは言えない。ただし、どちらの道も行と画面は正しかった（`verification-windows.md` の 2 回目）。
- 扱い: 直さない。動きに害は無く、tao がイベントの順を補っている。実機で `w.hide()` の有無を比べることはしていない。

## 判断 9: macOS の M1 の原因と直し方（私の判断・2026-12-06・開発版で測った）

- 人の打鍵でも M1 は起きた（研究者の手で 1 回・開発版）。
- 測った事実（開発版に一時の切り替えを入れて測り、測った後に外した）:
  - 今の隠し方: 隠した後も GSE の `NSApp.isActive()` は真、key は欄から GSE の別の窓へ移る。打鍵は届かない（3 回中 0 回）。
  - 隠した後に `NSApp.deactivate()`: active が外れ、key は無くなる。届いた（4 回中 3 回。届かなかった 1 回は研究者が VSCode を前に出していた）。
  - 前面のアプリを覚えて `activateWithOptions` で呼び直す・`yieldActivation` してから呼び直す・`makeFirstResponder(nil)` してから隠す: どれも届かない。
  - タブを一度 key にしてから返す: 届いた（3 回中 3 回）。`return` で届いていた理由と合う。ただし private の振る舞いに頼る形なので採らない。
- 素の AppKit の試験のアプリ（最初から非アクティブのパネル）では、今の隠し方でも届いた。後から非アクティブの印を付けたタブを押すと、押しも打鍵も試験のアプリに届かず、テキストエディットにも届かない別の型も見えた。GSE の窓が後から NSPanel に差し替えられることが関わっていると見ているが、切り分けていない。
- 採る直し: `orderOut` の後に `NSApp.deactivate()`。出す前に GSE の普通の窓が key で active だったときは呼ばない（研究者がダッシュボードを使っていた場合に、それを退かせない）。
- M2（表示の閉じるが 1 回目で効かない）: 今の作りで 3 回（開いたまま戻す 2 回・Enter の後に戻す 1 回）、直しの候補で 4 回、どれも 1 回目の押しで隠れた（座標の CGEvent）。再現しなかった。直した版で研究者の手で確かめる。
- 測りの注意: 前の測りで M1 の状態が残っていると対照も届かない。毎回テキストエディットを押して対照（1 文字）が届くことを確かめてから測った。テキストエディットに出たメニューが Apple Event を止めたことが 2 回あった（押しが書式のバーに当たった）。

## 判断 10: 判断 9 の /cross-review 1 巡目の指摘の扱い（私の判断・2026-12-06）

Claude（code-reviewer）・Codex（本線の台帳から範囲 `d7899d6c..084b40cb` で wrapper を回した）・security-checker。
- 採用:
  - 「使っていたか」を key の窓が NSPanel でないかで決めていた（Claude MEDIUM）→ GSE には NSPanel でない窓が主窓の他にもある（手跡の背景の窓・招待の設定の窓）。背景の窓が key に残ると「使っていた」と読み、次から退かせなくなる。key の窓を、label で引いた主窓（`main`）・招待の設定の窓（`invitation-settings`）の NSWindow と取っ手で比べる形にした。
  - 欄が出ている間に研究者が GSE の主窓へ移ると、blur で閉じた直後に GSE を退かせる（Codex P2・Claude MEDIUM）→ 隠す直前にも「使っているか」を読み、使っていれば退かせない。
  - 見えている間に出し直すと覚えた値を上書きする（Codex P2・Claude LOW）→ 見えていないときだけ覚える。今の呼び出し元では起きない道（`s1_memo_open` は開いている間は出さない・Read は欄が開いている間は出さない）。
  - 状態の移り変わりを縛っていない（Codex P2）→ 退かせるかの判断を純粋な関数 `should_let_go` に出し、5 つの組をテストで縛った。
  - 本文の検査が語の有無と順だけで、足した文・包んだ条件を見逃す（Claude MEDIUM）→ `hide_now` の Ok の枝・`app_in_use` を、注釈と空白を除いて丸ごと照合する。`WAS_IN_USE` の出る数を macOS の層で 3（宣言・書く・読んで消す）に固定。変異 12 本で赤を確かめた。
  - メインスレッドでないときに黙って抜ける（Claude LOW）→ `warn_once` を残す。
- 採らない: GSE が active でないときも `deactivate()` を呼ぶ（security LOW）。AppKit では何も起きない。
- 直した後の開発版: Enter・Esc・blur（2 回）・timeout・`return`・Enter の後に戻した表示の閉じる、のどれも閉じた直後の打鍵がテキストエディットに入った。研究者が GSE の主窓を使っている間に欄を出す道は、主窓を押すと開発版の画面の操作に当たりうるので、自動では通していない。

## 判断 11: 判断 9 の /cross-review 2 巡目（判断 10 の差分だけ）の指摘の扱い（私の判断・2026-12-06）

Claude（code-reviewer）は HIGH・MEDIUM なし・1 巡目の 7 件はすべて閉じたと判定。Codex は P1 1 件・P2 2 件。
- Codex P1「主窓を押したときの blur が、主窓が key になるより先に走ると退かせる」: 開発版で、欄が出ている間に主窓の題名のバー（テキストエディットに重ならない所）を押した。欄は閉じ、GSE は前面のまま主窓が key だった（1 回）。画面の側は blur の後 600 ms 待って閉じる（判断 3）ので、その間に主窓が key になる。直さない。
- Codex P2「主窓・設定の窓の子のダイアログが key だと使っていないと読む」: GSE の主窓・設定の窓はネイティブのダイアログを出さない（Claude も同じ読み）。直さない。
- Codex P2「本文の照合は振る舞いを確かめない」: 退かせるかの判断は `should_let_go` のテストで縛り、振る舞いは開発版で確かめた。macOS の窓の振る舞いを自動のテストで確かめる仕組みは repo に無い。直さない。
- 採用（Claude LOW）:
  - 閉じる要求（`CloseRequested`）で、窓のイベントを配っている間に窓の取っ手を読まないよう、`hide_now` の直の呼び出しをメインスレッドへ回す `hide` に変えた（macOS の層だけ）。
  - `ns_window()` の失敗を黙って「使っていない」にしない（`warn_once`）。警告の旗の注釈を「最初の 1 件だけ」に直した。
  - 使っていたと数える窓の label が実際の窓の label と食い違わないことを縛るテストを足した（`INVITATION_SETTINGS_LABEL` の値・主窓に label を書いていないこと）。
- 直した後の開発版: Enter・blur の後の打鍵が入った。lib 1549 本・clippy・fmt。
