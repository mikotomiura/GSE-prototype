# 次のセッション（Mac）: 段 1 のしおりのメモの欄の不具合 3 件を直す

書いた日: 2026-12-05（Mac）。作業ツリー `/Users/johnd/GSE-prototype-s1-arms`、枝 `feature/s1-v050`（G-GEAR の下見のコミット 391822c4 まで）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-memo-window-fixes.md を読んで、§3 の順で進めて。
```

## 1. 先に読むもの

- G-GEAR の下見の結果: `.steering/20261204-s1-form-schema-memo-check/verification-windows.md`（不具合 1〜4 と閉じ方ごとの `closed_by`）
- 前のタスクの判断と残り: 同じフォルダの `decisions.md`（判断 1〜5）と `tasklist.md`
- 欄を作ったときの判断: `.steering/20261204-s1-consent-n3-2-conditions/decisions.md`（判断 6〜11。見送った指摘もここ）
- 焦点を取らない窓の作法（Windows・実測済み）: `src-tauri/src/s1_tab_window_windows.rs` と `.steering/20261202-stage1-tab-windows/decisions.md` 判断 4
- macOS の NSPanel の前面化: memory の nspanel-click-activates-app

## 2. 直すもの（G-GEAR の開発版の下見・2026-12-05）

コードは `src-tauri/src/s1_memo_window.rs`（Windows は `mod imp_windows`、約 224〜400 行）、`src/components/S1Memo.tsx`、行は `src-tauri/src/s1_memo.rs`。

1. **欄が 1 回の起動で 1 回しか出ない（Windows）。**
   - 原因: 隠した直後にメモの窓の display affinity を読み返すと、`0x0` に外れている。出す前は `0x11`（`WDA_EXCLUDEFROMCAPTURE`）。
   - 何が起きるか: `show_now` は出す前に `check_excluded_from_capture` で読み返すので、2 回目以降は fail-closed で出さない。行は `closed_by: unavailable` になり、戻すときに見せる窓も出ない。
   - かけているのは `setup()` の `exclude_from_capture` の 1 回だけ。
   - どの段で外れるか（`ShowWindow(SW_HIDE)` か tao の `show()`/`hide()` か）は、まだ切り分けていない。
   - 直し方の候補: `show_now` で毎回 `SetWindowDisplayAffinity` をかけ直し、読み返してから出す。読み返して外れていたら出さない（fail-closed）約束は残す。
   - タブの窓と overlay は出したままなので `0x11` が保たれている。隠す・出すを繰り返すのはメモの窓だけ。
2. **閉じた後、焦点が元のアプリへ戻らない（Windows）。**
   - 起きること: メモ帳を前面にしてタブを押し、Enter・Esc・Alt+F4 で閉じると、前面が開発版のタブの窓（`WS_EX_NOACTIVATE`）になる。閉じた直後に打った文字は、どこにも入らない。
   - 原因の見込み: `Mode::Write` は `show()`＋`set_focus()` で前面を取り、`hide_now` は `SW_HIDE` だけ。そのため Windows が z 順の次の窓（タブ）を前面にしている。
   - 直し方の候補: 出す前に `GetForegroundWindow` で前面の窓を覚えておき、隠すときに、その窓がまだ生きていれば前面に戻す。自分が前面のうちに呼べば、`SetForegroundWindow` の制限にかからない見込み。HWND は窓の取っ手にすぎず、記録には出さない。
   - Windows の `SetForegroundWindow` の制限は、一次資料（Microsoft Learn）で確かめてから使う。
3. **Tab で閉じると、隠れたメモの窓が前面に残る（Windows）。**
   - 起きること: 欄の `blur` で閉じて隠れるが、前面は隠れた窓のまま。その後の打鍵は見えない窓へ行く。
   - 2 と同じ直し（隠すときに元の窓へ戻す）で一緒に閉じる見込み。Tab で焦点を外にやらない形（欄で Tab を食べる）も比べる。
   - Alt+F4 と Tab の `closed_by` は、今は `blur` になる。この値を残すか分けるか（行種の値は 8 個のまま増やさないのが既定）を決める。
4. （見込み・未確認）Enter で閉じた直後にプロセスを強制終了すると、`shiori_memo` の行が無かった。行を書き出す前に落ちた見込み。研究者の操作では起きないので、直すかどうかは確かめてから決める。

あわせて決めること:
- 欄を開いたままタブを押して戻すと、`return` ではなく先に `blur` が着く。前のセッションで見送った「blur が戻しより先に着く（区間の世代 ID）」が、Windows では毎回起きる。
- 今回いっしょに直すか、引き続き見送るかを研究者に AskUserQuestion で聞く。直さない場合は、分析の側（道具 2 の介入の区間）が `blur` の後の `shiori on:false` を戻しとして読めるかを確かめる。

macOS: 同じ不具合が macOS にあるかは、まだ見ていない。焦点の戻りと、2 回目に欄を出せるかは、macOS でも起こりうる。前のタスクの tasklist §3 の macOS の開発版での確かめは、ディスクの空きが 8 GiB 未満のため止まっている（2026-12-05 に 3.8 GiB）。

## 3. 進め方

1. `/start-task`（タスク名の案は `s1-memo-window-fixes`）。
2. 直す前にテストを足す。
   - OS に依存しない部分（どの閉じ方で何を戻すか、出す前の確かめの順）は、関数に切り出して `cargo test` で守る。
   - Windows の API の部分は、macOS ではコンパイルされない（memory の windows-only-code-needs-ci）。CI の windows のジョブで、コンパイルとテストを通す。
3. 直す（§2 の 1〜3）。Rust は `rust-standards` と `architecture-rules` の Skill に従う。unsafe は Win32 の呼び出しに限り、SAFETY の注を書く。
4. macOS で同じ穴があるかを読み、あれば同じ約束で直す。読んだだけで確かめていないことは、そう書く。
5. ディスクの空きが 8 GiB 以上になっていれば、macOS の開発版で確かめる。
   - 起動は `HOME` を一時フォルダにして行う（前のタスクの判断 3）。
   - AX は開発版の pid にだけ当てる。
   - 日本語の入力は研究者に打ってもらう。
   - 空きが足りなければ、確かめずに次へ進み、そう記録する。
6. `/finish-task` の流れで `/cross-review` を回す（Codex を加える）。push は研究者に確かめてから行い、PR は作らない。
7. G-GEAR への引き継ぎを書き直す（`next-session-ggear-s1-memo-windows-check.md`）。確かめ直すのは不具合 1〜3 と、まだ見ていない次の 3 つ。
   - 2 回目の欄での自動入力の候補
   - Snipping Tool での撮影
   - 画面の共有での撮影

   配る版ができる前でも、開発版でまた下見してよい（研究者の選択による）。

## 4. 守ること

- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49）を止めない。同じ名前のプロセスに AX を当てない（memory の jxa-same-name-process-ax-crosstalk）。
- この Mac の研究者のアカウントで、新しい版の段 1 の同意を押さない（memory の s1-consent-mark-single-file）。
- 同意の版 `S1_PROBE_CONSENT_VERSION` は、この枝では `s1-self-trial-1` のまま。
- メモの文字を行・applog・invoke の引数・イベント・console に出さない。この約束は `S1Memo.tsx` の冒頭のコメントにある。直すときに新しい経路を作らない。
- NDJSON の生ログと打鍵の時刻列を Codex に送らない。
- ビルドは `CARGO_TARGET_DIR=$HOME/.cache/gse-target`。ディスクの空きが少ない。この Mac は CI の自前ランナーで、空きが 8 GiB 未満だと落ちる。
- G-GEAR の作業は G-GEAR に任せる。Windows の実機での確かめは、Mac から行わない。
