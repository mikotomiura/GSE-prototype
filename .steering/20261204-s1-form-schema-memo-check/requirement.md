# s1-form-schema-memo-check

## 背景

段 1 の同意文書 s1-n3-2 は 2026-12-04 に承認された（`.steering/20261204-s1-consent-n3-2-conditions/` 判断 1）。コードの条件（16・17・18・19）は同じ日に入れたが、正本のフォーム・gse-dataset の schema・メモの欄の画面の確かめは次のセッションへ渡した（同 判断 5・10）。引き継ぎは `.steering/_handoff/next-session-gse-s1-form-schema-and-memo-check.md`。

## ゴール

1. 段 1 の同意フォーム（S1-C・`Form_O1/GSE_O1_Form_Builder.gs`）の本文と同意の項目を s1-n3-2 の 19 項目に合わせ、テスト（`o1_form_builder_test.cjs` §20）が s1-n3-2 の md と 1 対 1 で照合する。Apps Script に配備して Chrome で確かめる（配る前の条件 2・24）。
2. gse-dataset の schema を `src-tauri/schema/current.json` に合わせる（行種 `shiori_memo`・`day_question` の 2 欄ほか）。
3. macOS の開発版でメモの欄の画面を確かめる（本人の gse-next を止めない・研究者のアカウントで新しい版の同意を押さない）。
4. Windows の実機の確かめは G-GEAR への引き継ぎにする。

## スコープ

### 含むもの
- フォームのコード・テスト・変異のテスト、Apps Script への配備と Chrome での確かめ
- gse-dataset の schema の更新
- 開発版での画面の確かめ（研究者の了解の後）
- G-GEAR への引き継ぎ

### 含まないもの
- `S1_PROBE_CONSENT_VERSION` を上げること（判断 4・3 名の版で上げる）
- `s1-n3-1` の文書の書き換え
- 見送った指摘（区間の世代 ID・再生の門の `return_asked`・AppManifest）
- push・PR（研究者に確かめてから）

## 受け入れ条件

- [ ] `node Form_O1/o1_form_builder_test.cjs` が緑で、§20 が s1-n3-2 の md の 19 項目と 1 対 1
- [ ] 変異のテストが全部赤
- [ ] 配備したフォームの項目が 19 件で、本文が md と一致（Chrome で確かめた）
- [ ] `scripts/check_schema_parity.py` が緑（ローカルの gse-dataset を fetch した後）
- [ ] メモの欄の確かめの結果を記録した（できなかった項目は理由とともに）

## 関連ドキュメント

- `.steering/20261203-s1-consent-revision-adr060/consent-draft-s1-n3-2.md`（配る前の条件 2・16・24）
- `.steering/20261204-s1-consent-n3-2-conditions/decisions.md`

## 運用メモ
- /reimagine 適用: No
- 理由: 承認済みの本文の書き写しと schema の同期・画面の確かめで、設計の分岐がない
