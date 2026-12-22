# verdict — attack-me・stage `manuscript`・round 4（探索の分析 2 つを入れた縮めた版）

作成: 2026-12-22（G-GEAR・メイン）。対象物: commit `c0a60606`（枝 `docs/ime-brm-shorten`）。

## 1. 編集者の判定: **major revision**

- 有効な査読: R1・R2・R3 の 3 / 3（3 人とも接地に入り査読まで進んだ）、E も有効。判定を出す条件を満たす。監査役 1 本と Codex 1 本も返った。
- 推奨: R1 major・R2 minor・R3 minor（major 寄り）・Codex major。E は「査読に回す」（送る前に直すのが望ましい 2 点つき）→ Skill の 4b により R1〜R3 から決める。
- 甘くしない理由:
  - (i) 足した探索の分析が、本文の言い方を根拠より強くした。考察の macOS の段落は「主の範囲で・主に」を落とし、同じデータで選んだ規則の評価を「直接示す」とし、検出の改善を「一致」全体と「規則の性質」に広げた（R1・R3・監査役・Codex の 4 本。R1 は round 3 の #2 の後退と判定）。
  - (ii) 長さをそろえた分析の読みが、走らせる前に記録した読み方（判断 244: K = 10 と K = 100 の両方で近い偶然でなければ「長さの手がかりを除いても残る」）から外れ、「識別の大部分は長さによる」を結論にした。その外れを開示していない（監査役）。同じ所を R3・Codex は過剰な帰属、R1 は残りが S6 の Backspace の連なりに集まることを補遺の表が示すのに本文が「分からない」と書く、E は抄録が伝えない、と指摘した。
  - (iii) 探索のスクリプトと、表 5 と新しい値を生成した道具が、アーカイブしたリリースに無い（TOP Level 2・R1・R2・R3・Codex・監査役の 5 本）。
- どれも新しいデータも解析も要らない（全員一致）。言い方の直し・開示の追記・リリースで直せる。
- 注入の疑い 0・捏造 0・失敗した役 0。

## 2. 裏取り

- 応答はサブエージェントの記録ファイルを使わず、届いた本文を `tmp/<名>.raw.md` に書いた（R1・R2・R3・E・監査役は要旨と逐語の引用を保ちつつ体裁を詰めた写し、Codex は全文）。`scripts/secrets-filter.sh` は 6 本とも 0。写しに絶対パスは残っていない（応答の中のパスは原稿の dir と round 4 の `tmp/sources/` だけだった）。
- 接地の引用は査読者ごとに 1 件以上を、空白を正規化して本文で照らした: R1 Plant "can they honestly state what the timing accuracy"・Giavarina "Acceptable limits must be defined a priori"／R2 Conijn "caution should be taken when generalizing"・Monaco "under a specific set of assumptions, and not in general"（本文は "defensemitigates the possi- bility ... speciﬁc" と語の結合・改行・合字。目で確かめて一致）／R3 Wicherts "clearly distinguish between these very different types"（本文は "diﬀerent" の合字。一致）・Koo & Li "software information"／E Mensh "Only the central idea of the paper should be touched upon multiple times"。全部在った → 捏造 0。
- 対象物の箇所: 主な指摘は開いて確かめた。S6 の残り（`explore-length-matched.tex` で K = 10 の S6 が 0.473・0.455、ほかの場面はおおむね 0.07〜0.19）、対象でない層の低下（`explore-alt-rules.tex`: off の S6 が `R_punct` で 0.448・`R_tab` で 0.438、R0 は 0.476）、`declarations.tex:103`（§6.1 を越えた選び方の古い文）・`:104`（`sec:method-analysis` の参照）・`:110`（抄録に K = 100 は無い）、`cost.tex:8`（idle の定義）、判断 244 の読み方の文、Codex の「Table 5 は検出だけ」（表 5 は recall と precision だけ）。

## 3. 指摘のまとめ（Y 番号・◎ は 2 人以上の一致・分母は有効な査読 4〔R1〜R3・E〕・A = 監査役・C = Codex 別枠）

★ = 研究者の判断が要る。

| # | 指摘 | 誰 | 判定 | 直す案 |
|---|---|---|---|---|
| Y1 ◎ | 強めた軸が根拠より強い: discussion.tex:21–24「set by the rules rather than by their execution」「shows this directly」「a property of the rules that infer them」「removed most of the disagreement」に主の範囲・検出だけ・同じデータの限定が無い。"closely"（:17）は評価の語 | R1・R3・A・C | 真 | 「主の範囲で、主に規則が決めた。規則を選んだのと同じデータでの探索の評価はこれと整合する: 3 つの変更で主の範囲の検出の不一致の大部分が消えた（全試行では一部）」。「property of the rules」は消すか "in this design" で縛る。"closely" を値の参照に。序論の貢献 2 と結論に「on the same data」 |
| Y2 ◎ | §6.3 の "rose from 0.896 / 0.916" の基準は規則の行と参照の比べ（R0）で、抄録と §6.2 のロガーの値（on 0.914）ではないのに主語が無い | E・R1 | 真 | 文の頭に「the specified rows (R0) against the reference」。表 5 の見出しに「R0 is the comparison of the specified rows, not the logger」 |
| Y3 ◎★ | 長さの読み: 走らせる前に記録した読み方から外れ未開示（A）・「most of the accuracy came from the length」は寄与の断定として強い（R3・C）・残りは S6 の Backspace の連なりに集まるのに「cannot be told」（R1）・抄録が伝えない（E・R3） | A・R3・R1・E・C | 真 | 記録した読み方どおりに書く:「長さをそろえても 100 候補では登録の幅を超えて残った。10 候補では幅の中に入った（0.90 → 0.14）」。寄与率の言い方は「正答率は囮の長さの構成に強く依存した」に。S6 の集中を補遺の表を指して 1 句（記述・事後の読み）。考察と結論も同じ言い方に。抄録は問い 2 |
| Y4 ◎ | 示唆 (c)「伏せるべきは文字のキーの連なりの長さ」は、打鍵間隔の用途と両立せず（1 打鍵 1 行の記録は長さを持つ・時間を持つ記録は判定していない）、Backspace の連なりも落とし、順位づけは確立していない | R2・R1・C | 真 | R2 の案: 打鍵間隔を保つ記録は長さも保つので、この研究からは共有してよいと言えない・長さを落とした記録は打鍵間隔に使えない・前提（時間なし・既知の候補・1 試行・合成入力）。今の 1 文と置き換え |
| Y5 ◎★ | 探索のスクリプト 2 本と、表 5 と新しい値を生成した `results_tables.py` がアーカイブに無い（TOP Level 2）。Code availability は生成の道具を 1.0.2 と書いたまま | R1・R2・R3・C・A | 真 | 問い 3（リリース 1.0.3 を Zenodo に出す時期）。文は今の事実に直す（生成の道具も 1.0.2 の後） |
| Y6 ◎ | 抄録の pooled と OPS の「within section 6.1」: §6.1 は主の推定を層ごとと定め、抄録は "ranges of their intervals"、pooled の区間は不確かさの下限 | R3・A | 真 | OPS を「§6.1 の抄録の規則（区間の範囲）から外れて pooled の推定を置いた」と言い直す（判断 241 の決定は変えない）。`declarations.tex:103` の古い文を直す |
| Y7 | 走らせる前の記録を本文から検証できない（識別子が無い）・照合の許容が data.md（2.2e-16・緩めたことが無い）と OPS（1e-12）で食い違う | R3 | 真 | data.md に「1 回目の後に照合を浮動小数の相対 1e-12 に緩めた・実際の差は最大 2.2e-16」を足す。事前の記録は非公開の作業記録にあるので、Code availability に「手順は走らせる前に著者の作業記録に書いた（日時）」と事実を書くか、その要旨を公開物に置く（問い 1 の中） |
| Y8 | 対象でない層が下がったことを書いていない（判断 244 は「そのまま書く」と決めた） | A | 真 | 「`R_punct` と `R_tab` は S6 の recall を下げた（表 S）」を 1 句 |
| Y9 | 登録が挙げた 4 つ目の不一致（ライブ変換が入の 2 回の Return・Escape）を評価しなかったことと理由が無い・S10 の但し書きが半分 | A | 真 | 補遺の手順（生成の文）に理由を 1 文、本文の「Three variants」に「the fourth needs the setting of live conversion, which the logger does not observe」 |
| Y10 | 「excluded zero except for ...」が主の範囲の話だと書いていない（全試行では別の差も 0 を含む） | A | 真 | 「in the primary scope」 |
| Y11 | 補遺と data.md の「four variants」と本文の「Three variants」 | R3・A | 真 | 補遺の生成の文を「three variants and their combination」に |
| Y12 ◎ | Conijn の 36 ms は語の間の休止（このログでは計算できない）・「key press times (5 ms)」は保持が 60 ms 固定で確かめていない | R1・R2 | 真 | 比べを「mean between keys」に替え、押下時間を消す |
| Y13 ◎ | 「copy task」の例は登録が評価しないと書く「既知の最終テキストとの照合」に近く、実害も弱く見せる | A・R2 | 真 | 例を消し、限界の評価しないものに「既知の最終テキストとの照合」を足すか確かめる |
| Y14 | Declarations の細部: OPS の参照 `sec:method-analysis` → `sec:results-session`・抄録に K = 100 は無い（:110）・"No registered analysis was changed" は D8・D10 まで否定に読める | R3・A・C | 真 | 直す（「今回足した探索で」に限定） |
| Y15 | idle の定義「neither a person nor a plan operated」と、標本を始めた打鍵（倫理の欄） | R3 | 真 | 「after the key presses that started the sampling」 |
| Y16 ◎ | 表 8 の見出しの "(section 6.10)"・cost.tex と OPS の節番号 | E・R1・R2 | 真 | 生成の見出しを「of the registration」に（既存の生成ファイルを変えることになる → 問い 1 で承認を取る）。本文は言葉で |
| Y17 | Windows の変換の要約の読み（ICC・偏り・κ）が示唆に無い・Windows の κ を本文で読まない | R2 | 真 | 示唆 (a) の後に 1 文、結果に κ の範囲を 1 句（値は生成済み）。同じ節の重複で相殺 |
| Y18 ◎ | `R_punct` と `R_bs` はロガーの記録から再計算できない（minus を区別しない・文字のキーの中身）・`R_bs` は計画の生成器のローマ字の表を使う（基準と測定の独立性）・データセットの用途 (b) と食い違う印象 | R2・R1・C | 真 | 限界の文に「`R_punct` と `R_bs` は記録しない区別を要し・`R_bs` は計画の生成器の表で字数を数える」。dataset (b) を「送った打鍵の記録に」 |
| Y19 | データセットで規則を選んだら、選ぶのに使わない記録で評価すべきという注意が無い | R3 | 真 | dataset の Uses に 1 句 |
| Y20 ◎ | 本文が長い（E: 表 4 の specified rows・表 6 の列・同じ値の列・逸脱の列挙を補遺へで 1,000〜1,500 語減／R2: 表 7 の counts_only の行・結果の範囲の再掲） | E・R2・C | 真（一部） | 生成の表の体裁を変えるのは既存の生成ファイルの書き換えになるので、文の側だけ: 同じ値の列（0.000–1.000 ×6・0 blocks ×3・±1.0 ms ×3）を「どのセルでも」にまとめる（値は \rv のまま 1 つずつ残すか、問い 1） |
| Y21 ★ | 比例誤差と分布（3 round 目）。少なくとも限界に書く（context-B の意図にもある） | R1・A | 真 | 問い 4 |
| Y22 | 「needs a logger that records text or key names」はアプリに依る文字なしの口もある | C | 真（一部） | 「or an application-dependent route」 |
| Y23 | 序論の軸の文に「アプリを問わない口のうち」が無い | A | 真 | 1 句 |
| nit | 結論に「without times, with decoys from this corpus」・ICC のソフトウェアの版・Monaco の引用の主語・抄録と序論の "registered near-chance rule" の定義・データセットの位置・表 S4 の要点を本文へ | R2・R3・E | 真 | 結論の句と ICC の版は直す。Monaco は原典の抄録の範囲で「spatial and temporal」に。節の移動と表 S4 は語数が増えるので直さない案 |

Codex の別枠: C1（Y1）・C3（Y3・Y4）・C4（Y5）・C6（Y14）・C7（Y20）は Claude の査読者の指摘と重なる。Codex だけ: C2 の一部（規則比較の評価集合の明示 → 表 5 の見出しに「same trials and reference sessions as R0」）・C5（Y22）。既知の未決（比例誤差・題・下限の言い方）は Codex は再掲しなかった。

## 4. 意図の監査役（A）

- 意図にあって対象物に無いもの: 記録した読み方どおりの記述（Y3）・対象でない層の低下（Y8）・4 つ目の不一致（Y9）・比例誤差の限界（Y21）。
- 漂流: Y1・Y13・Y23・"closely"。
- 矛盾: Y6・Y14・Y5（生成の道具）・Y10・Y11・宣言の承認の文。
- 意図の側の誤り: `outline-shortened.md` が判断 241・242 の前のまま（"新しい解析は足さない"・"bounds"）。→ 外枠に「探索の分析 2 つを足した・軸の言い方は判断 246」の注を足す。context-B の「比例誤差は限界に書く」は判断 241 と食い違っていた（メインの書き誤り。問い 4 で決める）。

## 4b. 編集者 E の判定: 査読に回す

理由: 貢献は 2 頁で 1 文にでき、BRM の範囲に入る。公開の要件も満たす。残る問題は査読で扱えるか、移す・まとめるで直る。送る前に Y2 と Y16 を直すのが望ましく、抄録の長さの句（Y3）は査読者がまず突く所。

## 4c. 本文の分量

- この round の対象物（`c0a60606`）: 本文 12,350 語（pypdf・Declarations の前まで）・雑誌の体裁 41 頁。前の round（round 3・`f2abb0bf`）は同じ測り方で 11,492 語 → +858 語（round 3 の直し `71d0d8f1` の 11,854 語から +496 語）。
- 直しの見込み: Y1・Y3・Y4 は置き換えで ±0、Y8〜Y10・Y17〜Y19・Y22・Y23 で +150 語前後、Y20 のまとめで −100〜−200 語。目標（判断 246 で 12,500 語以下）の中に収める。

## 5. 逸脱・その他

- 返った時間: E 2.1 分・R3 3.4 分・R1 3.6 分・監査役 4.4 分・R2 4.4 分（締切の中）。
- Codex: 1 回・56,899 token（メインの台帳 `C:\GSE-prototype\.codex\budget.json`・今日の計 111,657・上限 800,000）。入力から著者の氏名・メール・ORCID・所属・repo の利用者名を除いた。ラッパーの決まった前置き（設計相談向け）が付いた。
- 依頼文の渡し方: 依頼文をファイルに置き、起動の文で「最初にこのファイルを読み従う」と指示した（round 3 は依頼文を起動の文に貼った）。5 本とも依頼文どおりに接地し、読んでよいファイルの外を読んだ形跡は応答に無い。

## 6. 研究者に問うこと（推奨つき）

1. 直す一覧（★ 以外）の承認 → 推奨: 全部承認。ただし Y16 の生成の表の見出しの直し（既存の生成ファイル `table-cost.tex` を変える）は、値ではなく見出しの語だけなので許す。Y20 は文の側だけ（表の体裁は変えない）。Y7 の事前の記録は、公開物に「走らせる前の手順の要旨と日時」を置く。節の移動と表 S4 は直さない。
2. ★ Y3 抄録: 推奨は「長さの句を足す」。抄録は 248 語。§6.1 の項目（主の範囲の値・範囲で外した割合・全試行の値）は残し、ほかの言い回しを詰めて 250 語以内に収める（例 "exploratory length-matched decoys reduced this to near chance among 10 candidates but not among 100"）。
3. ★ Y5 リリース: 推奨は「この版を次に誌に出す時（査読の後の改訂か別の誌）に、スクリプト・生成の道具・結果を release 1.0.3 として Zenodo に出す。今は文を事実に直すだけ」。Zenodo の publish は毎回研究者の確認が要る。
4. ★ Y21 比例誤差: 推奨は「限界に 1 句だけ足す（比例誤差と差の分布の形は確かめていない・補遺に分位点がある）。図と解析は足さない」。
5. 直した後（Step 5）: major なので次の round を回す基準に当たる。推奨は、直したあとメインが直しの確かめを行い、round 5 は研究者が全文を読んで直しを入れた後に回す（1 回の費用は Opus 5 本・Codex 約 57,000 token）。
