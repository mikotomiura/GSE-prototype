# 設計

- `mirror_task_source.rs` に `head_is_s1_meta(path)` を足し、`candidate_files` の絞り込みに加える。
- 見るのは先頭の 1 行だけ。JSON として読み、`type == "meta"`・`session_start` あり・`s1_mode` が文字列のときだけ候補にする。読めない・壊れている・空・`s1_mode` が無いときは候補にしない（fail-closed）。
- 根拠: `s1_mode` は `logger.rs` の `write_meta_start`（`o1_mode_fragment` → `s1_meta_fragment`）が段 1 の走行でだけ書く。起動時（2660 行あたり）とファイルを回したとき（3293 行あたり）に新しいファイルの先頭に書く。
- 本人の段 1 の記録は段 1 の版で書いたので `s1_mode` を持ち、本人の課題はこれまでどおり引ける。本人の O1 だけの頃の記録は使わなくなる。
- テスト: `files_without_s1_mode_in_the_head_meta_are_never_sources`（O1 だけ・meta 無し・壊れた先頭・後ろの行にだけ s1_mode・空のファイル。直す前は赤を確かめた）。既存の 2 本は過去のファイルに段 1 の meta を付けた。
