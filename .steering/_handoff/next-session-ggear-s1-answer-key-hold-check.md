# G-GEAR の次のセッション: 答えた後に押したままの数字の直しを確かめる（収集だけ）

作成: 2026-11-30（Mac）。枝 `fix/s1-windows-answer-key`。作業記録は `.steering/20261129-s1-windows-answer-key-fixes/`（decisions.md の判断 5 と「/cross-review 1 巡目」）。

このセッションでは **確かめて記録するだけ** にする。コードは直さない。記録の中身・個々の答え・NDJSON の生ログは外部の LLM に送らない。起動の仕方は前回（`next-session-ggear-s1-windows-answer-key-check.md`）と同じ。

## 1 ビルドとテスト
- `cd src-tauri` → `cargo test --lib s1_driver_wiring_tests` と `cargo test --lib liveness`、`cargo clippy --lib --tests`。赤なら全文を記録して止める。

## 2 押したままの数字（判断 5・研究者の手が要る）
1. カードを出す → メモ帳を前面にして何文字か打つ。
2. 研究者が手で Ctrl＋Alt＋2 で答え、2 を 2〜3 秒押し続けてから離す。3 回（1 回ごとにカードを出し直す）。
3. 毎回、メモ帳の文字の大きさ・書式が変わったかを記録する（前は変わった）。
4. 対照: 答えた後すぐ 2 を離す 1 回でも、書式が変わらないこと。
5. 答えた後、10 秒ほど待ってから Ctrl＋Alt＋2 をメモ帳で押すと、メモ帳の見出しの書式が効くこと（キーが外れている）。
6. applog に `answer key ... not unregistered` の warn が無いこと（あれば行を記録）。

## 記録と push
- 結果は tasklist.md の「G-GEAR: 答えた後に 2 を 2〜3 秒押し続けて…」の行と、decisions.md の末尾（「G-GEAR の確かめ 2（日付）」の節）に書く。
- 枝に commit して push する。PR は出さない。
