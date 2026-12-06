# 設計

- 枝: `release/s1-n3-2-rc`（worktree `/Users/johnd/GSE-prototype-s1-n3-rc`）。本人の線 `feature/s1-v050` とは分ける（本人の版を作り直すときに `s1-n3-2` が混ざると本人の問いが黙って止まる・memory s1-consent-mark-single-file）。
- 変更: `src-tauri/src/submission.rs` の `S1_PROBE_CONSENT_VERSION` と doc、`Cargo.toml`・`tauri.conf.json`・`Cargo.lock` の版 0.1.53。
- 配布物の組み立ては本人用（`--mode s1`）のまま使う。アプリは `s1.mode` の中身を読まないので、確かめでは振る舞いが同じ。参加者向けの組み立ては実際に配るタスクで作る。
- タグは注釈つき `v0.1.53`。リリースはプレリリースに切り替える（配る版でないことを表に出す）。
- テスト: `cargo test` の submission の同意の印の往復（定数を使う）、readiness の [3]。
