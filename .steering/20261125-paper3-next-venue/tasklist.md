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
- [ ] MBR の様式へ移す（40 頁・二重の行間・APA・抄録 200 語・付録は補足へ・数値の例とコード）。序論で "potential to change the field" を前に出す。C1 の MBR の 3 本を本文で読み、関連研究に入れるかを決める
