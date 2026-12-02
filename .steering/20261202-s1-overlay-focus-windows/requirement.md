# 段 1 の問いのカード（overlay）が Windows で焦点を取らないかを測って直す

引き継ぎ: `.steering/_handoff/next-session-gse-s1-overlay-focus-windows.md`（Mac・2026-12-02）。枝 `feature/s1-v050`。
G-GEAR（Windows 11）の worktree `C:/wt/s1-overlay-focus-win` で行う。

## 背景

macOS では問いのカードを押すたびにアプリが前面に出ていた（`.steering/20261202-stage1-v050-overlay-focus/decisions.md` 判断 1・2 で直した）。焦点を奪うと本人の書いているアプリから打鍵が外れ、問いの代価（問うと手がどれだけ止まるか）の記録を汚す。

Windows の overlay は、作りを読む限り同じ穴がある（未測定）: 窓の作りに `focused(false)` が無い・`WS_EX_NOACTIVATE` も `WM_MOUSEACTIVATE` の `MA_NOACTIVATE` も無い・`Overlay.tsx` がカードを出すときに `win.show()` を呼び、`lib.rs` の `show_s1_overlay` も `show()` を呼ぶ。右の縁のタブの Windows の窓（`s1_tab_window_windows.rs`）は焦点を取らない作りを実機で確かめてある（`.steering/20261202-stage1-tab-windows/decisions.md` 判断 4）。

## ゴール

段 1 の Windows で、問いのカードが出ても押しても前面の窓（`GetForegroundWindow`）が変わらない。押したボタンは答えとして記録される。

## スコープ

### 含むもの
- 直す前の実測（出る前・出た後・押した後の 3 点の前面の窓）
- overlay の窓を焦点を取らない作りにする（Windows のみ）
- 直した後の同じ実測と、答えの行（`progress_label`・`debug:true`）が書かれることの確かめ
- 直しを外すと赤になる検査

### 含まないもの
- macOS の overlay（直し済み）
- 版の番号（Mac が上げる。Windows の直しを 0.1.51 にするかは研究者に聞く）
- PR（作らない。研究者の確認の後に push だけ）

## 受け入れ条件

- [ ] 直す前の 3 点の前面の窓を記録した（decisions.md）
- [ ] 直した後、カードが出ても押しても前面の窓が変わらない（複数回）
- [ ] 押した答えが記録に書かれる
- [ ] 検査が直しを外す仕込みで赤になる
- [ ] `cargo test`・clippy `-D warnings`・fmt・tsc が緑
- [ ] `/cross-review`（Codex）と security-checker の指摘を処理した

## 関連ドキュメント

- `.steering/20261202-stage1-v050-overlay-focus/decisions.md`（Mac の判断 1・2）
- `.steering/20261202-stage1-tab-windows/decisions.md`（タブの判断 4〜9）
- memory: S1 dev run on Windows（切り離した開発版の起動の手順）

## 運用メモ
- /reimagine 適用: No
- 理由: 直し方はタブの窓で実機の確かめ済みの作法を写すもので、案の比較が要らない（Claude の判断・引き継ぎが候補を挙げている）。
