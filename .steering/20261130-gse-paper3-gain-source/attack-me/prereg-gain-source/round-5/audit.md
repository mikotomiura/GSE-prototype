# audit（prereg-gain-source round 5・意図の監査役・paper-reviewer・opus）

## 1. 意図にあって無いもの
- A1 元の R3 の問い（差が無くても 0.19 規模の得が出るか）が語で残らない。N の得は補足だけで語なし。上限（0.057）は植えた増分だけを縛り、N の得の水準は縛らない。研究者の選択として明記を。
- A2 結果に依らず変える所が 8 系統（要旨・貢献 (1)・考察・節 3.5・限界 2 か所・補足の節の一覧・Code availability）。「数か所」の範囲かは研究者の判断。

## 2. 意図に無いもの
- B1 節 4.6 の第 1 段落を移すと 4.6 から段落が消え、334 行の "the shrinkage of the gain from the 1-second step to non-overlapping windows" を導入する文（移す段落の最後 "with non-overlapping windows it shrank (\Sref{13})"）が後ろへ行く。第 8 版の外という主張は未確認。
- B2 補足の節の一覧に足す "; S16, …" が番号無しの一覧の形と揃わない。70 語に入るかが書かれていない。

## 3. 矛盾
- C1 S だけ止まったとき、限界の合成の項に足す括弧を外す指示が無い。"The synthetic check stopped…" の置き場が無い。
- C2 門ごとに「直して凍結し直す」か「止めて固定文」かの対応が無い（P-PIN・manifest・P-G3・P-NULL・P-SAME・P-STREAM・P-PERSIST の止まる先も）。引き継ぎの「新しい版として凍結し直し逸脱として記録」と書き方がずれる（条件の方が厳しい）。
- C3 「その他 70 語」を超えたときの手当てが無い。粗く数えて約 75 語（補足の一覧の句を入れると更に）。凍結の前に P-TEXT で確定し、超えるなら短くすると明記を。
- C4 context-A の位置づけ（主張を確かめる）と D5（根拠にも反証にもしない）が合わない。問いの 9 行も弱めた後の本文と合わない。
- C5 考察の置き換え後のコロンの後には節 4.3 しかなく、節 4.2 が入っていない。第 2 段落の "do not test the reading of Section~\ref{sec:res-chain}" も読みが 4.2 だけにあるように示す。
- C6 F の文の人数の書式、語の括弧に安定の句が入ると入れ子、D0 の 6 人未満を伏せる規則と τ の人数の関係。

## 5. 読んでいない範囲
supplement・SEED・pins.json・tau-extend と sens のコード・第 2 の null の資料。注入の疑い: なし。
