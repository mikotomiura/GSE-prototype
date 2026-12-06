# タスクリスト

## 承認と記録
- [x] 改訂案を研究者が承認・印を入れた・注 E に拾い直しの一文・条件 17/18/27 の行（判断 1〜4）
- [x] 設計の承認（判断 6〜9）

## 条件 6・19 同意の画面
- [x] `S1ConsentPanel.tsx` を s1-n3-2 に合わせる
- [x] 画面を見る（shim のハーネス・2026-12-06・`verification-screens.md`・判断 12）

## 条件 17 戻る時の感じ
- [x] `DayRecord.bookmarked`（serde 既定）・挟んだ日に立てる・テスト（当日・拾い直し・4:00 境界・古い状態ファイル）
- [x] `DayCard`・`S1CardView::Day` に `ask_return`・`record_day_question` に `return_feel`
- [x] `day_question` の行に `return_asked`・`return_feel`・`dq-draft-2`（logger・schema_dto・current.json・s1_replay・bin/replay）
- [x] `DayQuestionCard.tsx`・`probeTypes.ts`

## 条件 16 メモの欄
- [x] `s1_memo.rs`（純粋な部分と行）。`shiori.rs` に出来事は足さず、`shiori_press` が `Effect::Row` の on/off を見て開閉する形にした
- [x] 行種 `shiori_memo`（logger・schema_dto・current.json・capabilities・redaction・s1_replay・bin/replay）
- [x] 窓 `s1-memo`（macOS NSPanel を出す間だけ key・Windows は焦点を取る窓・取り込みの除外の読み返し）・capability
- [x] `lib.rs` の配線・`s1_memo_closed`・戻した・一時停止・終了での閉じ
- [x] `S1Memo.tsx`・`main.tsx`
- [x] 文字が漏れないことの静的検査（script でなく `s1_memo.rs` の cargo test `memo_text_leaks`。変異 5 種で拾うことをテストで確かめる）

## 道具 2・条件 18
- [x] `analysis.py` の `intervention_spans` と `selftest.py`・`notes.md`
- [x] 点検の script で同意の版の一致を縛る（条件 18）

## 検証とレビュー
- [x] cargo test・clippy・tsc・emit_schema・gse-replay --snapshot
- [x] 画面を見る（同意の画面と日の問いのカードは shim のハーネスで 2026-12-06。メモの欄は開発版で 12-06 に見た・`.steering/20261205-s1-memo-window-fixes/verification-macos.md`）
- [x] 改訂案の配る前の条件 16・17・19 の行を更新
- [x] code-reviewer + security-checker・/cross-review（Codex を加える）
- [x] コミット 7bd01b99（条件 17）・05a89c88（条件 16・18・道具 2）
- [x] レビューの指摘の直し
- [x] push（研究者に確かめてから）—— 2026-12-06 に研究者の確認の後 b3200b6b まで push・CI 緑・PR なし
