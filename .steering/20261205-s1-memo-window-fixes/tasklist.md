# タスクリスト

## 1. テストを先に
- [x] 焦点を戻すかの判断（純粋な関数）のテスト
- [x] 出す前・出した後の順と隠す前の順を本文で縛る検査（変異つき）
- [x] Tab を食べる・blur を遅らせる・戻しで blur を捨てる、を本文で縛る検査（変異つき）

## 2. 直す
- [x] 不具合 1: 出すたびに affinity をかけ直して読み返す・出した後にも読み返す（Windows）／共有外しも同じ（macOS）
- [x] 不具合 2: 出す前の前面の窓を覚え、隠す前に戻す（Windows）
- [x] 不具合 3: Tab を食べる
- [x] blur を遅らせて戻しを先に通す（両 OS）

## 3. macOS
- [x] 同じ穴があるかを読んだ（判断 4・読んだだけ）
- [x] 開発版で確かめる（2026-12-06・再起動の後に空き 23 GiB・自動・`verification-macos.md`）。出す・日本語・Tab・行・共有外しは通った。新しい不具合 2 つ: M1（欄が隠れた後、打鍵が前面のアプリに届かない・`return` だけは届く）・M2（表示の「閉じる」が 1 回目の押しで効かない）
- [x] M1・M2 を直すか（研究者に聞く）→ 直す（判断 9）
- [x] CI run 47517667273（55e3afd2）で macOS の check（自前ランナー）が初めて緑になった。不具合 A の直しの後の本文で、macOS の lib テストとメモの窓の本文の検査が通った（画面の確かめではない）

## 4. 仕上げ
- [x] cargo test（lib 1546）・clippy `-D warnings`・fmt・tsc（macOS）
- [x] /cross-review 2 巡（Codex を加える・判断 5・6）と security-checker
- [x] G-GEAR への引き継ぎを書き直した（`.steering/_handoff/next-session-ggear-s1-memo-windows-check.md`）
- [x] push（研究者の確認の後・PR は作らない）。CI run 47480147253: Windows（自前・G-GEAR）の check は緑（lib 1588・メモの窓のテスト 6 本を含む）・frontend-check も緑。macOS の check は自前ランナー（この Mac）のディスクの門で止まった（空き 1 GiB・下限 8 GiB。前の 3 回と同じ理由で、コードの失敗ではない）
- [x] G-GEAR の実機で確かめ直した（`verification-windows.md`）: 直した 3 件は通った。新しい不具合 A（2 回目以降の欄が見えない）

## 5. 不具合 A（判断 7）
- [x] 本文の順の検査に「直に隠した後に tao の旗を下ろす」を足した（変異つき）
- [x] 直した（`hide_now` で `w.hide()` も呼ぶ）
- [x] /cross-review（Codex を加える・判断 7 の末尾）
- [x] push・CI run 47511073721: Windows（自前・G-GEAR）の check は緑（lib 1588・メモの窓のテスト 6 本を含む）・frontend-check も緑。macOS の check は、空きを作る前に始まったのでディスクの門で止まった（その後に空きを 14 GiB まで作った）
- [x] G-GEAR の実機で、2 回目以降の欄が見えることと残りの手の確かめ（`verification-windows.md` の 2 回目の節）: 不具合 A は直った（自動で 5 回続けて `WS_VISIBLE`・研究者の目でも毎回見えた）。前回の項目も崩れていない。手の確かめ（変換中の Tab・直後の打鍵・自動入力の候補・Snipping Tool）も通った。画面の共有は今回しない

## 6. 残りの片付け（2026-12-05）
- [x] tao の WARN の出どころをソースで読んだ（判断 8・直さない）
- [x] 前のタスクの引き継ぎ `next-session-gse-s1-form-schema-and-memo-check.md` を `_used/` へ移した（残りの項目は前のタスクの tasklist と今の引き継ぎにある）

## 7. macOS の M1・M2（判断 9）
- [x] 人の打鍵でも M1 が起きるか（研究者の手で 1 回・起きた）
- [x] 原因を開発版で測った（隠した後も GSE が active・key が別の窓へ）
- [x] 回帰の検査を先に（`hide_now` の順・条件・他のアプリを読まない・変異つき）
- [x] 直す（隠した後に条件つきで `NSApp.deactivate()`）
- [x] cargo test・clippy・fmt・tsc
- [x] 開発版で `verification-macos.md` の表を自動で通し直す
- [x] 研究者の手で M1・M2 を確かめる
- [x] /cross-review（Codex を加える）2 巡と security-checker（判断 10・11）
- [x] push（研究者の確認の後・PR は作らない）。CI run 47548239574 は全部緑（macOS の check・Windows の check（G-GEAR）・frontend-check）。Windows の層は変えていないので G-GEAR の実機の確かめ直しはしない
