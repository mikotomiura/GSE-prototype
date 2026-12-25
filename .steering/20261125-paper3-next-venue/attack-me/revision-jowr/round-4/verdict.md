# verdict（revision-jowr round 4・対象 commit e6e9ef9a）

## 1. 判定: minor revision

- 各役: R1 minor・R2 minor・R3 minor・E「査読に回す」（round 3 は「直してから回す」）。有効な査読 4/4（R1〜R3・E）。監査役も返った。
- 判定の推移: round 1 major → round 2 minor → round 3 major（UB を足した版）→ round 4 minor。
- Step 5: revision で minor → 直して投稿へ進むことを推奨する（直しは書き方と付録の記録で、主張に触れない）。

## 2. 一致した指摘（分母 4: R1・R2・R3・E。監査役は別に書く）

| # | 論点 | 挙げた役 | 裏取り |
|---|---|---|---|
| A | 開始点の差が何の差か（訓練の目的で、評価の得とは別の量）を序論 61・結論 410 が言わない。4.5 も含意を言わない。事前に決めた量でないのに "not prespecified" の印が無い | R1-2・R2-m3・R3-M-1/M-2・E-M1（＋監査 1-c） | 真（61・339・410・210 を確かめた） |
| B | UB に post hoc の印が無く、S8 の数え方の規則（736）が (14) の例外だけで (18) に触れない。序論 62 "the analyses on CoAuthor and CS1 are exploratory"・抄録と結論の "under conditions fixed in advance" で UB が確かめの試験に読める | R1-6・R2-M1・R3-M-4（＋監査 2-a・3-a） | 真（42・62・210・337・410・734・736） |
| C | 抄録 "the gain stayed small" が前の 17% と並んで「隔たりで縮んだ」と読める。k の限定が無い | R1-1・R2-m1・R3-N-1（＋監査 1-a） | 真（42） |
| D | 考察 384 "as in CoAuthor at $k=1$" は片寄った比べ（k = 2 は 0.066 で UB の最大 0.043 より大きい・記号の数で揃えると UB の方が一貫して小さい） | R1-3・R2-m2 | 真（384・339・S18 1279。数は notes の追記 2 と一致） |
| E | 抄録に UB の課題（書き写しと自由課題）が無い | R2-m5・R1-1（後半） | 真（42） |

1 人だけの指摘:
- R1-4 own chain に対する joint choice の値（+0.044〜+0.169）が表にも S18 にも無い — 真（339。notes 64 の集計にある）。
- R1-5 "reproduced" の 2 セルはどちらも得の区間が 0 をまたぐのに本文が言わない — 真（表 5 352・356）（＋監査 2-d）。
- R1-7 表 3 は「per-writer を支持する割合」、表 5 の own chain は「0 より下の割合」で向きが逆 — 真（272・344）。nit。
- R1-8 337 "written and archived before any code or symbol" と S18 の実記号の前の変更 4 件 — 真（337・1277）。nit。
- R2-m3(ii) S18 1283 "Their difference is a property of the fit on short records" は同じ文の数（k = 2 の 0.014 < k = 15 の 0.079）で支えられない — 真（＋監査 2-b・3-b。notes の追記 2 の私の読みの言い過ぎ）。
- R2-m4 関連研究 68 の Conijn 2025（31%・49%）は人のアノテーションとの一致の数で「Baselines matter」の例に合わない — 真（68。原文 conijn.txt の逐語を確かめた）。
- R2-m6 考察 388 の含意がヒントの時機の例に寄っている — 真（388）。設計の判断。
- R2 nit: 337 の書き出しの主語・68 "was not related" は原文 "no reliable differences" より強い（duxspeltz.txt で確かめた）・384 の 1 文が長い — 真。
- R3-M-3 EM の局所解の但し書きが付録 S8 739 にしか無い — 真。
- R3-N-2 UB の τ = 0 で収束しなかった件数が S18 に無い — 確かめられない（UB の件数は手元の集計に要確認）。
- E-M2 抄録 "In programming-course data, the shared model itself was selected." と 60 行が CS1 の役割を言わない — 真（42・60）。
- E-m1〜m4（付録へ移せる候補・繰り返しの位置・抄録の perplexity が未定義・4.5 が 5 節の規則に依る）— 真（位置を確かめた）。語数と構成の提案で、任意。

監査役のみ: 1-b（格子は探索の段で広げたものが UB の近くに無い）・1-d（経験ベイズの留保が「書き手の違いの大きさの推定ではない」を落とした・判断 40 の後退）・2-c（339 の CoAuthor の k = 5・15）・3-c（「3.5 の規則により」は前提が欠けた場合）— いずれも真。

メインが見つけたこと: 公開する jowr.tex の 2 行目のコメントが `.steering/` の生成スクリプトのパスを名指している（mbr.tex・tmlr.tex・outline.md にも同じ形。to_jowr.py の出力の頭）。投稿で .tex を上げるなら消す。Codex の入力からはこの 1 行を除いた。

## 3. 直す一覧（案・主張は変えない）

minor:
1. A: 序論 61 と結論 410 から開始点の句を消し（約 45 語減）、4.5 に「訓練の目的の差で、短い記録で EM が別の解に着くことを示すが、評価の得のばらつきの上限ではない（not prespecified）」を 1 文。S18 の "property of the fit on short records" を「UB に固有ではない（CoAuthor でも k = 1 で得を上回る）」に下げる。notes の追記 2 の読みも同じに直す（追記 3）。
2. B: S8 の数え方の規則に (18) の扱いを 1 文（結果を見た後に企画・条件は実記号の前に記録・post hoc と印を付け、変更に数える〔10 件〕か例外か）。推奨: post hoc と印を付ける（4.5 の頭 "(post hoc)"・S8 を 10 件に）。序論 62 を "all analyses are exploratory"。抄録・結論の "under conditions fixed in advance" を消すか "before its symbols" に。
3. C＋E: 抄録の UB の文を "In transcription and free typing about 28 days apart, the loss to the own chain recurred; the same-structure gain was small with one or two training sessions." の形に（200 語の内で）。
4. D: 考察 384 の "as in CoAuthor at $k=1$" を消す。
5. R1-5: 339 に「規則を満たした 2 セルは、どちらも得の中央値の区間が 0 をまたぐ」の句。同じ段落のキーボードの文を S18 へ移して相殺。
6. R1-4: S18 にセルごとの joint choice − own chain の中央値を足す（付録・集計の値）。
7. R3-M-3: 限界 401 に "EM local optima were not separated from the reported differences"、同じ項目の "and every analysis marked post hoc came after seeing results" を消して相殺。
8. R2-m4: Conijn 2025 を関連研究から限界の「人のアノテーションと照らしていない」へ移す。
9. 監査 1-d: 3.3 の経験ベイズの句に "not an estimate of how much writers differ" を戻す（判断 40 のとおり）。
nit:
10. R1-7 表 5 の own chain の割合の向きを表 3 に揃える（"share of writers favoring the per-writer fit"〔0 より上〕に替え、値を 1 − 割合に）。
11. R1-8 337 を "fixed before its real symbols (changes in \Sref{18})"。
12. R2 nit: 337 の書き出しを "In CoAuthor and CS1, whether ..." に・68 を "was not reliably related"・384 の UB の部分を別の文に。
13. 監査 3-c: 339 を「規則が求める検出の限界が無いので」に。
14. メイン: to_jowr.py の出力の頭のコメントから `.steering/` のパスを消す。
任意（設計の判断）: E-M2（CS1 の役割の 1 文）・R2-m6（ヒントの例を書き手の安定の研究への 1 文に置き換え）・E-m1（付録へ移す候補）・R3-N-2（収束しなかった件数・集計を確かめてから）。

## 4. 監査役
- 意図にあって対象物に無いもの: 1-a（抄録の k の限定＝C）・1-b（格子は探索の段）・1-c（開始点の差の意味＝A）・1-d（経験ベイズの留保）。
- 漂流: 2-a（UB を確かめの試験に読ませる並び＝B）・2-b（"short records"）・2-c・2-d。
- 4b. E の判定は「査読に回す」（M1・M2 の文の直しを推奨）。1 の判定は R1〜R3 の minor から決めた。
- 4c. 本文の語数: 7,792（e6e9ef9a・round 3 の版 ff660ad6 は 7,989 → −197）。

## 5. 逸脱・注入
- 失敗した役なし。保存の検査（secrets-filter 0・一覧の外の絶対パスなし）を 5 本とも通した。接地の引用は役ごとに確かめた（monaco・singer・pohle・duxspeltz・conijn・ulasik・varma・liumeng・mensh の 12 件すべて在る）。原稿の引用 23 件を行で確かめた。
- 注入の疑い: なし（全役）。

## 6. 研究者に問うこと
- 直す一覧 1〜14 の承認（B の post hoc の扱いは推奨＝印を付けて変更 10 件）。
- 任意の 4 件をどうするか。
- Codex を加えるか（入力は e6e9ef9a の jowr.tex 全体＋規程の抜粋＋既知の未決 7 件。`--preview` を確かめた。2 行目の内部パスのコメントは除いた）。
- 直した後に閉じて投稿の準備（図の zip・PDF）へ進むか。

## 7. Codex（別枠・研究者の OK の後に 1 回・推奨 minor）

- 入力: e6e9ef9a の jowr.tex 全体（2 行目の内部パスのコメントを除く）＋規程の抜粋＋既知の未決 7 件。exit 0・secrets-filter 0・応答に絶対パスなし。台帳は送る前に 157,880 / 800,000。
- ① 訓練の目的の差は予測の得の誤差幅ではない（4.5・結論）— 真。Claude の査読者の一致 A と重なる。
- ② UB の入力単位（系列の始めと終わり・無入力・分割と状態のリセット）が書かれていない — 真（Codex だけ・新しい穴）。条件 U1・U2 のとおり（1 ファイル＝独立の系列・時刻はファイルの最初の行から・t0 は最初の押下）を S18 に書いた。
- ③ 十倍の規則は固定の平滑化の得と、他人で選んだ倍率の対称の当て直しの残りを合わせる — 真（Codex だけ）。規則は変えず、S18 に 1 文で書いた。
- 注入の疑い: なし。

## 8. 研究者の採否（2026-12-25）と直しの確かめ

研究者: 直す一覧 14 件（推奨）・Codex を加える（推奨）・直して閉じ投稿の準備へ（推奨）。記録は判断 48。直した版を 1 件ずつ確かめた（`jowr.tex` を Grep）:

1. A: 序論と結論から開始点の句が消えた（"smaller than the difference between" 0 件）。4.5 338 行に "(not prespecified); this difference, on the training symbols, ... does not bound the uncertainty of the held-out gain"。S18 1282 行 "not particular to UB"・"property of the fit on short records" 0 件。notes 追記 3。— 直った
2. B: 4.5 336 行 "(post hoc)"・S18 "is marked post hoc"・S8 735 行 "Ten changes"・"(j)"・数え方の規則に UB の理由。序論 61 行 "all analyses are exploratory"。"under conditions fixed in advance" 0 件。— 直った
3. C＋E: 抄録 "In transcription and free typing about 28 days apart, ...; with one or two training sessions, the gain was small."（200 語）。— 直った
4. D: "as in CoAuthor at $k=1$" 0 件。— 直った
5. 4.5 338 行 "the interval of the median gain spanned zero"。— 直った
6. S18 1284 行 "Other values"（+0.044〜+0.169 のセルごと・98〜100%）。— 直った
7. 限界 400 行 "local optima of EM were not separated from the reported differences"。— 直った
8. 関連研究から Conijn 2025 を外し、限界 397 行へ。— 直った
9. 3.3 154 行 "not an estimate of how much writers differ"。— 直った
10. 表 5 の題 "favoring the per-writer fit" と値（0.00・0.18・0.04）。tables.md の「良」の割合と一致。— 直った
11. 4.5 336 行 "fixed before its real symbols (changes in \Sref{18})"。— 直った
12. 4.5 の書き出し "In CoAuthor and CS1, whether sessions are days apart is not known."・67 行 "not reliably related"・考察の UB を別の文に。— 直った
13. 4.5 338 行 "needs a detection limit, which was not computed"。— 直った
14. jowr.tex に "steering" 0 件。— 直った
Codex ②③: S18 1278 行・1280 行。— 直った

新しい矛盾の確かめ: 序論 60 行と限界 397 行がどちらも "rests on CoAuthor"（同じ向き）。4.5 と限界がどちらも CoAuthor と CS1 の日の隔たりは不明と書く（同じ文の形・重なりは 1 文）。S8 の (14) と (18) の扱いの違いは規則の文に理由を書いた。
語数: 本文 7,792 → 7,717（count_jowr.py）。抄録 200。53 頁。エラー 0・未定義 0・"??" 0。

閉じる: round 1 major → 2 minor → 3 major → 4 minor。revision で minor のため Step 5 の基準で閉じた。tmp/ は消す（panel.md の URL と SHA-256 から取り直せる）。
