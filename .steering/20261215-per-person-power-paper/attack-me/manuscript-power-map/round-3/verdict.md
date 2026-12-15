# verdict（stage manuscript・round 3・2026-12-15）

対象: commit dfc05068 の原稿（main.tex・supplement.tex・references.bib・generated/s-tables.tex・s-posthoc.tex・s-attain.tex）。有効な査読: R1・R2・R3・E の 4 本（全員が接地の基準を逐語で抜き出してから査読に入った）。メインが接地の引用を役ごとに 1〜2 件、計 11 件を本文で確かめた（空白と合字を正規化して全件一致）。捏造は 0 件。監査役 1 本。応答 5 本とも secrets-filter が 0・応答の中に一覧の外の絶対パスなし。失敗した役・再起動・注入の疑いは無い。Codex は加えていない（引き継ぎの禁止・panel.md）。
R1 は接地の Grep の出力に同じフォルダの一覧の外の文献の行が表示されたと自己申告した（開いておらず、根拠にも使っていない）。逸脱として記録する。

## 判定の推移

round 1 major → round 2 major → round 3 minor（下）。

## 1. 判定: minor revision

- 編集者 E: 「査読に回す」。R1 minor（M1・M2 の対応を条件とする）・R2 minor・R3 minor。
- 新しい計算は要らない。直しは主に 3.4 と考察の冒頭・要旨の言い方（事後の得られる得の結果に語を合わせる）で、主張の文に触れる。

## 2. 指摘の一致（分母は有効な査読 4 本）

| 記号 | 指摘 | 誰が | 裏取り |
|---|---|---|---|
| A | 3.4 の「得があるのに検定が検出しない」9 セルのうち 4 セルは正の割合が 0.8 未満（R 3e-3 k=110 0.55・P 3e-3 k=110 0.70・P 3e-2 k=5 0.55・P 3e-2 k=15 0.75）で、予測の検定の割合の条件（80%）は得の側でも満たさない。読みの規則（> 0.5）と検定の規則がそろっていない | R1-M1・R2-1（2/4）・R3 の major の一部 | 真（out_R.json・out_P.json で 9 セルの割合を確かめた: 0.8 以上は R 1e-2 k=50 0.80・k=110 1.00・R 3e-2 k=5 0.90・k=15 1.00・P 1e-2 k=110 1.00 の 5、0.8 未満は上の 4） |
| B | 「得られる得がほぼ無い」は他の書き手で選ぶ縮み（多くは a = ∞）を含み、それを退ける楽観の上界（本人の評価の記録で選ぶ・追加の正は 1.3×10⁻⁴ 未満）が補足にしかない。「by the median over the other 19 writers」は何の中央値か不明 | R1-m2・R2-2・R3 minor（3/4） | 真（supplement S10 の文・s-attain の 0.00 / 0.00） |
| C | 考察冒頭の "What the main result changes ..." の文が事後の 3.4 を主の帰結として使い、方法 2.1 "All conclusions rest on it" と食い違う | R1-m1・R2-3・R3 minor（3/4）・監査 N2 | 真 |
| D | 要旨 "missed"・考察冒頭 "did not detect the gain they carried"・キーワード "Statistical power"・S11 の推定対象が、3.4 の後も「得があるのに見逃した」読みのまま。予測の検定の帰無（k での得が無い）が 18 セルで実質的に成り立つなら、そこでの検出率は自身の帰無に対する検出力ではない | R3 major（1/4）・監査 N2（"the gain they carried"）・E M-A（同じ向き） | 真（文は在る。読みの問題として正しい） |
| E | 考察 "slowly drifting differences were detected by identification" は ρ=0.9 の k=50・110 で 1〜4/6 と 6 複製の順序の読みを超える | R2-6・R3 minor（2/4）・監査 N5 | 真（表 3: 6・5・1・2 と 4・6・4・2） |
| F | 9/27・18/27 が 6 か所（考察で隣の段に 2 回） | E・R2-7（2/4） | 真 |
| G | 3.4 の結果が主張の読みを変えるのに、序論の貢献の列挙と位置づけが合っていない | E M-A（1/4）・R3 minor（事後が持ち帰りを担う） | 真 |
| H | 序論 "Each planted difference carried a positive gain" が漂い（ρ=0.9 の g_cal が負）と食い違う。判断 11 は "although ..." を外したと書くが、同じ中身が "but" の形で残る | R1-m3（1/4）・監査 N1 | 真 |

1 人だけの指摘: R1-M2 主の規則の検出の k に対する非単調が、得られる得が k とともに増えると示された後も診断されていない＝真（3.3 "Why more writers came out negative at the longer length was not examined." と s-attain の P 1e-2 k=110 1.00・[5]。凍結した集計に選ばれた構造・τ の領域・非収束の数がある）／R1-n1 「13 of the 16 pairs」の数え方＝真（S6 の 3 対は FA の門より前の型で数えている）／R1-n2 3.4 の縮みの選び方の基準が予測の検定と違う（共有の連鎖に対する得 vs 本人の訓練の 1 次の連鎖に対する利得）＝真／R2-4 得られる得のコードが公開物と推奨に無い＝真／R2-5 配備の場面で自然な選び方の説明＝真／R2-8 限界 "The size axis favours identification" と 3.4 がつながらない＝真（任意）／R3 nit 要旨の "crossing" が完全な交差に読める＝真（facet と時間の構造は R だけ）／R3 nit 限界 "most exceed the spread between real writers" が 2.4 の基準（3 つの参照の少なくとも 1 つ）と合わない＝真／E minor 3.2 第 2 段の数え上げ＝真・p ≤ .005 が 5 か所（要旨・2.1・3.2・考察・限界）＝真・方法の乱数の文と 42% ＝真・見出し 3.6 が陳述でない＝真。

監査役だけの項目: N3 3.4 の第 1 文 "Whether the prediction test missed a gain or had little gain to detect" が得の有無を非検出の説明の二択として立てる（判断 11 の「原因として書かない」に触れうる）＝真／N4 事後の印が無い 2 か所（3.5 "with or without the share condition"・限界 "8 of the 20 ... had an interval containing 0.5 or 0.8"）＝真（方法 2.1 "All are labelled post hoc wherever they appear"）／N6 要旨に 1 状態の構造だけの限定が無い・"fitted to records of these lengths" が紛らわしい＝真／N7 plan.md §1 の二択の問いの形と判断 11 の優先の記録が無い＝真（作業記録）／N8 outline §5 の語数と読者の問いの古い記述＝真（作業記録）。監査役が照らせなかった 2 点は、メインが一次で確かめた: 段 0 は両方の土台でどの k でも全員が a = ∞（out_*.json の a_i_counts）・R の自己検査（較正の 4 段の再現・相対誤差 0）は out_R.json の selftest にある。

## 3. 直す順（対応の案。設計の判断が要るものに ◆）

major に当たるもの（言い方の直し・新しい計算なし）:
1. ◆ A・D・N3: 3.4 と要旨・考察を「得られる得」と「検出」を並べる形にそろえる。案: (i) 3.4 の第 1 文を問いの二択でなく「得られる得を並べて記述した」に替える。(ii) 9 セルを、得の側でも正の割合が 0.8 以上の 5 セルと 0.8 未満の 4 セルに分けて書く（計画の規則〔> 0.5〕は変えず、検定の割合の条件との対応を記述として足す・事後と明記）。"attainable gain that the test did not detect" は前者に限り、後者は「得はあるが、正の割合が検定の条件に届かない」。表 S14 の注に割合の閾値が違うことを書く。(iii) 要旨の "missed" を "did not detect" に、考察冒頭の "the gain they carried" を "the planted differences" に。(iv) 限界 "The attainable gain ..." に 1 文: 大きさの軸は 100 時間の記録の得で、k で得られる得は別の量。事後の計算でそれが 0 以下のセルでは、予測の検定の検出率は自身の帰無に対する検出力ではない。キーワード "Statistical power" は識別の検出力を主題とするので残す。
2. C・G・R3 minor: 考察冒頭の "What the main result changes" の文を主の読みだけで言える範囲（順序と検出率）に絞り、事後の部分を "Post hoc, ..." の別の文に。方法 2.1 の "All conclusions rest on it" を「判定と結論の主文は主の読みに拠り、事後の読みと計算は解釈の補助として印を付ける」に。序論で 3.4 を「地図の解釈の補助（事後）」と 1 句で位置づける。貢献の列挙は 3 つのまま（第 3 の facet と漂いは測った結果で、限界ではない）。
3. B・R1-n2: 3.4 に 1〜2 文: 縮みは「他の 19 人の得（共有の連鎖に対する）の中央値が最大の a」（予測の検定の選び方とは基準が違う）・本人の評価の記録で選ぶ楽観の上界でも追加の正は 4 セルで、どれも 1.3×10⁻⁴ 未満（読みに使っていない）。
4. ◆ R1-M2: 長い記録の非単調。案 (a) 限界 "Conditions of the prediction procedure" に 1 文（長い記録の予測の検出率は構造の選択と当てはめに依存しうる・1 次の連鎖の得られる得は k = 110 で全員が正で、検出率と食い違う・原因は確かめていない）。案 (b) 凍結した集計（選ばれた構造・τ の領域・非収束）から事後の読みを 1 段落。推奨は (a)（事後の層をこれ以上増やさない・E と R3 が事後の層の多さを指摘している・主張はこれに依らない）。

minor:
5. E・H: 考察の drift の文を順序と範囲で（「ρ = 0.9 で識別は 8 セル中 7 で予測より 2 以上多く、多くは短い記録・予測は検出なし」）。序論 "Each planted difference" を "Each level of the main map" に。
6. F・E minor: 9/27・18/27 の繰り返しを減らす（考察の "What was measured" の段の繰り返しを節の参照に）・p ≤ .005 を要旨と考察から外す（方法の定義・3.2 の 1 文・限界の 1 句に）。要旨に空いた語で 1 状態の限定（N6）を入れ、"fitted to records of these lengths" を明確に。
7. N4: 3.5 の "with or without the share condition" と限界の "8 of the 20 ..." に post hoc の印。
8. R1-n1: 「13 of the 16 pairs」に「by the divergence type before the false-alarm gate」。
9. R3 nit: 要旨の "crossing" を "varying ... (facets and temporal structures on base R)" の形に・限界の "most exceed the spread" を "most exceed at least one of three reference spreads" に。
10. R2-4: 得られる得のコードを公開物に含めると Open Practices Statement に 1 句。推奨には足さない（書いてよい作法は判断 10 の 3 つ）。
11. R2-5: 限界 "Conditions ..." に 1 句（1 人の利用者の履歴しか無い配備では自分の記録の中で選ぶ方が近いが、回していない）。
12. E minor: 3.2 第 2 段の印の内訳を縮めて表 2 のキャプションに任せる・方法の乱数の文を補足 S11 へ・42% を限界の候補の原因の文へ・見出し 3.6 を陳述に。
13. 作業記録: outline §5 の語数と読者の問い（N8）・plan.md §1 の二択の問いの形と判断 11 の優先を decisions に（N7）。

nit: R2-8（限界 "The size axis favours identification" に 3.4 への参照）。

採らない案: 9 セルを 0.8 の規則で読み直して分類を替える（計画の規則を結果の後に変えることになる。記述として並べるだけにする）・推奨に「先に得られる得を測る」を足す（判断 10 の範囲の外）・凍結した集計からの非単調の診断（案 4 (b)・推奨しない）。

## 4. 意図の監査役

- 意図にあって対象物に無いもの: N6（要旨の 1 状態の限定）。持ち帰り 1・3 と既知の限界は届いている。
- 対象物にあって意図に無いもの: N1〜N5（上の表）。D8・判断 10・11 の範囲を超えるのはこれらだけで、長さの推奨・実データの個人差の読み・事後の判定への使用は無い。
- 4b. 編集者 E: 査読に回す（2 頁で空白と結果が言え、検出力と再利用できるコードで BRM に合う。round 2 の 6 件中 4 件解消・2 件一部）。判定は E より甘くしていない。
- 4c. 本文の分量: 6,369 語（commit dfc05068・measure.py）。前の round（commit 62f3eaf4）は 5,795 語で、574 語増えた（length-log の同じコマンド）。

## 5. 逸脱・その他

- 読んだ範囲の注: R1 は補足の S1〜S9 の本体と s-tables・s-posthoc を読んでいない。R2 は補足の S10 だけ。R3 は補足の S1〜S3 と s-tables を読んでいない。E は指示どおり補足を読んでいない。
- R1 の Grep の出力に一覧の外の接地の文献の行が出た（自己申告・開いていない）。

## 6. 研究者に問うこと

- 直す一覧（3 の 1〜13 と nit）の承認。◆ は 1（9 セルを 0.8 で分けて記述・検出力の語の直し）と 4（非単調は限界の 1 文にとどめる）。
- 直した後に round 4 を回すか（Step 5: manuscript の minor は直して投稿へ進むのが既定。直しは主張の文の言い方に触れる）。

## 研究者の答え（2026-12-15・AskUserQuestion）

- 9 セルの扱い（◆ 1）: 5 と 4 に分けて書く（推奨）。計画の規則（過半）は変えず、正の割合が 0.8 以上の 5 セルと未満の 4 セルを事後の記述として並べる。検出力の語も直す。
- 非単調（◆ 4）: 限界に 1 文（推奨）。
- round 4: 回さず投稿の準備へ（推奨）。直しの確かめはメインが 1 行ずつ行い、この末尾に書く。
- 直す一覧（3 の 1〜13 と nit）: 上の 2 つの選択と合わせて、この一覧で直す。

## 直しの確かめ（2026-12-15・メインが main.tex を grep と目で確かめた・round 4 は回さない）

1. A・D・N3: 3.4 の第 1 文を「得られる得を計算して検出と並べた」に替えた（"Whether the prediction test missed" は 0 件）。9 セルを 0.8 以上の 5 と未満の 4 に分けて書いた（"share was 0.55 to 0.75"・数は out_*.json で確かめた）。要旨の "missed"・考察の "the gain they carried" は 0 件。限界に「k の得は別の量・0 以下のセルでは自身の帰無に対する検出力ではない」と「読みの規則は割合の条件より弱い」を足した。表 S14 の注にも割合の閾値の違い。キーワードは残した。→ 直った。
2. C・G: 考察冒頭を主の文（識別に足りた量は予測の検定に足りなかった）と "Post hoc, ..." の文に分けた。方法 2.1 を「分類と主な結論は主の読みに拠り、事後は解釈の補助」に。序論で 3.4 を "reported as an aid to reading the map" と位置づけた。貢献の列挙は 3 つのまま。→ 直った。
3. B・R1-n2: 3.4 に縮みの基準（共有の連鎖に対する得の中央値・予測の検定の参照とは違う）と楽観の上界（18 セルのうち 4 で正・どれも 1.3×10⁻⁴ 未満・楽観の上界の 4 セルが 18 の中にあることを確かめた）。→ 直った。
4. R1-M2: 限界 "Conditions ..." に 1 文（10⁻² で k=110 の検出が k=50 より少ない〔P 16→5・R 9→7〕のに、k=110 で較正の書き手の全員の 1 次の連鎖が正・原因は未確かめ）。→ 直った。
5. E・H: 考察の drift の文を順序と範囲に（7 of 8・短い記録で多い〔表 3 で確かめた〕）。序論を "Each level of the main map" に。→ 直った。
6. F・E: 考察の 18/27 の繰り返しを消し、p ≤ .005 を要旨と考察から外した（残りは方法 2.1・3.2・限界の 3 か所）。要旨に "first-order" を入れ "the same record lengths" に。→ 直った。
7. N4: 3.5 の割合の条件を外した読みと限界の境界の印に post hoc の印。→ 直った。
8. R1-n1: "comparing the types before the false-alarm gate"。→ 直った。
9. R3 nit: 要旨の "crossing" を "varying ... and, on real sessions, kind" に・限界を "at least one of three reference spreads" に。→ 直った。
10. R2-4: Open Practices に得られる得のコードの 1 句。推奨には足していない。→ 直った。
11. R2-5: 限界 "Conditions ..." に配備の場面の 1 句。→ 直った。
12. E minor: 3.2 の印の内訳を 1 文に縮め S10 へ参照・乱数の文を消した（S11 の "Random numbers" の段にある）・42% を限界の偽陽性の候補の原因の文へ・見出し 3.6 を "The volume null removed no counted cell on base P and was not a gate on base R" に。→ 直った。
13. 作業記録: outline §5・decisions 判断 12。→ 下で直した。
nit R2-8: 限界 "The size axis favours identification" に「得られる得はどのセルでも段の神託の得より小さい」（out_*.json で全セル確かめた）。→ 直った。

新しい矛盾の確かめ: 要旨・序論・3.4・考察・結論の 9/27・18/27・5/4 の数が互いに合う。ビルドはエラー・未定義・overfull 0（main 19 頁・supplement 19 頁）。本文 6,590 語（round 3 の版から 221 語増・足したのは主に 3.4 の 0.8 の記述と楽観の上界・限界の 3 文）、要旨 245 語、7 語の重複は前からの 1 件だけ。
