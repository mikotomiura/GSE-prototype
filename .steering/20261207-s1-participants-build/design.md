# 設計

## 組み立て（`experiments/20260801-controlled-friction-task/make-common-app-zip.sh`）
- `--audience self|participants` を足す。`--mode s1` では必須、それ以外の mode に渡すと止める。
- `s1.mode` の書き出しは `[ "$MODE" = s1 ] && printf '%s\n' "audience=${S1_AUDIENCE}" > "$M/s1.mode"`（W も同じ）。1 行の形を保つので、3 つの門の完全一致の縛りは値を変えるだけで済む。
- README: self は O1 のもの（判断 10 のまま）、participants は `dist-readme-{macos,windows}-s1.txt`（草案・行頭に【ドラフト・未承認】）。
- 出力先: participants は `dist/_s1_participants`（本人用の `dist/_common/S1_実施用_*` を上書きしない）。
- 展開後の検査は `audience=${S1_AUDIENCE}` と照らす。
- selftest: s1 の両方の宛先の持ち物、`--audience` なし・知らない値・o1 に渡す の 3 つを拒むこと、3 名向けの README の文言（共通の語・O1 の語・段 1 の語・launcher 名・pubkey の非対称・macOS の旧版の案内）。

## 門
- `scripts/check-s1-release-readiness.sh` [1]・`scripts/check-o1-release-readiness.sh`: 許す書き出しの行を新しい形に。
- `check-s1-release-readiness.sh` [4]: participants のとき、根に `README_先に読む.txt` があり【ドラフト・未承認】を含まないこと。selftest にドラフト・欠け・承認済み・本人用には当てない の 4 場面。

## 人ごとのファイル（`scripts/make-s1-person-folder.sh`）
- 共通のフォルダを `dist/_s1_persons/<P-ID>/S1_実施用_<OS>` へ写し（macOS は ditto で署名を保つ）、`gse-handmark-table` で割付の表を置き、zip にし、段 1 の門を `--audience participants --os-only <OS>` で通す。種・開始日・SHA-256 を 1 行（`LEDGER`）で出す。P-ID は配布物の中に書かない（フォームの提出で振られる）。
- 開始日 D の日の番号は 1970-01-01 からの日数（アプリは 4:00 区切りの現地の日。D の 4:00〜翌 4:00 が D）。
- 既にあるフォルダや zip は上書きしない（配った表を変えない）。
