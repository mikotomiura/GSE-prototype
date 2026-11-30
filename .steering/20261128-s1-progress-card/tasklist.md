# タスクリスト

## 本人の版（fix/s1-self-progress-card・v0.1.46）
- [x] logger: `ProgressFeel` と `progress_label` の行・同意の門・`realtime_label_s1_answered`
- [x] schema_dto・emit_schema・current.json
- [x] capabilities・redaction・replay（s1_replay を含む）
- [x] lib.rs: `record_probe_progress` コマンド
- [x] 画面: probeTypes・S1ProbeCard
- [x] テスト（cargo test・tsc）と画面の確かめ（ハーネス）
- [x] レビュー（code-reviewer・security-checker・/cross-review）: 指摘は 473f81e4 と次のコミットで直した（判断 3・4）
- [x] 入れ替えの前の確かめ（日程・割付・同意の引き継ぎ）と v0.1.46 の prerelease
  - dmg `gse-next_0.1.46_aarch64.dmg`（SHA-256 18c4b488beb07f897d974cb4d85167c50b1971e855a3de59d46532c1fe93794c）: 版 0.1.46・`s1-self-trial-1` 1 件・`s1-n3-1` 0 件・`record_probe_progress` 1 件・codesign の確認が通る。latest は v0.1.44 のまま
  - 段 1 の門（`--audience self --os-only macos`・入れ替えた後の形の写し）: 通過 20・未達 2（タグの節。v0.1.46 は main の祖先でないので v0.1.44 を選ぶ。v0.1.45 と同じ）
- [x] 入れ替えの日時の記録: 2026-11-29T11:08:40+0900。v0.1.45 は `~/GSE-app-backups/gse-next-v0.1.45.app` に退避。残す 6 ファイルの SHA-256 は前後で同じ
  - 初回の起動（11:12）は新しい署名で入力監視の権限が効かず約 51 秒 HookDown。権限を入れ直した後、11:13:14 の起動で `input_monitoring=true`・Measuring・段 1 の consent=true・同意の印は `s1-self-trial-1`
- [ ] 次のカードで新しい形が出て、答えの後に `progress_label` の行が増えることを数で確かめる
- [ ] 入れた後の本人の記録で、progress_label と q が null の realtime_label が s1_replay で読めるか（行の数だけ）

## main の版（feature/s1-progress-card）
- [x] 本人で試した直しを反映（答えの行を先に・期限の見直し・戻ったら付け直し・画面の通知の順）
- [x] 記録の形（progress_label・schema・capabilities・redaction・replay）を本人の版から写した。main の `realtime_label_s1_answered`（q を Option で受ける 7 引数）と debug_assert（q2 だけの行を許す）は残した
- [x] 段の流れ（7 択 → 1〜5）を外し、手応えの一手にした（879f4a50）。段の流れのテストは置き換え・削除（研究者の了承・2026-11-29）。cargo test 1,453 件・clippy・fmt・tsc
- [x] 画面のカードをハーネスで見た（キーの印つき・押すと answer_s1_probe {probeId, progress}・閉じるは record_probe_skip）
- [x] ADR-058（Proposed）・ADR の索引・data-privacy・functional-design の追記・agent-shared の ADR の範囲
- [x] 同意文書の注 D・同意の項目 7・配る前の条件 1・13 を直し、承認の印を外した。アプリの同意の画面と正本フォームのスクリプト・フォームのテスト（368 件）もそろえた
- [x] 研究者が同意文書の注 D を読んで承認し、承認の印を入れ直した（2026-11-29・ADR-058 を Accepted に。§2 の作業の種類の段落は前のまま）
- [x] /cross-review（判断 7・fddcb8ec）
- [x] gse-dataset の schema の写し（gse-dataset PR #14・マージ済み）
- [x] push・PR #446・CI 緑でマージ（a29b1e80・マージ後の main の CI も緑）
- [ ] 後に回す: 作業の種類の宣言の扱い（記録から分ける方向・カードの後に事前登録と一緒に決める・研究者 2026-11-29）

### 記録（本人の版）
- 実装のコミット de0e18dc（worktree /Users/johnd/GSE-prototype-s1-self-card）。cargo test 1,363 件・clippy・fmt・tsc が緑。schema は emit_schema で書き直した。
- 画面はハーネス（scripts/tests/s1-progress-card-view.html）で見た: 4 つの押し場所と思い出せない・閉じる。押すと record_probe_progress（not_progressed・away_from_task）と record_probe_skip（dismissed）が呼ばれ、毎回カードが閉じる。

## 答えのキー（v0.1.47・判断 5）

- [x] main の ADR-057 D5 のキーの部分を手応えのカードに移す（lib.rs・S1ProbeCard.tsx・capabilities）
- [x] テスト（数字の意味・2 分の期限・時計の戻り・ハンドラが共通の門を通る・webview の権限）・clippy・tsc
- [x] 確かめ用のページで、キーの印あり・なしを目で見た
- [x] /cross-review: HIGH なし。両者一致の MEDIUM（期限の後に印が残る窓）はハンドラで期限を見直して閉じた。Codex の画面の取得と通知の順も直した。押しっぱなしの印・非同期のテストは main と同じ水準として残す（42ac360d）
- [x] v0.1.47 の版上げ・push・タグ・prerelease・dmg の確かめ・入れ替え
  - dmg `gse-next_0.1.47_aarch64.dmg`（SHA-256 91eeff3477b86bd73f54fee0c0caf39c5022f90f10b6758b0febfde46bc7386d）: 版 0.1.47・`s1-self-trial-1` 1 件・`s1-n3-1` 0 件・codesign の確認が通る。門は通過 20・未達 2（タグの節・前と同じ）
  - 入れ替え 2026-11-29T12:00:25+0900。v0.1.46 は `~/GSE-app-backups/gse-next-v0.1.46.app` に退避。残す 6 ファイルの SHA-256 は前後で同じ
- [ ] 実機で ⌥＋数字で答えられ、記号が入らず、2 分で外れることを見る

## 入れ替えた後の確かめ（2026-11-29）

- [x] v0.1.47 の起動: 初回（12:05）は新しい署名で入力監視が効かず約 1 分 HookDown（v0.1.46 と同じ）。権限を入れ直した 12:06:22 の起動で `input_monitoring=true`・Measuring・段 1 の consent=true
- [x] v0.1.46 の期間（11:13〜12:00）の本物の記録: `probe_assignment` 3・`progress_label` 3・`realtime_label` 3（行の数だけ）。`gse-replay --probes` は total 3・answered 3・missing 0・skipped_lines 0 で読めた
- [x] v0.1.47 で ⌥＋数字で答えられた（研究者が実機で確認・2026-11-29）。記録は `probe_assignment` 1・`progress_label` 1・`realtime_label` 1、applog にキーの登録の失敗・ERROR なし。記号が入らないこと・2 分で外れることは研究者の目で見ていれば済み（未確認なら次の機会に）

## 戻ったときのキーの付け直し（v0.1.48・判断 6）

- [x] 実装（306b20d6）・/cross-review の直し（d7dcf533）・テスト 1,370 件・clippy
- [x] v0.1.48: 初回の macOS のビルドは空き 5.9 GiB で落ちた（手元の worktree の target 6.1 GiB）。target を消して作り直し、通った。以後 cargo は `CARGO_TARGET_DIR=~/.cache/gse-target` に 1 つにまとめる
- [x] dmg `gse-next_0.1.48_aarch64.dmg`（SHA-256 60a3e95130c883e5f2dc4c0cfc6f1da30f123e43a912d33345e25447010c4113）: 版 0.1.48・`s1-self-trial-1` 1 件・`s1-n3-1` 0 件・付け直しの文字列 1 件・codesign の確認が通る。門は通過 20・未達 2（タグの節）
- [x] 入れ替え 2026-11-29T13:52:42+0900。v0.1.47 は `~/GSE-app-backups/gse-next-v0.1.47.app` に退避。残す 6 ファイルの SHA-256 は前後で同じ
- [ ] 起動の確かめ・戻ったときにキーの印が出ることを実機で見る

## Windows の確かめ（G-GEAR・2026-11-29・引き継ぎ `next-session-ggear-s1-n3-windows-record.md`）

- [x] 研究者の答え: 前に確かめた版は使わず、今の main で確かめ直す
- [x] 開発版（main `f986d3b9`・`npx tauri dev`・`GSE_O1_MODE=1`・`GSE_S1_MODE=1`・`GSE_DEBUG=1`・`VITE_GSE_DEBUG=1`・`USERPROFILE` と `GSE_DATASET` は一時フォルダ）で起動し、問いに同意した
- [x] 研究者が実際のキーとボタンで答えた・0 で閉じた（行: 答えると `progress_label`＋`realtime_label`、閉じると `realtime_label`＋`activity_label`）
- [x] Claude が合成の入力（`keybd_event`・`mouse_event`・研究者の依頼）で: キーで答える・メモ帳に文字が入らない・前面が変わらない・2 分で外れる・外れた後は答えにならない・2 分 35 秒の空きの後のマウスで付け直される（applog の armed again）
- [x] 配列は JIS（`PCAT_106KEY`）
- [x] 同意文書の配る前の条件 4・10・12〜15 の出所の欄に書いた（古い枝 `docs/s1-n3-windows-checks` の 11-28 の行の形と数の記録を移し、条件 13 は ADR-058 の文に合わせた）
- [ ] 配る版で確かめる: カードの表示・トレイの「やめる」「描く」（条件 10）・どけて `reveal_count` が増える（条件 4・開発版は手跡の表が無く表示が出ない）・一時停止中の後半の表示（条件 12）
- [ ] Mac 側で決める（気づいたこと）:
  - キーで答えた直後、メモ帳にキーの案内（F・E・V など）が出た（合成の入力で見た・実際のキーでは未確認）。次の 1 打鍵が文字にならない
  - フックの ERROR「the system saw input but the hook was not called」が、マウスだけを動かしている間などに繰り返し出て、数秒〜数分で「delivering events again」に戻る（約 1 時間で 10 回ほど）。誤検知の疑い
  - 合成の打鍵が `key` 行になった（10-11 の記録「合成の打鍵は key 行にならない」と違う）
  - カードの窓は取り込みから外れ（`WDA_EXCLUDEFROMCAPTURE`）、画面の撮影に写らない（設計どおり）
