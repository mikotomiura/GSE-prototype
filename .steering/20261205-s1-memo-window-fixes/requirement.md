# 段 1 のしおりのメモの欄の窓の不具合を直す（s1-memo-window-fixes）

## 背景

G-GEAR の開発版の下見（2026-12-05・`.steering/20261204-s1-form-schema-memo-check/verification-windows.md`）で、
メモの欄の窓（`s1-memo`）に Windows の不具合が 3 件見つかった。

1. 欄が 1 回の起動で 1 回しか出ない。隠した後に display affinity が `0x0` に外れ、次に出すときの読み返しで fail-closed になる（行は `closed_by: unavailable`、戻したときの見せる窓も出ない）。
2. 閉じた後、焦点が元のアプリへ戻らない。前面が開発版のタブの窓になり、閉じた直後の打鍵がどこにも入らない。
3. Tab で閉じると、隠れたメモの窓が前面に残り、その後の打鍵が見えない窓へ行く。

あわせて、欄を開いたままタブで戻すと、`return` より先に `blur` が着く（前のセッションで見送った件が Windows では毎回起きる）。

引き継ぎ: `.steering/_handoff/next-session-gse-s1-memo-window-fixes.md`

## ゴール

- 欄を何度でも出せる（出すたびに共有から外し、読み返して外れていたら出さない約束は残す）。
- 書く欄を閉じたら、焦点が欄を出す前の窓へ戻る（ユーザーが自分で別の窓へ移ったときは奪い返さない）。
- Tab で欄が閉じない（一行の欄で Tab を食べる）。
- 欄を開いたままタブで戻すと `closed_by: return` になる。

## スコープ

### 含むもの
- `src-tauri/src/s1_memo_window.rs`（Windows: affinity のかけ直し・前の窓へ焦点を戻す／macOS: 出すたびの共有外しのかけ直し）
- `src/components/S1Memo.tsx`（Tab を食べる・blur を少し遅らせて戻しを先に通す）
- OS に依存しない判断の関数とテスト、本文を読む静的な検査
- G-GEAR への確かめの引き継ぎの書き直し

### 含まないもの
- `closed_by` の値を増やすこと（8 個のまま・Alt+F4 は `blur`）
- 強制終了で行が落ちる件（不具合 4・直さず記録だけ）
- Windows の実機での確かめ（G-GEAR に任せる）
- 同意の版の変更（`s1-self-trial-1` のまま）

## 受け入れ条件

- [ ] `cargo test`（macOS）・clippy `-D warnings`・fmt・tsc が緑
- [ ] CI の windows のジョブでコンパイルとテストが通る
- [ ] 焦点を戻す判断・blur と戻しの順の判断が、テストで縛られている
- [ ] メモの文字を外へ出す新しい経路を作っていない（`memo_text_leaks` が緑）
- [ ] G-GEAR への引き継ぎを書き直した

## 関連ドキュメント

- `.steering/20261204-s1-form-schema-memo-check/`（下見の結果・判断 1〜5）
- `.steering/20261204-s1-consent-n3-2-conditions/decisions.md`（欄を作ったときの判断 6〜11）
- `.steering/20261202-stage1-tab-windows/decisions.md` 判断 4

## 運用メモ
- /reimagine 適用: No
- 理由: 直し方は引き継ぎで決まっている小さなバグ修正（研究者の回答・2026-12-05）
