# 設計

- `mirror_task_source.rs` に `head_is_s1_meta(path)` を足し、`candidate_files` の絞り込みに加える。
- 見るのは先頭の 1 行だけ。JSON として読み、`type == "meta"`・`session_start` あり・`s1_mode` が文字列のときだけ候補にする。読めない・壊れている・空・`s1_mode` が無いときは候補にしない（fail-closed）。
- 根拠: `s1_mode` は `logger.rs` の `write_meta_start`（`o1_mode_fragment` → `s1_meta_fragment`）が段 1 の走行でだけ書く。起動時（2660 行あたり）とファイルを回したとき（3293 行あたり）に新しいファイルの先頭に書く。
- 本人の段 1 の記録は段 1 の版で書いたので `s1_mode` を持ち、本人の課題はこれまでどおり引ける。本人の O1 だけの頃の記録は使わなくなる。
- テスト: `files_without_s1_mode_in_the_head_meta_are_never_sources`（O1 だけ・meta 無し・壊れた先頭・後ろの行にだけ s1_mode・空のファイル。直す前は赤を確かめた）。既存の 2 本は過去のファイルに段 1 の meta を付けた。

## /cross-review の後（2026-12-04）

- Claude・Codex とも、段 1 の取りこぼしと O1 を通す経路は無いと読んだ（モードは起動時に `OnceLock` で決まり、起動時とファイルを回したときに先頭へ `write_meta_start` が書く）。
- 受けた指摘: (1) 先頭の読みに上限が無い → `take(64 KiB)` で読み、改行まで届かなければ候補にしない。(2) `s1_mode` を `marker`・`env` に、`session_start` を数に限る。(3) 判定のリテラルが書き手と drift しない対のテストを `logger.rs` に足した（`mirror_source_head_check_accepts_only_s1_meta_from_this_writer`）。
- 受けなかったもの: 8 本に絞る前に全ファイルの先頭を読む点（任意）。読むのは 1 本あたり 64 KiB までで、課題の窓とは別のスレッドで読むので、遅延の絞り込みは入れなかった。
