# audit（意図の監査役・round 1・2026-12-15 に受領。項目と引用を落とさずに写した）

## 1. 意図にあって対象物に無いもの
- 1-1 要旨に、持ち帰り 3 の「大きさの軸が見分けと同じ族の量」が無い（main.tex:32 は水準の違いだけ）。
- 1-2 判断 2 の 2「先行の評価の合成（記号のレベル・予測の側だけ）を先行として明示し、違いを序論で 1 段落に」が実行されていない（main.tex:47・:90 だけ）。
- 1-3 自分の先行であることを文で示していない（main.tex:47・:86 は第三者の書き方）。
- 1-4 引いている先行の版に見分けの検定がまだ入っていない可能性（references.bib の Miura2026seq に版の印も \tbd も無い。判断 2 の「今の版は S14 より前」）。
- 1-5 語数が outline の予算を下回る（5,423 対 7,000〜9,000）。決め直しの記録を読んだ範囲に無い（length-log は一覧の外）。
- 1-6 D8 が主の地図の文に必ず添えるよう求めた「両方の FA の点と区間」「名目の水準が違うので、分かれは感度の差とは限らない」が結果の節と表 2 に無い（表 2 の FA は点だけ）。
- 1-7 表 2 の R k=110・3e-2 の「B」に印が無い（補足は「B * / B *」）。
- 1-8 R と P の違いの但し書き（D8: 課題の構成と R の量の帰無の短さ）のうち、量の帰無の短さが main.tex:195 に無い。

## 2. 対象物にあって意図に無いもの
- 2-1 推奨 (c) main.tex:245「as the prediction rule here had no false alarms but also detected nothing at the shorter lengths」が誤り（k=15・3e-2 で R 7/20・P 10/20 を検出）。"no false alarms" も R の量の帰無の 15/15 と矛盾。
- 2-2 考察の書き出し（:240）・推奨 (b)（:245）・結論（:265）が D8 の「書いてよい文の範囲」（地図・L80・分かれる領域）を超え、設計者の判断と記録の量の計画に持ち込む。"says little" は合成から実際の利用の情報の価値を言う文。
- 2-3 :242「the ordering was not an artefact of the identification test's false alarms」が限界 :252 と矛盾する強さ。頑健性（D8 は並べるだけ）を根拠に数え、:235 は機構を言い切る。
- 2-4 序論 :49「Third, it shows which planted differences survive the symbolization at all」・:242 が差の消え方を記号化に帰す（D8 違反）。結果 :198 は正しく書くので序論と矛盾。
- 2-5 "no condition favoured the prediction test" の範囲が outline の根拠（主の地図の 32 セル）より広い。どの群まで含むかを 1 か所で限定した方がよい。
- 2-6 :61「There was one deviation.」が notes の逸脱と記録の節（Mac の plan-r が予算で止まり HP Z2 で回し直した）より少ない。supplement は同じ出来事を規則の内側の扱いとして書く。
- 2-7 意図の資料で確かめられない数値: 帰無の門の値（main.tex:69）と "a held-out 30% of writers"（断定しない）。

## 3. 矛盾
- 3-1 outline §5 の "three recommendations" と D8 の書ける範囲。
- 3-2 outline C3 "What the symbolization lets either test see" と D8 の記号化の読み。
- 3-3 弱点 §2.6 の言い方と「読まないこと」の緊張。推奨 (b) はそれを暗に前提にする。
- 3-4 時間の構造の数: outline C1 は three、main.tex は four。
- 3-5 推奨 (b) の範囲（"up to 10^-2"）と持ち帰り 2・要旨（3e-2 を含む）。
- 3-6 本文 :49 の検索の出どころ（OpenAlex・arXiv・Semantic Scholar・Google Scholar）と S1 の表（OpenAlex と Google Scholar だけ）。"Three rounds" と表の日付 2 つ。
- 3-7 :64「17 writers with 115 sessions ... This shape follows the 15-session panel」が自己矛盾に見える。
- 3-8 :248「All limitations ... are collected here」だが、実質の主張を検証も反証もしない旨は考察 :244 にしか無い。
- 3-9 :195「all near a boundary」は解釈（k=5・3e-3 の R は 13/20 で 0.8 から離れる）。

## 4. 合っていた所
最も強い主張の文は 4 か所で outline §3 と逐語で一致。主の地図の数・L80・副の読みの 31/32・λ・目安・面と時間の構造・頑健性・陰性対照は notes と一致。先行の実データの得は出ていない。新しさの言い方は判断 6 に合う。

## 5. 読めなかった範囲
venue-fit は §0・§6・§7 だけ。decisions は判断 2・3・3 の追記・6・7 だけ。s-tables は grep の一部。注入の疑い: なし。
