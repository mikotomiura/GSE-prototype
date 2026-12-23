# タスク
- [x] 判定の後の一手を決める（判断 1・2）
- [x] paper-write を読み、持ち帰りの 1 文と主張を確定する（Step 1・outline.md の先頭。中心の問いは (b) に言い直し）
- [x] 要旨・序論・考察・結論を組み直し、但し書きを限界の節と補足へ移す（数値は変えない・本文 6,984 → 6,215 語・paper-write/length-log.md）
- [x] 組み直しの後に pdftotext で数値が変わっていないことを照合（新しい数 0・paper-write/length-log.md）
- [x] 候補の誌を挙げる（無料・AI 方針の門・範囲の門 3 つ・最近の近い論文 5〜10 本）→ paper-write/venue-fit.md（11 誌）
- [x] TMLR の LaTeX へ移し匿名化する（再開を待つ間）。同じ作業で門 3 の言い換え（要旨の第 1 文・序論の第 1 段・keywords に machine learning・personalization）も入れる（2026-12-03 研究者の選択）→ 判断 11・`manuscript/tmlr.tex`（`paper-write/to_tmlr.py` で生成）・keywords は OpenReview のフォームで
- [x] attack-me（Codex を加える・E は TMLR で接地）round 1 → major（判断 6）。書き方の直しを入れた
- [x] 窓の重なりの用量反応（仕組みの計算・条件を先にコミット）→ 本文に仕組みの節と図・S12/S13 の結論を本文へ（判断 7・73d6d051）
- [x] attack-me round 2〜4（revision-integrated・carryover）: major → major → minor で閉じた（判断 8〜10・02e81ca2）
- [x] 深さの計算 2 つ（判断 8 の 2）: gain-source で計算し節 4.7・S16 に入れた（f1ef5084）
- [x] S14〜S16 のコードと集計の値を公開 repo へ（書き手ごとの値は出さない・Code availability の文のとおり投稿前）→ v1.1.0・Zenodo 24817852・Code availability を現在形に（判断 12）
- [x] TMLR の補足に付ける匿名の ZIP（公開 repo の写しから著者名・URL・git の履歴を除く・tmlr.tex の Code availability の約束）→ public-repo/make_anon_zip.py（判断 12）
- [ ] 年明けに TMLR の投稿が再開したら投稿する（tmlr.pdf と匿名の ZIP・keywords は OpenReview のフォームで）。同じ時期にプレプリントの新しい版（判断 11・12）→ handoff-tmlr-submit.md
- [x] 様式を移した後の /cross-review（2026-12-04・指摘 4 件を直した・判断 11 の末尾）
- [x] 統合した版で venue-fit の範囲の門を当て直す（2026-12-03・推奨は TMLR のまま）
- [x] OpenReview の公開の査読は誌の制度として受け入れる。方針は私たちの repo・Zenodo・README に当て続け、そこに TMLR と状態を書かない（2026-12-03 研究者の選択）
- [x] 推奨 1 誌を添えて研究者に聞く（TMLR・再開を待つ・判断 4）
- [x] 重みを見る目との統合の基準を結果より前にコミット（判断 3）
- [x] 目の結果が出たら基準を当てる（統合なら目の節を足す）→ 補足 S14 と本文の 1 文（判断 5）
- [x] 公開の repo に v2 のコードと集計の値を入れるか → 入れる（判断 6）

## 投稿先の厳密な判定 v2（2026-12-16〜・paper-write/venue-fit-v2.md）
- [x] 目的・読者・条件・基準 A〜I・基準 C の式を当てる前に書いてコミット（5630a038）
- [x] 母集団 70 誌（出どころ (a)〜(d)）と 1 次の篩い（通った 15 誌）
- [x] 基準 C を OpenAlex で数える（12-17・研究者の無料の鍵。IP の共有の枠は 2 日とも使い切られていた）。(e) の group_by は医学誌ばかりで足す誌なし
- [ ] C1 の上位に入る未照合の誌だけ Chrome で原文を取る — 未実施。IMWUT（2）・IEEE TAC（1）・TOCHI（1）は C1 の当たりが MBR（3）より少なく、推奨を変えないので後回し（費用も未確認）
- [x] 残った誌の Aims & Scope の全文を読む（MBR・Psychological Methods・Meta-Psychology はメインが Chrome で・TMLR は 12-16 の原文）。最近の近い論文は C1・C2 の題まで（本文は MBR の 3 本を外枠の段で読む）
- [x] 表と推奨 1 誌・次点、段 1 の論文への波及（第 6・7 節）→ 研究者が MBR を選んだ（12-17・判断 13）
- [x] MBR の様式へ移す（40 頁・二重の行間・APA・抄録 200 語・付録は補足へ・数値の例とコード）。序論で "potential to change the field" を前に出す。C1 の MBR の 3 本を本文で読み、関連研究に入れるかを決める → to_mbr.py・mbr.pdf 37 頁（図は別）・抄録 198 語・序論に 1 段落・Park ら 2024 の 2 本を引いた（判断 14）
- [x] MBR 版を attack-me（stage revision）にかける → round 1 major・E は直してから回す（attack-me/revision-mbr/round-1/verdict.md・判断 15）
- [ ] マルチレベルの比べを計算する（15 セッション・k=5 と 15・条件を計算の前に凍結・事後）→ handoff
- [ ] MBR の系譜の文献を探す（無料の版・citation-ssot）
- [ ] 原稿を直す（verdict 第 3 節の 1〜9・米国式の綴り・4.6/4.7 の逐語を S15/S16 へ・マルチレベルの結果）→ 測る → attack-me round 2（Codex を加える）
- [ ] 投稿の前に: 綴り・acknowledgments・匿名の ZIP の作り直し・Submission Portal の上げ方を確かめる（判断 14 の未決）。投稿は研究者

## round 2 への対応（判断 19・2026-12-17〜）
- [x] (a) 同じ平滑どうしの比の条件をコードより前にコミット（4d14021e・`experiments/20261217-paper3-ratio-same-smoothing/conditions.md`）
- [x] (a) コード・合成の門 7 つ・変異 5 つ（全て名指しの門が赤）をコミット（fc662ad7）
- [x] (a) 本計算（G-GEAR）・P-REPRO の 2 つの門（差 0.0）・notes.md・点検の指摘の裏取り（ρ = 53.7 [30.9, 74.0]・33.0 [12.2, 50.0]・見出しは「一桁を超える」）
- [x] (b) verdict 第 3 節の 1〜10 と (a) の結果を to_mbr.py に 1 回で → 測る（頁 40・抄録 200・語数）— 判断 20・36＋4＝40 頁・抄録 200・本文 7,549 語
- [x] round 3 を回すかを決める — 回した（fcf94643・major・判断 21）
- [ ] round 3 の直し（verdict 第 3 節の 1〜11・題・経験ベイズを S17 へ・多層の含意）を to_mbr.py に → 測る → round 4 を回すかを Step 5 で決める → handoff next-session-paper3-mbr-round3-fixes.md

## MBR の結果（判断 30・2026-12-23）
- [x] desk reject（範囲と読者・「より専門の誌」を勧められた）を decisions.md に原文で記録
- [x] 次の投稿先を研究者が決める → venue-fit-v3.md（35 誌・基準を当てる前に固定）→ JoWR（判断 31）
- [ ] JoWR の編集室にプレプリントの扱いを問い合わせる（下書き paper-write/jowr-preprint-inquiry.md・送信は研究者）
- [ ] JoWR の様式へ移す（to_jowr.py・序論の問いを書く過程の研究へ・J1/R3/J2 を citation-ssot で登録・キーワード 5・APA 7 二重盲）→ 測る → attack-me（revision・E は JoWR の一次で接地）→ 投稿（研究者）
