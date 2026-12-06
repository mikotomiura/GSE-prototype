# 設計

## アプローチ
作業ツリー `/Users/johnd/GSE-prototype-s1-arms` で `git merge origin/main` を行い、衝突をファイルごとに解く。原則として両方の変更を残す。段 1 だけの定数（同意の版 `s1-self-trial-1`・版の番号）は段 1 の枝の値を残す。

## 衝突の解き方の方針
- `.codex/budget.json`: マージに入れない（作業ツリーの変更は退避）。台帳は本線のもの
- steering の add/add: 中身を比べ、同じ作業なら新しい方（両方の判断を残す）
- `Cargo.toml`・`package.json`・`tauri.conf.json` の版: 段 1 の枝の版（0.1.5x）を残す。依存は両方を合わせ、Cargo.lock は解いた後に作り直す
- `schema_dto.rs`・`current.json`: 行種を両方残し、`emit_schema` で作り直す
- `lib.rs`・`logger.rs`・`redaction.rs`・`tray.rs`・`capabilities.rs`・手跡: 両方の機能を残す。段 1 の分岐（腕・しおり・鏡）と main の直し（どけた回数・止まりの層・時計の関門・キー）を合わせる
- `check-s1-release-readiness.sh`: 両方の検査を残す

## テスト戦略
`cargo test --workspace`・`gse-replay` の golden・`npx tsc --noEmit`・frontend のテスト・`check-s1-release-readiness.sh --selftest`・`scripts/check_schema_parity.py`。Windows は push の後の CI。
