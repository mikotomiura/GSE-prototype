# audit（prereg-gain-source round 4・意図の監査役・paper-reviewer・opus）

第 4 版は意図の中心（F と S の作り・U・貢献と考察の弱め・語数）をおおむね反映。固定の英文と分岐が原稿とかみ合わない所が残る。

## 1. 意図にあって無いもの
- A1 Code availability の 2 文目 "The code and aggregate values of \Sref{14} and \Sref{15} will be added to the same repository before submission." に S16 が入らない（main.tex 405 行）。
- A2 補足の節の一覧 "Online Resource 1 (ESM\_1.pdf) contains sections S1--S15: …"（397 行）と 17 行の注の "S1--S15" の直しが無い。
- A3 限界の合成の項 "it has no variation between writers in record shape or topic and no drift between sessions; only transition differences were planted"（383 行）が新しい P・I と食い違う。

## 2. 範囲・言い方
- B1 本文の "Without any differences it was <M_N> …" は語の無い絶対値で、0.188 と比べさせる。N は当てはめの乱数が対になっていない。
- B2 第 2 段落 "differences … in each session's generator that are stable for a writer" は W の作りを読み違えさせる。

## 3. 矛盾
- C1 種を 5 に削った分岐が固定の英文（"<n> of 10 seeds"・"medians over ten seeds"・「10 種の中央値」）とつながらない。P-TEXT に 5 種の文が無い。
- C2 片方の門だけが止まったとき、貢献 (1)・要旨・第 2 段落の頭・S8 が「2 つの確かめ」のまま残る。
- C3 S8 に足す英文の \Sref は supplement.tex で定義されていない（他の項は "(S13)" の地の文）。
- C4 S8 の列は enumerate なので "(15)" を字句どおりに足すと番号が二重になる。
- C5 "two checks" と "fifteen later checks"（14 + 1）の数え方が合わない。
- C6 条件の題と問いが「確かめ」の枠のまま。design.md が第 3 版・変異 10 個のまま。
- C7（参考）結論 391 行・序論 43 行の "says little" は弱めた対象の外。要旨の "these synthetic writers" と新しい "synthetic writers" の区別。

## 5. 読んでいない範囲
ml.py・hmm2.py・data.py・pins.json・synth.py・run_synth.py・tau-extend と第 2 の null の conditions・main.tex と supplement の一部。注入の疑い: なし。
