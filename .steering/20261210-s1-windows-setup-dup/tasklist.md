# タスクリスト
- [x] 重複の塊を消す（lib.rs）
- [x] 重複が戻ったら赤になる検査（両 OS で走る・`s1_tab_guard::the_tab_and_memo_windows_are_set_up_once`。直す前の lib.rs で (2, 2) の赤を確かめた）
- [x] cargo test・clippy（macOS・lib 1,704 件緑）
- [x] /cross-review（Codex を加える）・判断 1
- [x] 研究者に確かめて push（feature/s1-v050）・Windows の CI 緑（19b17e34・両 OS の check 成功）
- [x] 候補版の枝に入れ、版 0.1.56・注釈つきタグ v0.1.56（b99a7192）。v0.1.55 は 12-09 に別のセッションが切っていた（カードの期限・送り先の門・重複の直しは無し）ので 0.1.56 にした（研究者の確認 2026-12-10）
- [x] release の緑。プレリリースにし Latest は v0.1.52 に戻した。exe 12,002,304 B・SHA-256 620e9170…・dmg 11,132,045 B・SHA-256 e33902da…。exe と app の実体: `s1-n3-2` 1・`s1-self-trial-1` 0・`s1-n3-1` 0。版 0.1.56・署名 OK
- [x] G-GEAR の確かめ直しの引き継ぎ（`release/s1-n3-2-rc` の `.steering/_handoff/next-session-ggear-s1-v0156-recheck.md`・push 済み）
- [x] G-GEAR の結果（`verification-windows-v0156.md`）を読む（判断 2）
