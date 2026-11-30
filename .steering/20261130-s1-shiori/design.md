# 設計

## 実装アプローチ

しおりの状態は、新しい純粋な部品 `shiori.rs` に持たせる（Tauri・logger・OS API を持たない。`s1_driver.rs`・`handmark_driver.rs` と同じ作法）。トレイの押下は `lib.rs` でこの部品に渡す。部品が返す出来事は 4 つの行き先に分ける。

1. 記録の行 `shiori`
2. 段 1 の駆動役（問いを出さない）
3. 手跡の駆動役（止める・戻す）
4. トレイ（項目の文・アイコンの印）

### 1. 状態と操作

- 状態は「挟んでいない」と「挟んでいる（挟んだ時刻）」の 2 つ。
- 使える日は段 1 の後期の全日。後期かどうかは、手跡の割付の表の今日の値が `LateFirst`・`On`・`Off` のどれかで判定する。前期と後期の後はトレイに項目を出さない。手跡を「やめる」で切った日も後期なので、しおりは使える（その日は off の日と同じ見え方になる）。
- トレイの項目の文は「しおりを挟む」「しおりから戻る」（判断 3）。押したときは、手跡と同じ照合を通す（メニューに出ていた文と部品の今の状態が違えば何もしない）。
- 記録の一時停止の間は項目を出さず、操作もさせない（記録できない操作を作らない。同意文書の配る前の条件 12 に倣う）。挟んだまま一時停止に入った場合は、状態を保つ。一時停止の間は行を書けないので、再開した後も挟んだままになる。
- アプリを終了するときに挟んだままなら、戻す行（`by: "quit"`）を書く。起動したときは常に「挟んでいない」から始める。

### 2. 記録の行

```json
{"type":"shiori","t":<ms>,"on":true,"by":"person"}
{"type":"shiori","t":<ms>,"on":false,"by":"person"|"quit"}
```

- 時刻と向きだけを書く。推定の入力にもラベルにも使わない（判断 19 の 2）。
- 区間の削除の鍵は `t`。`redaction.rs:1836` の、schema の全行種から導くテストで縛られる。
- 書くのは段 1 のときだけ。`capabilities.rs` の段 1 の行種に入れる。
- 行種を足すと、次も直すことになる: `logger.rs` の `LogEntry`、`schema_dto.rs` と `schema/current.json`、`bin/replay.rs` の読み飛ばし（足し忘れると記録全体が再生できなくなる）、`s1_replay.rs` のパース、gse-dataset の schema。

### 3. しおりの間の問い（判断 22・事前登録の判断 75）

- `TickInput` に、その tick までのしおりの切り替え `bookmark_toggles_ms: &[(u64, bool)]` を足す。調停器は状態を自分で持つ。
- しおりの状態は候補の時刻 `c` で判定する。tick の時刻では判定しない（スリープの後に溜まった候補を正しく分けるため）。
- 無作為: 判定の連鎖の先頭で `Suppress(Bookmark)` にする（`"bookmark"`）。本人が作った区切りなので、離席などの他の理由より先に付ける。候補の列は `frame.advance()` が今までどおり進めるので、動かない。
- 層化: 判定の連鎖で `Suppress(Bookmark)` にして記録する（既存の層化の扱いと同じ）。押下の状態は今までどおり進める。
- 日の終わりの問いは変えない（終了と日の区切りで出るもので、判断 22 の対象外）。
- 再生（`s1_replay.rs`）は `shiori` の行から切り替えを組み立て、同じ `TickInput` を渡す。
- `ARBITER_VERSION` は上げない。しおりの行が無い記録では挙動が変わらないので、v0.1.48 までの本人の記録は新しいビルドでもそのまま再生できる。古いビルドでしおりの行のある記録を再生すると、`bookmark` を読めずにエラーになる。黙ってずれることはない。

### 4. on の日の手跡（判断 4）

- 挟んだとき: 手跡の駆動役が、挟んだ時点の状態を 1 枚だけメモリに保ち、窓へ「止める」を送る（新しい出来事 `Effect::Hold(Some(state))`）。画面は、その 1 枚を淡くして出し続け、後から来る状態を描かない。内部の状態と記録は今までどおり進む。
- 戻したとき: 窓へ「戻す」を送る（`Effect::Hold(None)`）。画面は保った 1 枚を普通の濃さで短く見せ（1.5 秒の予定）、今の状態へ移る。保った 1 枚はそこで捨てる。次に挟めば上書きする。
- 見せるのは保った 1 枚だけで、長さに依る量は 1 つも渡さない。止めた絵は、離れていた長さによって変わらない。
- ファイルには書かない（`handmark_store` の状態ファイルに入れない）。
- 保った 1 枚は、記録（挟んだ時刻・打鍵・`pointer_bin`・種）から描き直せる。漏れの検査（ADR-051 D3）の描き直しに「挟んでいる間は挟んだ時点の 1 枚」を加える（判断 6）。その道具の変更は、机上の道具のタスクで行う（本タスクでは引き継ぎに書く）。
- 窓の層が届けるのは macOS だけ（今の手跡と同じ）。

### 5. 印（判断 5）

- 挟んでいる間は、トレイのアイコンを印つきのものに差し替え、戻すと元に戻す。on の日も off の日も同じにする。この結果、on と off の差は手跡だけになる。
- 印つきのアイコンは、今のアイコンの角に小さなしおりの形を重ねた PNG にする（`src-tauri/icons/` に置き、`include_bytes!` で読む）。両 OS とも `TrayIcon::set_icon` で差し替える。
- アイコンを差し替えたことは記録しない（記録するのは行の時刻だけ）。

## 変更対象

### 新規作成するファイル
- `src-tauri/src/shiori.rs` — しおりの状態と操作の純粋な部品（出来事を返す）とテスト
- `src-tauri/icons/tray-shiori.png` — 印つきのトレイのアイコン
- `docs/adr/ADR-059-shiori-in-stage1-late-period.md` — 判断 17・19・22・25 と本タスクの判断 3〜6 を確定する

### 修正するファイル
- `src-tauri/src/analysis/probe_arbiter.rs` — `SuppressReason::Bookmark`（`ALL` を 8 に）・`TickInput.bookmark_toggles_ms`・無作為と層化の判定
- `src-tauri/src/s1_driver.rs` — `TickEnv` にしおりの切り替えを足し、`TickInput` へ渡す
- `src-tauri/src/s1_replay.rs` — `Row::Shiori` のパースと再生ループ
- `src-tauri/src/handmark_driver.rs` — `Effect::Hold`・保った 1 枚・挟む／戻すの受け口
- `src-tauri/src/handmark_stage.rs`・`handmark_edge_strip.rs` — 「止める」「戻す」を窓へ届ける
- `src/components/HandmarkStage.tsx`・`HandmarkEdgeStrip.tsx` — 止めて淡くする・戻すときに 1 枚を見せてから今へ移す
- `src-tauri/src/tray.rs` — しおりの項目（出し入れ・文・照合）とアイコンの差し替え・禁止語のテストに文を加える
- `src-tauri/src/lib.rs` — 押下を部品に渡し、出来事を 4 つの行き先へ配る・終了時の戻す行
- `src-tauri/src/logger.rs`・`schema_dto.rs`・`schema/current.json`・`capabilities.rs`・`bin/replay.rs` — 行種 `shiori`
- `src-tauri/Cargo.toml`・`tauri.conf.json` — 版 0.1.49
- `docs/functional-design.md`・`docs/glossary.md`（しおり）・`docs/adr/README.md`

## 影響範囲

- `schema/current.json` に行種と reason の値が増える。gse-dataset の schema も合わせる（/finish-task の Step 3）。
- 段 1 の記録の解析（事前登録の A5）に、行の形を渡す。
- 本人の前期と後期の既存の記録の再生は変わらない（`ARBITER_VERSION` を上げない）。
- main へ移すとき、ADR-058 の 4 択のカードと `lib.rs`・`tray.rs` がぶつかる見込み。

## 既存パターンとの整合性

- 純粋な部品と `lib.rs` の配り役の組（`s1_driver.rs`・`handmark_driver.rs`）
- トレイの項目の照合（手跡の「やめる」「描く」の `HANDMARK_TRAY_SHOWN`）
- 再生での状態の組み立て（`s1_replay.rs` の `Row::Pause` → `tl.pauses`）
- 行種の追加（`handmark_day` をひな形にする）

## テスト戦略

- `shiori.rs`: 挟む・戻す・二重押し・照合の食い違い・一時停止中の拒否・終了時の行・前期と後期の後に出さないこと
- `probe_arbiter.rs`: しおりの間の無作為の候補が `Bookmark` になり、候補の列が変わらないこと（しおり無しと同じ時刻の列）。層化も `Bookmark` になること。スリープを挟んで溜まった候補が、時刻 `c` で分かれること
- 再生: しおりの切り替えを含む `TickEnv` の列で、本番と再生の `Action` が一致すること（既存の一致テストに足す）
- `handmark_driver.rs`: `Hold(Some)` の 1 枚が挟んだ時点の状態であり、戻すまで同じであること（離れていた長さで変わらない）。戻すと `Hold(None)` が出て、保った 1 枚を捨てること
- 行: `shiori` の行の byte-equal・schema の鍵 `t`・区間の削除で消えること（既存の全行種のテストが拾う）
- トレイ: 文が禁止語を含まない・照合の純関数
- 画面: この Mac で研究者が見る（on の日・off の日・アイコン）。押せないトレイの項目は研究者が押す
- `cargo test`・`tsc`・`emit_schema` の照合・`gse-replay --snapshot` の回帰（空きが 8 GiB 以上になってから）

## ロールバック計画

本人の版を v0.1.48 に戻す（`~/Desktop/S1_実施用_macOS/` の入れ替えを戻す・日時を記録する）。しおりの行は v0.1.48 の再生では読めないので、しおりを使った日の記録は v0.1.49 で再生する。
