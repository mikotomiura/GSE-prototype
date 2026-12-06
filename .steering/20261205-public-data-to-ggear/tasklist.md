# タスクリスト

## Mac（2026-12-05）
- [x] 項目ごとの出どころ・条件・使う実験の一覧（`inventory.md`）
- [x] SHA-256 の一覧 `~/gse-public-data/MANIFEST-20261205.sha256`（14,778 件・一覧の SHA-256 `9ca363f0…be62`）。venv・macOS の `gse-replay`・Drive の一時フォルダは外した
- [x] G-GEAR への引き継ぎ（`.steering/_handoff/next-session-ggear-public-data-intake.md`）

## G-GEAR
- [x] 置き場と空き（`C:\gse-public-data`・C: の空き 302G → 272G）
- [x] Drive から取る（Drive for desktop の G: から、一覧に載ったものだけを `cp`）
- [x] 一覧で照合（全件 OK）—— 14,774 / 14,778 が OK。`mirror-desk/` の 4 件は Drive の側が 0 バイト（同期の遅れ）。Mac で上がったことを確かめてから取り直す（`verification-ggear.md`）。2026-12-06 に tar で 4 件を取り直し、14,778 / 14,778 が OK（同じファイルの「2 回目」）
- [x] 道具の確かめ（Python・uv・git-bash・`gse-replay` のビルド）—— 3.9 と 3.14 が無い・ビルドは通った

## Mac（G-GEAR の照合の後）
- [x] G-GEAR の照合の記録を読んだ（14,774 / 14,778）。不一致の 4 件は、Mac の手元では一覧のハッシュと合う。Drive for desktop が 12-02 から上げる途中で詰まっていた（`.tmp.driveupload` に同じ大きさの 4 つ・ログは `ITEM_UPLOAD_ALREADY_IN_PROGRESS` で 20 回失敗・2026-12-05）。研究者の判断: Mac の再起動で Drive を起こし直す
- [x] 再起動の後、Drive の側の 4 件の大きさが手元と合うかを確かめる（seg10 9,535,286・seg62 25,651,329・states10 28,528,639・states62 58,755,970 バイト）。合わなければ、4 件を tar に固めて同期の外の場所から送る —— 2026-12-06: 再起動から 13 分後も 4 件とも 0 バイト・ログに 4 件の上げの記録なし・`.tmp.driveupload` に 4 つ残ったまま。研究者の判断で tar にした。4 件を一覧のハッシュと照合 → `mirror-desk-4-20261205.tar.gz`（20,154,738 バイト・SHA-256 `da874d16…85ad3`）→ 9,000,000 バイトずつ 3 個に分け、Chrome で Drive の web からマイドライブの直下へ上げた。マイドライブから読み戻してつないだ SHA-256 が一致
- [x] G-GEAR で tar を受け取り、全件 OK（`next-session-ggear-public-data-refetch4.md`・tar の手順に書き直した）—— 2026-12-06: SHA-256 一致・AppleDouble を除いて展開・14,778 / 14,778 OK（`verification-ggear.md` の「2 回目」）
- [ ] Drive の側の後始末: マイドライブの 3 個と、`mirror-desk/` の 0 バイトの 4 件・Mac の `.tmp.driveupload` の 4 つをどうするか（消し方と一緒に研究者が決める）
- [ ] 消し方を決める。`~/gse-public-data` は Drive for desktop の同期の対象（ミラー）。手元で消すと Drive の側も消える（ごみ箱へ移る）おそれがある。消す前に、同期の対象から外したときに Drive の側が残るかを Google の説明で確かめ、Drive に写しを残すかを研究者に聞く
- [ ] 消す。Mac に残すのは、結果の要約と小さな抜き出しだけ
- [ ] 実験の記録（`experiments/*/conditions.md` など）に、これからの計算の場所が G-GEAR であることを書く。過去の結果は Mac で出したまま
