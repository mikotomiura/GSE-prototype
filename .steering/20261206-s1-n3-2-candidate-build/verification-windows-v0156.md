# 候補版 v0.1.56 の Windows の確かめ（2026-12-10・G-GEAR・実機）

引き継ぎ: `.steering/_handoff/next-session-ggear-s1-v0156-recheck.md`。修正はしていない（収集だけ）。結果は行の種類・数・はい/いいえで書く。打鍵の時刻列・メモに打った文字は見ていない。

この回は研究者が G-GEAR の前にいた（`SESSIONNAME=Console`・RDP ではない）。目で見る項目は研究者の答え、窓の状態は自動（`EnumWindows`・`GetWindowDisplayAffinity`）、トレイと一時停止は前回と同じ道具（トレイの窓への 6002＋`WM_RBUTTONDOWN` と `WM_COMMAND`・記録の画面のボタンは UI Automation の Invoke）で押した。

## 結論

v0.1.54 の結論の 1（Windows でタブとメモの欄が出ない）は直っている。タブ・メモの欄・誘いのときの伸び・一時停止の後のタブ（4a・4c）、手跡の背景の絵と止めた 1 枚（判断 8）、カードの 10 分の期限（v0.1.55）が実機で通った。開いたカードを一時停止・終了で下ろしたときの `ended` は、実機では見ていない（研究者と決めて打ち切った）。一時停止の間も下の帯が操作に合わせて光るのは前回と同じ（直していない）。

## 何で確かめたか

- `gh release download v0.1.56 -p gse-next.exe`。12,002,304 バイト・SHA-256 `620e9170db21c13912074c943e1dfebb08eee0a3d2836ea3fd3d3035d18cbf41`。実体の文字列: `s1-n3-2` 1・`s1-self-trial-1` 0・`s1-n3-1` 0・`STAGE 1 MODE ENABLED` 1。リリースはプレリリース。タグ `v0.1.56` は `b99a7192`。
- 一時フォルダ（Claude の scratchpad の下）に exe・`o1.mode`（0 バイト）・`s1.mode`（`audience=participants`）・`o1.autostart`（exe の Windows のパス）・`.gse\o1_consent_ack`。`USERPROFILE`・`HOME`・`GSE_DATASET`・`LOCALAPPDATA`・`APPDATA` を一時フォルダの下にした。`g1-submit.json` は置かない。HKCU の Run を起動の前に `reg export` で控えた。研究者の gse-next は動いていなかった。applog: `O1 autostart: already handled for this folder (marker present)`。
- 手跡の割付の表: worktree（`release/s1-n3-2-rc`・`src-tauri`・`src` はタグ v0.1.56 と差分なし）で debug をビルドし直し、`gse-handmark-table --seed 1 --s1-start-day 20796 --early-min 0 --early-max 0 --late-days 8`。起動は 12-10 01:18（JST）で、4:00 区切りの `local_day` は 12-09 の 20796。表の SHA-256 `42c5cc0fcf6bdcc081d33665b30f672435e4b7e561717e873e137b506f9978e8`（`.sha256` と一致）。
- 起動は 12-10 01:18、終了は 20:31（トレイの「GSE を終了」）。研究者は同意の画面の「同意」を押した（01:29）。`.gse\s1_probe_consent` の `consent_version` は `s1-n3-2`。

## 結果

| # | 確かめること | 結果 |
|---|---|---|
| 起動 | applog の `unavailable` | **出ない。** 全区間で `s1 tab: unavailable`・`s1 memo window: unavailable`・`already exists` は 0。同意の前の窓の列挙で、タブ（136×44）とメモ（380×84）の窓は 1 つずつだけ（v0.1.54 の重複は無い） |
| 4a | しおりのタブ・メモの欄（条件 16） | **通る。** 同意の後、タブの窓は右の縁 `(1910,494)` に幅 10・高さ 44・表示中・affinity `0x11`。研究者の目で見えた。タブを押すとメモの欄が出て打てた。`shiori` on/off は `by: tab`、`shiori_memo` 7 行の `closed_by` は `return` 4・`enter` 2・`timeout` 1 で、`unavailable` は 0。トレイの「しおりを挟む」でも `shiori` on（`by: person`）とメモの欄が出た（その 1 回は 30 秒で `timeout`）。メモの欄が出ている間の affinity は `0x11`（閉じて隠れると `0x0` に戻る） |
| 4a | 誘う腕のときのタブ | **伸びる。** `probe_invite` on（01:48:22）の間、タブの窓は幅 10 → 22。研究者の目でも「太く見える」。しおりを挟むと `probe_invite` off（`by: bookmark`）・`s1_tab` off |
| 4c | 一時停止の後のタブ | **通る。** 一時停止の間はタブの窓が隠れ（`IsWindowVisible` 偽）、再開すると表示中・affinity `0x11` に戻った（2 回とも）。applog の `display affinity read back is 0x0` は 0 |
| 新 | カードの期限（v0.1.55） | **通る。** 無作為の `ask` のカード（16:53:50）に触れずに置くと、600,380 ms 後に下りた。`realtime_label` は `answered: false`・`skip_reason: expired`、`activity_label` は `answered: false`・`category: cannot_answer`。`activity_label` の行にはもともと `skip_reason` の項目が無く（スキーマの形・`superseded` のときと同じ）、理由は `realtime_label` が持つ。引き継ぎの「両方が `expired`」は書き方が強い |
| 新 | 開いたまま一時停止・終了で `ended` | **未（実機では見ていない）。** 3 枚目のカードを待たずに研究者と決めて打ち切った。終了のときにカードは開いていなかった |
| 2 | 4 択のカード | 1 枚目（16:31:50・無作為）は約 39 秒で `answered: true`（`progress_label`・`realtime_label` の `skip_reason: none`）。研究者がわざと答えたのかは聞いていない。答え方（Ctrl＋Alt＋数字）は見ていない |
| 絵 | 手跡の背景の絵と止めた 1 枚（判断 8） | **通る。** しおりを挟んだ状態で「ほかの窓をどける」（`reveal_count` 0 → 1）を押すと、研究者の目で「タブが見える・絵が見える・アイコンが重なって止まっている」。この時点の打鍵の行は約 1,260（前回の実機は 32） |
| 帯 | 一時停止の間の帯 | **前回と同じ。** 一時停止（18:21〜20:31）の間、研究者の目で下の帯が操作に合わせて光る。記録の行は 0 |
| 回帰 | ポインタ・生存監視 | `pointer_bin` 1,858 行。applog の `keyboard hook may be dead` は 0。`starve_window` 2 行（01:29 `n_lt30` 1・`sum_lt30_ms` 13000／01:48 `n_lt30` 1・`sum_lt30_ms` 1000） |
| 6 | 一時停止 | 2 回（16:14:12〜16:14:39・18:21:42〜20:31:53）とも、その間の記録の行は 0 |
| 7 | 日の終わりの問い | `day_question` 2 行: 12-10 04:00 に答えた（`closed_by: answer`）・終了のときに開いていた 1 枚は `closed_by: quit` |
| 5 | トレイ | 項目は v0.1.54 と同じ並び（`GSE — 計測中`・記録の画面を開く・ほかの窓をどける・やめる・しおりを挟む・GSE を終了）。しおりを挟むと「しおりから戻る」、どけると「窓を戻す」、一時停止中は 1 行目が `GSE — 停止中（記録していません）` で「しおりを挟む」が消える |

## ほかに見えたこと

- **しおりが挟まったままだと、ほぼ一日カードが出ない。** 03:40 にタブで挟んだしおりが 16:23 まで挟まったままで、その間の機会は `bookmark` で抑えられた（全区間の抑え 102 のうち `bookmark` 88）。設計どおり（ADR-060 D5: しおりは置いて離れる道具）だが、本人が挟んだことを忘れると問いの機会がまとめて消える。3 名の段で `bookmark` の抑えの長さを見るとよい。
- 研究者は「草はすでに消した」と思っていた。v0.1.56 と `origin/main` の描画（`src/components/handmarkStageDraw.ts` の「草の群れ」）は草を描いており、草を消したコミットはどの枝にも無い。ADR-060 のライブの契約も「風・粒・草・波紋」と書く。消す決定が Mac 側にあるなら、まだ入っていない。

## 記録の行の数（参考・全区間・2 本の合計）

`feat` 61,346・`key` 2,950・`pointer_bin` 1,858・`ime_state` 240・`handmark_day` 208・`focus_transition` 172・`ime_shadow` 116・`probe_suppressed` 102（`bookmark` 88・`gap` 6・`away` 5・`cap` 1・`yielded` 1・`card_open` 1）・`shiori` 14・`shiori_memo` 7・`meta` 4・`probe_arm` 4（`ask` 2・`invite` 2）・`probe_invite` 4・`s1_tab` 4・`recording_pause` 4・`starve_window` 2・`day_question` 2・`probe_assignment` 2・`realtime_label` 2・`paste` 2・`probe_frame` 1・`progress_label` 1・`activity_label` 1。

## 終わり方・後始末

- 20:31 にトレイの「GSE を終了」を `WM_COMMAND` で押した。プロセスは残っていない。記録の 2 本（同意の前と後）とも最後の行は `meta` の `session_end`。終了のときに記録のフォルダがエクスプローラーで開かれた（既存の振る舞い）。
- 終えた後の HKCU の Run は、起動の前の控えとバイト単位で同じ。研究者の本番の `%LOCALAPPDATA%\com.johnd.gse-next` に、起動の後に変わったファイルは無い。
- 一時フォルダ（exe・印・表・記録・applog・WebView2 のデータ・Run の控え）と、窓の列挙・トレイ・UI Automation の道具は消した。worktree `C:\wt\s1-v0154-recheck` に debug のビルドの成果物が残る。
