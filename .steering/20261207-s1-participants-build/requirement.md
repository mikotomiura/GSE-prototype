# 要件: 段 1 の 3 名向けの組み立てと人ごとのファイル

## 背景
- 段 1 の組み立て（`experiments/20260801-controlled-friction-task/make-common-app-zip.sh --mode s1`）は本人の試し（R5）だけで、`s1.mode` に `audience=self` を書く。3 つの門（組み立ての自己検査・`scripts/check-s1-release-readiness.sh` の [1]・`scripts/check-o1-release-readiness.sh`）がこの 1 行の形を縛っている。
- 3 名の版（同意 `s1-n3-2`）を配るには、`audience=participants` の配布物を組む道と、人ごとのファイル（手跡の割付の表と .sha256）を置く手順が要る。P-ID はフォームの提出で O1 と同じロスターから振られる（`.steering/20261114-gse-stage1-n3-consent/` 判断 19）ので、配布物には入れない。
- 研究者の目標（2026-12-06「12/8 までにベストを尽くせ」）: 12-08 までに 3 名の版（事前登録の値に依らない部分）と配る準備。

## ゴール
1. `make-common-app-zip.sh --mode s1 --audience self|participants`。s1 では `--audience` を必須にする（黙って本人用ができない・逆も無い）。
2. 3 つの門が `audience=participants` の書き出しを、`self` と同じ形の縛りで許す。selftest で両方を陽性・陰性の対照つきで縛る。
3. 人ごとのファイル: 共通の zip を人ごとのフォルダに展開し、`gse-handmark-table` で割付の表を置き、`check-s1-release-readiness.sh --audience participants` を通す手順（台本か runbook）。
4. 3 名向けの README: O1 の README を元に、消さないファイルに `s1.mode` と手跡の割付を足し、問いとしおりは同意文書を見るよう 1 段落足す（研究者 2026-12-07）。参加者向けの文書なので草案を書き、研究者の承認の後に組み立てに使う。

## 受け入れ条件
- `make-common-app-zip.sh --selftest`・`check-s1-release-readiness.sh --selftest`・`check-o1-release-readiness.sh` の selftest が緑。
- 本人用（`--audience self`）の組み立ての出力が今と同じ（`s1.mode` の中身が `audience=self`）。

## スコープ外
- 3 名に配ること・フォームの本番の配備（凍結の後・配る直前。研究者 2026-12-07）。
- 事前登録 §6 の値（本人の段の記録の後）。
- 候補版を配る版にすること（G-GEAR の確かめ直しの後）。

## 運用メモ
- /reimagine 適用: No
- 理由: 既存の 1 行の形の縛りを値 1 つ分広げるだけで、設計の分かれ道は研究者の回答（README・フォーム）で閉じている。
