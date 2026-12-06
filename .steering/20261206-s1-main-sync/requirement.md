# 段 1 の枝に main の直しを取り込む（s1-main-sync）

## 背景

候補版 v0.1.53（`feature/s1-v050` の上で同意の版を `s1-n3-2` に上げたもの）を G-GEAR が 2026-12-06 に Windows の実機で確かめた（枝 `release/s1-n3-2-rc` の `.steering/20261206-s1-n3-2-candidate-build/verification-windows.md`）。配る版にはできなかった。理由は次の 3 つ。

1. ポインタの行が 0 行（条件 15）。PR #442（fbd9df2d・6c9822c6）が入っていない
2. 生存監視が、マウスだけを使っていた時間をフックの死と数える。7a8834bb が入っていない
3. 一時停止の後にしおりのタブが消える（G-GEAR が `fix/s1-tab-affinity-windows` で直す）

`feature/s1-v050` は main から 2026-11-16（d06da9da・v0.1.42）に分かれたままで、`src-tauri/src`・`src` の非マージのコミットが 29 本入っていない。同意文書 s1-n3-2 の条件 4（どけた回数 c73d45ff）と条件 20（Windows の参加者がいれば手跡の Windows 版）も、main の線を要る。

## ゴール

`feature/s1-v050` に main（origin/main 4668bb87）をマージし、段 1 の枝の振る舞いと main の直しの両方を残す。テストと確かめを緑にする。12-08 までに、3 名の版（事前登録の値に依らない部分）と配る準備を済ませる。

## スコープ

### 含むもの
- main のマージと衝突の解消（研究者の決定 2026-12-06: マージ。cherry-pick はしない）
- `cargo test`・`gse-replay` の golden・frontend の検査・`check-s1-release-readiness.sh --selftest`・schema の parity
- G-GEAR のタブの直しの枝が push されていたら取り込む
- `/cross-review`（Codex を加える）
- 研究者に確かめてから push。候補版 v0.1.54 の作り直しと G-GEAR の確かめ直しの引き継ぎ
- 配る準備（参加者向けの組み立て・人ごとのファイル）は、時間があれば別の steering で

### 含まないもの
- タブの affinity の直し（G-GEAR）
- 12-08 の本人の版の入れ替え（予定どおり v0.1.52・研究者の決定 2026-12-06）
- 事前登録 §6 の値・同意の承認し直し
- PR の作成

## 受け入れ条件

- [ ] `git merge-base --is-ancestor origin/main HEAD` が真
- [ ] fbd9df2d・6c9822c6・7a8834bb・a1e628c4・c73d45ff・60d78e1f の中身が HEAD にある（`reveal_count` の件数が 0 でない など）
- [ ] 段 1 の枝の機能が残る（`probe_arm`・`shiori`・`shiori_memo`・`s1_tab`・`mirror_trial` の行種・`S1_PROBE_CONSENT_VERSION` が `s1-self-trial-1`）
- [ ] `cargo test --workspace` が緑・`gse-replay` の golden が byte-equal・`npx tsc --noEmit` と frontend のテストが緑
- [ ] `check-s1-release-readiness.sh --selftest` が緑・schema の parity が合う
- [ ] Windows は CI で緑

## 関連ドキュメント

- 引き継ぎ `.steering/_handoff/next-session-gse-s1-main-sync-and-candidate2.md`
- 同意文書 `.steering/20261203-s1-consent-revision-adr060/consent-draft-s1-n3-2.md`（条件 4・15・20）
- ADR-060

## 運用メモ
- /reimagine 適用: No
- 理由: 衝突の解消と確かめが中心で、新しい設計を含まない（研究者の回答 2026-12-06）
