# タスクリスト

## 準備
- [x] 未マージの事前登録の枝 2 本を取り込む（判断 1〜3・11-21）
- [x] §2 の値を 4 つに分けて研究者に見せる（判断 4・11-21）
- [x] main を取り込む（11-25・ADR-055・ADR-057。数え方は変えずに済む）

## 終了判定の script（S1-G2・§3）
- [x] 条件を固定（判断 5・6）・script・陽性対照・変異（11-21）
- [x] 本人の記録で件数と要る日数の見込み（notes.md §2〜§4・探索）
- [x] G2 の値を研究者に聞く: 最長の期間・幅・詰まり・C1/C2・観測日・詰まりでない・補充（判断 7〜13）
- [x] 判定を第 2 版に（K4′・K5′・自己検査 20 項目緑・変異 6 つ赤・判断 14）
- [x] 割付の日数の下限 10 日（判断 54）
- [x] C1・C2 の検出の前にカードの区間の操作を落とす（S1-B3・判断 21。解析の部品と共通にする）（2026-11-30 にコードで確かめた: `episodes.py` の `card_spans`・`drop_card_ops`・`stalls`。selftest 緑・変異 PASS）
- [x] E1 連結の実装の形を決めて実装し、検査で固める（S1-E7・判断 33・判断 68）
- [x] 語・文の境界のリズムの特徴の検討を記録する（S1-E8・判断 34・判断 60 で閉じた）
- [x] S1-E8 の副の比べ（リズム 2 量）を解析の script に入れる（判断 60）（2026-11-30 にコードで確かめた: `mhd.py` の `RHYTHM`・`rhythm_compare`。selftest 緑・変異 PASS）
- [x] 3 名の配る前の条件に「Windows でポインタの行が記録される」を足し、G-GEAR の直しを待つ（判断 60）（2026-11-30 にコードで確かめた: 同意文書の配る前の条件 15。G-GEAR の直しは 11-27（`fix/windows-pointer-raw-input`）。selftest 緑・変異 PASS）
- [x] S1-B3 の「表示の直前まで手が動いていた」印・S1-A4 の 30 秒の感度・S1-C1 の Wilson の代わり・S1-C2 の SD 0 の判定不能を解析の script に入れる（判断 59・61）（2026-11-30 にコードで確かめた: `episodes.py` の `PRE_DISPLAY_MS`・`pre_display_hand`、`analyze.py` の `sensitivities`（30 秒）、`judge.py` の `judge_ratio`・`judge_diff` の SD 0。selftest 緑・変異 PASS）
- [x] S1-A3 の広げた定義（(i)〜(iii)・欠測の両端・(i)〜(iii) の件数・判断 38 の定義の感度）を解析の script に入れる（判断 62）（2026-11-30 にコードで確かめた: `judge.py` の `stuck_class`・`stuck_class_d38`・`_sens`、`analyze.py` の `cls_of` の flip・`a3_counts`。selftest 緑・変異 PASS）
- [x] 解析の script に判断 63〜65 を入れる: 閾値の格子・H2・H3 の 3 名を合わせた判定（人を固定し人ごとに日を引く・前期を終えた人だけ・2 名未満は判定不能）・下限（H3 は両クラス 10・H2 は合計 10 かつ C1・C2 それぞれ 5）・H1 の SD 0 の下端も Wilson・H2 の支持と反証の重なりは支持・S1-A7 の 1 人の発動での出し直し（2026-11-30 にコードで確かめた: `judge.py` の `GRID`・`day_weights`・`pool_ok`・`H2_FLOOR_*`・`H3_FLOOR`・`combine_flip`、`analyze.py` の `verdicts`。selftest 緑・変異 PASS）
- [x] K1 と問いの順・作業の説明（ADR-057 補訂 1・2・ADR-055 補訂 1・枝 `feature/s1-probe-window-wording`）と、データの repo の schema の写し（枝 `chore/schema-s1-working-q2-first`）が main に入ったことを凍結の前に確かめる（判断 59・63） —— 2026-11-27 に main へ入った（GSE-prototype #441・744150e2、gse-dataset #13・main 同士の schema の一致を確かめた）
- [x] K1（ADR-057 補訂 1・同意文書の注 D・`S1ProbeCard.tsx`）が main に入ったことを凍結の前に確かめる（枝 `feature/s1-probe-window-wording`・判断 59） —— 2026-11-27 に main へ入った（GSE-prototype #441・744150e2、gse-dataset #13・main 同士の schema の一致を確かめた）
- [x] 解析の script で H1〜H3 を前期の回答に限り、前期の件数を記述で出す（判断 47・解析の script のタスク）（2026-11-30 にコードで確かめた: `analyze.py` の `early_random`・`late.py` の `e1_composition`。selftest 緑・変異 PASS）
- [x] 終了判定の script に前期の件数（詰まり・詰まりでない・C1 と C2 の中）を記述で足し、窓の 1 日目を段 1 の行から取り表とのずれを出して変異を足す（判断 51・53・条件の第 4 版）
- [x] G1 の 3 段の開け方を解析の script で実装する（判断 50・判断 37 の 2 段を置き換える）（2026-11-30 にコードで確かめた: `analyze.py` の `run`（段 a・b・c）と `committed`、selftest の `t_stage_guard`。selftest 緑・変異 PASS）

## ほかの値（判断 4 の分け方）
- [x] 1 実装に値があり写すだけ: A1・A2・E6・F6・F7（判断 15）・A6・D1・F1（判断 16〜18）
- [x] F8 の文と配分 —— 動機づけの 1 項目だけ・同期・共存は終了時に別の同意で 1 回（判断 66・ADR-048 補訂 1・ADR-051 補訂）
- [ ] 段 1 の終わりの任意の質問（同期・共存）の文と、その場での別の同意の文を、段 1 の終わりまでに用意する（判断 66）
- [x] A4（判断 19・20）・B3（判断 21）
- [x] B1（判断 22）・B2（判断 23）・B6（判断 24・模擬と式は解析のタスク）
- [x] C1・C2・C4（判断 25）・C3（判断 26・手がかりの一覧は E7 と）
- [x] 2 設計で決める: D2〜D4・E2・E3・E5・E7・E8・G1・G3・J1〜J3（判断 27〜37・40）
- [x] 3 本人の記録の要約で決める（G2・§3 以外）: A3・A5（判断 38・39）・A4 の分布・A7・B4・B5・F2（判断 41〜47）
- [x] F3 の持ち越し（判断 55・D3 を改訂）・F4（判断 56）・E4（判断 57）
- [x] 4 後期の後としていた F3 の比べの量・F9〜F11 を凍結の前に埋めた（F3・F9・F10 は記述に下げた・判断 67）

## 完了処理
- [x] `scripts/check_citations.py` に違反が無い
- [x] /cross-review（Codex には記録の本文と集計を送らない）: code-reviewer（判断 51）・Codex（script だけ・判断 52）の指摘を直した。事前登録と作業記録は記録の集計を含むので Codex に送っていない
- [ ] push・PR は研究者に確かめる（docs と experiments だけなら [skip ci]）

## 解析の script（判断 68）と attack-me（判断 69）
- [x] 解析の script を書く（`experiments/20261127-stage1-analysis/`・合成の自己検査が緑・18 の変異で赤）
- [x] 終了判定の詰まりを S1-A3 に合わせる（第 5 版）
- [x] 本人の記録で件数だけを確かめる（33 本・C0 の自己検査の不一致 0・関数が全部通る）
- [x] attack-me round 1（major・verdict.md）
- [x] 判断 69 の直し 1〜5（引き継ぎ `.steering/_handoff/next-session-gse-stage1-attack-me-round1-fixes.md`・細部は判断 70）
- [x] 被覆と誤判定の率の模擬（判断 69 の 3・`experiments/20261128-stage1-interval-coverage/`・H1〜H3 とも帯の外で注記を添える）
- [x] attack-me round 2（major・`attack-me/prereg-stage1/round-2/verdict.md`）
- [ ] round 2 の直し（verdict の 3）—— コンセプトを含む全体の直しと一緒に入れる（2026-11-28 研究者の指示で凍結は保留）
- [ ] 全体の直しの後、研究設計と計画書を含むスライドを作り、研究者のレビューと議論
- [ ] 凍結（全体の直しと議論の後・判定の推移を見て round 3 を問う）

## 2026-11-30（手応えのカード・しおり・round 2 の major）
- [x] 枝を push（研究者に確かめた）・main を取り込む（衝突なし）
- [x] 研究者の言（余白としおりを強める・受け入れを軽く確かめる）を B1 で受ける（コンセプトの判断 25）。しおりの実装の引き継ぎ `/Users/johnd/GSE-prototype/.steering/_handoff/next-session-gse-shiori-s1-implementation.md`
- [x] tasklist の未完の 8 行をコードで確かめて閉じた（selftest 緑・変異 PASS）
- [x] 本文を手応えのカードに書き換える（判断 72・付録 5.2・§1・§2 の読み方）
- [x] 打鍵の量だけの床を S1-E3 の昇格の条件に（判断 73）
- [x] round 2 の major の本文の直し（判断 74〜76: 収集中の出力・凍結の順・段 b・S1-J1 の下限・合わせる人の下限・H1 の読みの語・H3 の (4) を記述に）
- [x] S1-A1・S1-F3・S1-F9 にしおりの扱い、S1-F12（しおりの受け入れの記述）を足す
- [x] 解析と終了判定の script を手応えのカードと判断 72〜76 に切り替える（selftest・変異。解析は変異 11・終了判定は 5 を足し、どちらも SELFTEST PASS・MUTATIONS PASS）
- [x] /cross-review（script の差分 ca366658 だけ・Codex は experiments の差分だけ）と直し（判断 77）
- [ ] 本人の記録での件数の確かめをやり直す（gse-replay のビルドが要る・ディスクの空きが CI の下限 8 GiB を下回っているので見送った）
- [ ] round 2 の minor と nit を 1 行ずつ当て直す（verdict の 3。ラベルが変わって要らなくなった行を落とす）
- [ ] S1-F12 の終わりの質問の受け入れの項目（先行を当たってから・[P116] ほか）と、判断 66 の同期・共存の質問の文・別の同意の文
- [ ] しおりの記録の行の形が決まったら、S1-F12 と S1-F9 のしおりの量を解析の script に入れる
- [ ] 被覆の模擬（`experiments/20261128-stage1-interval-coverage/`）と要る率の模擬（`20261127-stage1-required-stuck-rate/`）は judge_diff・judge_auc の下限が変わる前の結果。回し直すか注記するかを決める（cross-review の 5）
