# 次のセッション（Mac）: 段 1 の枝に main の直しを入れる（タブの直しと確かめ直しは G-GEAR へ）

書いた日: 2026-12-06（Mac）。枝 `feature/s1-v050`（作業ツリー `/Users/johnd/GSE-prototype-s1-arms`）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-main-sync-and-candidate2.md を読んで、§0 から進めて。
```

## 0. 先に読む
- G-GEAR の結果: 枝 `release/s1-n3-2-rc` の `.steering/20261206-s1-n3-2-candidate-build/verification-windows.md`（`git show origin/release/s1-n3-2-rc:<path>`）。同じ steering の decisions.md（判断 1〜4）と tasklist.md。
- 候補版 v0.1.53（プレリリース・配らない）は `feature/s1-v050`（e26c8543）の上で `S1_PROBE_CONSENT_VERSION` を `s1-n3-2` に上げただけ（88c8ad43）。

## 1. 分かったこと（2026-12-06 に Mac で一次資料を確かめた）
- `feature/s1-v050` と main の分かれ目は d06da9da（2026-11-16・v0.1.42）。そこから main は 259 コミット（`src-tauri/src`・`src` の非マージは 29 本）、段 1 の枝は 128 コミット。
- 段 1 の枝に無いと確かめたもの（`git merge-base --is-ancestor`）: fbd9df2d・6c9822c6（Windows のポインタ・PR #442）、7a8834bb（生存監視の源を鍵盤だけに）、a1e628c4（押したままの数字の登録）、c73d45ff（手跡の PR 6・どけた回数。`reveal_count` は段 1 の枝に 0 件）。
- ただし 4 択のカード（ADR-058）は段 1 の枝にも別のコミットで入っている（`PROGRESS_CHOICES` が両方にある）。`git cherry` は同じ変更を拾えないので、29 本のどれが実質入っているかは中身で見分ける要がある。
- 一覧: `git log --no-merges --format='%h %ad %s' --date=short d06da9da..origin/main -- src-tauri/src src`。手跡の Windows 版（60d78e1f ほか）と止まりの層（ADR-056）を段 1 に使うかは、ADR-060 と同意文書 s1-n3-2 の条件 4・20 で決まっているか確かめる。
- タブの不具合（G-GEAR の 4c）: `s1_tab_window_windows.rs` は affinity を窓を作るときに 1 回かけ、出すたびに読み返すだけ。隠すと 0 に戻り、一時停止の後は読み返しで落ちて起動し直すまで出ない（見込み）。メモの窓の 12-05 の直し（出すたびにかけ直して読み返す・`.steering/20261205-s1-memo-window-fixes/` 判断 1）と同じ形で直す。

## 2. やること
1. `/start-task`。最初に取り込み方を AskUserQuestion で研究者に聞く（推奨: `feature/s1-v050` に main をマージする。理由: 29 本を拾うより取りこぼしが少なく、段 1 の凍結の後に main へ寄せるときの差も減る。代案: 要るものだけ cherry-pick）。
2. 取り込みの後: `cargo test`・`gse-replay` の golden・frontend・`check-s1-release-readiness.sh --selftest`。Windows は CI（G-GEAR の自前ランナー）。本人の線の同意の版は `s1-self-trial-1` のまま。
3. タブの affinity の直しは Mac ではしない（研究者の決定 2026-12-06: 取り込みは Mac・タブは G-GEAR）。取り込みを push した後、G-GEAR 向けの引き継ぎを書く: タブの直し（テストを先に・§1 の見立て）と、ポインタ・生存監視が直ったことの実機の確かめ（開発版でよい）。
4. `/cross-review`（Codex を加える）。
5. 研究者に確かめてから push し、G-GEAR の引き継ぎを書いて push。候補版の作り直し（`release/s1-n3-2-rc` を新しい `feature/s1-v050` に載せ直して定数を上げ、版 0.1.54・プレリリース・Latest は本人の版のまま）は、G-GEAR のタブの直しが入ってから。その後 G-GEAR で v0.1.53 の確かめの項目の 2・3・4c・5・6 と生存監視をやり直す。

## 3. 12-08 の本人の版の入れ替え（研究者の判断）
- 入れ替えは v0.1.52 の予定。v0.1.52 にも上の直しは入っていないが、本人は macOS で、ポインタ（Windows）・どけた回数（3 名の版）は本人の段に要らない。生存監視の直し（7a8834bb）は v0.1.49 から入っていないので、入れ替えで悪くはならない。取り込んだ版を待つかは研究者に聞く（推奨: 予定どおり v0.1.52。値を決める本人の段を遅らせない）。

## 守ること
- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`）と同意の印 `~/.gse/s1_probe_consent` に触れない。この Mac で候補版を起動しない。
- NDJSON の生ログ・打鍵の時刻列を外部の LLM に送らない。push は研究者に確かめてから・PR は作らない。
