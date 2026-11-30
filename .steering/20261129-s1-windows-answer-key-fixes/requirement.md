# 段 1（3 名の版）の Windows で見つかったことを直す

## 背景

G-GEAR の確かめ（PR #448・`.steering/20261128-s1-progress-card/tasklist.md` の「Windows の確かめ」）で、Mac 側で決めるとされたことが 3 つあった。引き継ぎは `.steering/_handoff/next-session-gse-s1-windows-answer-key-fixes.md`。

1. Ctrl＋Alt＋数字で答えた直後、前面のメモ帳にキーの案内（F・E・V など）が出て、次の 1 打鍵が文字にならない（合成の入力で見た）。
2. マウスだけを動かしている間に、フックの ERROR「the system saw input but the hook was not called」が約 1 時間に 10 回出る（`liveness.rs` の既知の限界。`GetLastInputInfo` がマウスを含む）。
3. 合成の打鍵が `key` 行になった（10-11 の記録と違う）。

## ゴール

- 1: 研究者が G-GEAR で実際のキーで試し（判断 1）、出るなら直す。出ないなら合成の入力だけの現象として記録して閉じる。
- 2: 研究者の選択（判断 2）どおり、生存監視の「システムには入力があった」を鍵盤だけの独立の源に替える。Windows は Raw Input の鍵盤を数だけ取り（中身は読まない）、macOS は鍵盤の種類だけの最終入力時刻を使う。マウスだけの時間を飢えと数えない。
- 3: どの経路で `key` 行になったかを確かめて記録する。1 で合成の打鍵を使うなら、自分の合成を `key` 行から除く。

## スコープ

### 含むもの
- `src-tauri/src/input/liveness.rs` と Windows の鍵盤の独立の源・`lib.rs` の配線
- 1 の直し（実機の結果しだい）
- テスト（OS ごとの対のテスト・守られる処理を差し替えるテスト）
- 同意文書の注 D・注 A との照合（本文を変えるなら承認を取り直す）

### 含まないもの
- 本人の版（枝 `fix/s1-self-progress-card`）への時計の付け直しの直し（引き継ぎ 4・次に本人の版を作るとき）
- 修飾キーの組の変更（1 の b。a で済まない場合だけ研究者に聞く）
- 配る版での確かめ（条件 4・10・12）

## 受け入れ条件

- [ ] `liveness` のテストで、マウスだけの入力では飢えが進まず、鍵盤の入力があってフックが呼ばれないときは進むこと
- [ ] Windows・macOS の対のテスト（`#[cfg(target_os)]`）
- [ ] `cargo test`・clippy・CI（windows / macOS）が緑
- [ ] 1 の実機の結果と対応を decisions.md に記録
- [ ] 3 の原因の記録
- [ ] `/cross-review`

## 関連ドキュメント

- ADR-058（D4 のキーと付け直し）・ADR-057 判断 8（修飾キーの選び方）
- ADR-013（収集能力の自己記述・`hook_health`）・ADR-014 D4（`WH_MOUSE_LL` を採らない）
- `docs/preregistration-p1-episode.md` #15（`hook_health` は入力に数えない）
- 同意文書 `.steering/20261114-gse-stage1-n3-consent/consent-draft-s1.md` の注 A・注 D・配る前の条件 14

## 運用メモ
- /reimagine 適用: No（実装後・判断 2 は研究者が選んだ）
