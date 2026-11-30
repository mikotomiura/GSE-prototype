# audit（prereg-gain-source round 3・意図の監査役・paper-reviewer・opus）

全体: 持ち帰り 1 は F の φ と語で届く。持ち帰り 2・3 は判断 2・3 の置き換えのとおり。重いのは C1、次に C2・B1。

## 1. 意図にあって対象物に無いもの
- A1 貢献 (1) の差し替え後 "the gain shows that the shared \hmmthree{} is weak, not that per-person modelling of sequence structure is needed" は、F・S が確かめる読みを断定のまま残す。"is consistent with a weak shared …" のような形の案。
- A2 Code availability（main.tex 405 行 "the code of the later checks listed in \Sref{8} other than \Sref{14} and \Sref{15} … will be added … before submission"）への扱いが D5 に無い。

## 2. 対象物にあって意図に無いもの
- B1 節 4.6 の最初の段落（332 行）を動かし最初の文を替えることが、第 8 版の固定の外かを確かめられない（判断 8 の 1 の「最初の段落」が 332 行か 334 行か）。
- B2 「足すのは…だけ」と言いながら、結果に依らず変える所で語が増える（貢献 (1) 約 +16・節 3.5 約 +6・限界 約 +5・考察 約 +1・手で数えた）。360 語の規則に入らない。
- B3 和文「起きにくい」と英文 "could not reach" の強さが違う（算術としては g_hi 0.0572 < 0.165 で成り立つ）。

## 3. 矛盾
- C1（最重）節 3.5 は "Six"→"Seven"・"four"→"five" だけを替え、同じ 204 行の "fourteen later checks (\Sref{8})" と "not counted among the six changes"（2 回）が残る。補足 S8（"The fourteen later checks, counted as listed:"・"Six changes were made after seeing results: (a) … (f)"・"Changes (c) to (f) are marked post hoc"・43 行の "fourteen"）も対象に入っていない。
- C2 実験の SEED ファイルは 2026110401（F）で、D2 は SEED 2026111001 と書く。どちらを使うかが書き分けられていない。
- C3 context-B の語数の出どころ（330 は判断 2 の作りの判断、360 は判断 3）の書き方の取り違え。
- C4 context-A の「測った値」が第 2 版のまま。
- C5 N（種 0〜14）と W・P・I（種 0〜9）で A の引き算の両辺の種の集合が違う（設計の選択だが記述が無い）。

照合して一致: λ・g_hi・pins.json・run_synth の乱数・build の流れ・差し替え元の逐語。

## 5. 読んでいない範囲
tau-extend の conditions とコード・第 2 の null の conditions と notes・supplement の S8 以外・main.tex の大半・窓の歩みの比べの conditions。注入の疑い: なし。
