# 長さの記録（BRM への差し替えの版）

## 測り方

- A（pypdf）: 雑誌の体裁の `main.pdf` を scratchpad の `brm-tools/scripts/measure.py` で数える。最初の "Keywords" の後から最後の "References" の行の前まで、Declarations・Open Practices などの見出しの前で切る。図表の見出しと中身を含む。BRM の 6 本（venue-fit.md）と同じ測り方なので比べられる。
- B（節ごと）: scratchpad の `skeleton.py` で `sections/*.tex` を数える。コメントを除き、`\rv{}`・`\ref{}`・`\cite{}` を 1 語、LaTeX の命令を 0 語とする。表の中身は数えない（generated の表は別ファイル）。序論から結論まで。
- 頁: `bash build.sh <tpl> <out> --submission` の `main-submission.pdf`（投稿の体裁）と `main.pdf`（雑誌の体裁）。

## 目標（判断 239 で決める）

- A で 12,000 語以下。BRM の 6 本の中央値（8,815）より長いが、最大（15,176）より短い。この論文は 3 つのセル・照合の柱と復元の柱を持つので、中央値には届かせない。
- B で 10,500 語以下（序論〜結論）。
- 本文の図表は 10 個前後。
- 雑誌の体裁で 30 頁前後、投稿の体裁で 35 頁前後。

## 記録

| 日付 | 版（commit） | A 本文（語） | B 序論〜結論（語） | main.pdf（頁） | main-submission.pdf（頁） | 本文の図表 | 補遺（頁） | メモ |
|---|---|---|---|---|---|---|---|---|
| 2026-12-21 | f4fabc36（提出した版と同じ原稿） | 31,566 | 26,822 | 84 | 90 | 表 18・図 5 | 174 | 基準。build のエラー・未定義・`\rv` の未生成は 0 |
| 2026-12-22 | f2abb0bf（縮めた版の初版） | 11,492 | 9,532 | 39 | 42 | 表 6・図 4 | 235 | build のエラー・未定義・`\rv` の未生成は 0（本文・投稿の体裁・補遺）。抄録 244 語（`abstract_words.py` で値を入れて数えた。提出した版は 250 語） |

B の節ごと（2026-12-21・f4fabc36）: introduction 770 / related 1,394 / observability 1,995 / logger 2,542 / method 6,897 / results-agreement 3,495 / results-text 486 / recoverability 2,756 / cost 579 / discussion 1,398 / dataset 1,411 / recommendations 812 / limitations 1,597 / conclusions 690（declarations 1,255 は含めない）。

B の節ごと（2026-12-22）: introduction 650 / related 517 / observability 1,075 / logger 1,095 / method 1,650 / results-agreement 1,202（テキストごとの一致を含む） / recoverability 805 / cost 125 / dataset 298 / discussion 958（推奨を含む） / limitations 535 / conclusions 622。observability と logger は手書きの表の中身を含む。

- 目標との比べ: A は 12,000 語以下を満たす。B は 10,500 語以下を満たす。頁は雑誌の体裁で 39 頁で、目安の 30 頁前後より多い（横置きの表 2 つと図 5 つのため）。本文の図表は 10。
- 補遺は 235 頁（提出した版 174 頁）。S1〜S12 に提出した版の節の全文を写したため。
- Step 4（但し書きの繰り返し）: `ngram_repeats.py`（7 語）で 124 件 → 104 件。残りは、主張の言い方を序論・考察・結論でそろえたもの、事前登録 6.1 の規則で結論が結果の値を再掲するもの、定義（窓の見える期間・規則が押下の決定的な関数であること）を使う場所での繰り返し。但し書きの重複（参照をソフトウェアの層に置いた理由・候補の長さ・攻撃が最強でないこと・時間を持つ記録・参照は内部の状態でないこと）は限界の節に寄せた。
- pypdf の抄録の語数は、抽出で語がくっつき、240〜260 と揺れた。値を入れたソースから数える `abstract_words.py` を正とする。
