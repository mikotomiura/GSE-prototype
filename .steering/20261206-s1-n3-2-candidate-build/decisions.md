# 判断

## 判断 1: 確かめ用の候補版を凍結の前に作る（2026-12-06・研究者）
- 選択肢: 候補版を今作る（推奨）／今作ってそのまま配る版にする／凍結の後に作る
- 採用: 候補版を今作る。配らず、G-GEAR と Mac の配る前の確かめに使う。事前登録 §6 で頻度・確率などが変われば、同意文書を直して承認し直し、版も作り直す。
- 理由: Windows の実機の確かめが「配る版で」と決めてあり、版が無いと進まない。凍結を待つと不具合の発見が遅れる。

## 判断 2: 組み立ては本人用のまま使い、参加者向けの組み立ては配るタスクへ
- アプリは `s1.mode` の中身を読まない（`check-s1-release-readiness.sh` の限界の節）ので、確かめの振る舞いは同じ。参加者向けの組み立てと人ごとのファイルは、実際に配るときに作る。

## 判断 3: /cross-review の扱い（2026-12-06）
- Claude（code-reviewer）: HIGH なし。テストの fixture の `app_version":"0.1.52"`（`mirror_task_source.rs:141`）は版と比べないので直さない。リリースはタグで通常のリリースになるので、できた直後にプレリリースへ切り替える（計画どおり）。
- Codex: 確定的なバグなし。中 1（本人の環境に入れると問いが止まる）は判断 2 と要件のスコープ外で防ぐ（この Mac では起動しない・G-GEAR は一時フォルダで確かめる・本人の線は `feature/s1-v050`）。中 2（旧版の印の境界テスト）は既存のテスト `s1_probe_consent_round_trip_and_version`（submission.rs:1130）が旧版の印を偽にすることを縛っており、定数を使うので新版でも通る（28 件緑）。表示される同意の画面と文書の一致は 12-06 の画面の確かめ（`20261204-s1-consent-n3-2-conditions/verification-screens.md`）で見た。低 3（対象の取り違え）は `check-s1-release-readiness.sh` の [3] が文書の版と定数を照らし、本人の版のまま参加者向けに通すと赤になる。
- security-checker は起動しない（定数と版の文字列だけで、外部入力・保存の形を変えない）。

## 判断 4: Windows の zip をリリースに添えない（2026-12-06）
- 研究者の了解は「組み立てた Windows の zip をリリースに添える」だったが、`make-common-app-zip.sh --mode s1` の zip には送信先の設定（`g1-submit.json`・本番の受け口と secret）が入る。リリースの資産に secret を置かないため、添えない。
- G-GEAR はリリースの `gse-next.exe` を `gh release download` で落とし、隣に `o1.mode`（0 バイト）と `s1.mode`（`audience=participants`）を置き、`USERPROFILE`・`HOME`・`GSE_DATASET` を一時フォルダにして確かめる（送信の設定は置かない）。実体はリリースのバイナリなので「配る版で」の確かめになる。

## 判断 5: v0.1.54 は段 1 の枝を merge して作り直す（2026-12-07）
- `release/s1-n3-2-rc` に `feature/s1-v050`（main の直し 657b8ba7・60048567、タブの直し 41971dbc、CI の発火 f2b0d438 を含む）を merge した。rebase で載せ直すと push 済みの枝の書き換え（force push）が要るので merge にした。
- 衝突は `submission.rs` の定数の行だけ。値は `s1-n3-2`、説明は今の値に合わせて書き直した。版は 0.1.54（Cargo.toml・tauri.conf.json・Cargo.lock）。
- 段 1 の枝とのコードの差は、この 4 ファイルだけ（`.steering` を除く）。
