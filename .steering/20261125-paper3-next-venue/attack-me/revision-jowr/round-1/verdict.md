# verdict（revision-jowr round 1・stage revision・投稿先 JoWR・対象 commit 54d76886）

## 1. 判定: major revision（4b の規則による。E が「直してから回す」）

- 各役: R1 major・R2 major・R3 minor・E「直してから回す」・Codex は第 2 節の別枠。
- 有効な査読: R1〜R3・E の 4 本（全員が接地に入った）。判定を出す条件を満たす。
- 接地の逐語: メインが tmp/sources を正規化して引き、各役 3 件以上（計 20 件）を確かめた。すべて本文にあった（例: R1 "additional states may be able to capture this ignored data structure"（pohle）、R2 "This similar -genre caveat is clearly necessary"（duxspeltz）・"we distinguish four different types of segmentation approaches"（conijn）・"Research on bursts has a long tradition"（ulasik）、R3 "The parameter selection bias, on the other hand, is always negative"（varma）・"amounts to only an internal consistency check"（liumeng）、E "Focus on a single message"・"minimize the number of loose threads"（mensh））。捏造は無し。
- 指摘の引用した対象物の位置は、メインが jowr.tex を grep して 29 件を確かめた（すべて在った）。
- 指摘の出どころ: 中心（抄録と序論の言い切り・三状態と重なる窓の限定の脱落・考察の 2.5 と 4 倍・合成の節の継ぎ目・参照の壊れ）は、組み替え（判断 38）で私が書いた文と、外枠の JoWR 版の段落（outline）の言い回しから出た。書く研究としての穴（先行の手続きの要約・手順のまとめ・CoAuthor の書く条件・記号の構成概念）は JoWR の 3 部の基準から新しく出た。新しい計算を求める指摘は R3 M4（取り置いた 30% での確認）だけで、R3 自身が必須ではないとしている。

## 2. 一致した指摘（分母 4: R1・R2・R3・E。監査役と Codex は別に書く）

| # | 指摘 | 一致 | 監査役 | 裏取り |
|---|---|---|---|---|
| A | 抄録 "for reasons unrelated to the writer"・"In two public keystroke datasets ... passed by a wide margin"、序論 "little to do with the writer"・"most of its advantage disappeared"・"An advantage that a stronger shared model removes is not a description of the writer" が根拠より強い。CS1 では得がそろわない（235 行）。書き手ごとの頻度の差と持ち越す差は書き手の差でもある（388・392 行）。比は違う 2 つの共有モデルに対する差の比（220 行）で、"disappeared/removes" は分解に読める | 2/4（R1 M1・R3 M1） | 1-1・1-3・3-2（外枠の JoWR 版の段落そのものが同じ形・3-1） | 真（42・54・56 行）。組み替えで私が書いた文。MBR の抄録は "this depended on the comparison" だった |
| B | 考察 392 行の "2.5 and 4 times a stable planted difference" は結果の本文に無く、381 行と S16 の "not stable across seeds" の但し書きを落として仮説の根拠に使う | 3/4（R1 M7・R2 M11・R3 M2） | — | 真（392 行。381・1144・1171 行に但し書き）。MBR 版から持ち越した文（revision 5 で足した）で、JoWR で但し書きの近さが変わった |
| C | 合成の節の継ぎ目: 370 と 373 行が同じ句 "how small a per-person difference the protocol can return"、376 行 "Finally" の後に 5.3 が続く、370 行 "The results above concern real writers" だが 5.3 の傾けは実在の書き手 | 3/4（R1 M5・R2 M5・R3 n1・n2） | — | 真（370・373・376・381 行）。判断 38 の 4 の移しで生じた |
| D | JoWR の 3 部の (1)「前の手法の詳しい要約と埋める隙間」が薄い。書く研究の文献は 1 段落・5 本。書き手の安定を確かめる手続きの型（課題をまたぐクラスタ・相関・書き手ごとの模型の予測）を並べていない。書く研究の外の段落（気分・ストレス・知識追跡など）が本文に多い | 4/4（E Major-2・R2 M3・R1 M8・R3 f） | — | 真（78 行の 1 段落。81〜95 行の 5 段落は書く研究の外） |
| E | 3 部の (2)「読者が自分の研究で使える方法の記述」が手順として 1 か所にない（3.3・3.5・5.1・推奨に散る） | 3/4（E Major-1・R3 m5・R2 M9） | — | 真 |
| F | CoAuthor の書く条件（言語モデルの提案の挿入・物語と論説が混ざるジャンル）を、書き手の安定の問いの条件として扱っていない。提案の挿入が特徴量にどう入るかが本文にない | 3/4（R1 M4・R2 M1・E Major-3 の後半） | — | 真（本文に "suggestion" 0 件・"genre" は 78 行の引用だけ。付録 S3 は "Inserted text is used for its length only" だけ）。kit の adapters/coauthor.py は提案の事象と言語モデルの挿入を打鍵として数えず、2 文字以上の挿入を捨てる → 記述の不足で、計算は要らない |
| G | 書く研究の外の語（nats・perplexity・MAP・EM・prior mode・smoothing effect・first/second null・symmetric remainder）と、主結果・但し書きの言い直しが多い（"stated once, in Section 7" と宣言して守らない） | 3/4（E Major-4・Minor-1・R2 M4・R3 m4） | — | 真（E が位置を列挙: 残りの帰属の但し書き 7 回・格子の拡張 5 回・比は記述 6 回） |
| H | 抄録 "In programming data, the shared model itself was chosen." は本文なしで読めない（規程 "interpretable without reference to the body"） | 2/4（R2 M8・R3 m2） | — | 真（42 行） |
| I | 付録の表の `\footnotemark`（規程 "Only use end notes ... (not footnotes)"） | 2/4（R1 N1・R2 M12） | — | 真（463〜491 行の 8 か所） |
| J | per-person と per-writer の揺れ。プログラミングの学生を writers と呼ぶ | 3/4（R2 M10・R3 n3・E Major-3 の前半） | — | 真（題と本文は per-person、抄録と序論は per-writer。134 行 "we also call its students writers"） |
| K | 記号の構成: "burst" が書く研究の定義（2 秒前後の休止で区切る P-burst）と違う（200 ms）。重みと閾値の来歴が無い。手続きが記号の作り方に依らないかを言っていない | 2/4（R2 M2・R1 M3） | — | 真（155・560・565 行） |

1 人だけの指摘（すべて裏取りした）:
- R1 M2: 推奨する比べ（AR3・τ を他人で選ぶ）は植えた安定した差の約 1% しか回収しないので、推奨と同じ所でそれを言うべき — 真（381 行）。推奨 (3) の検出の限界と同じ根だが、推奨 (2) の直後に無い。
- R1 M3 の前半: 抄録が "overlapping" を言わない — 真。MBR の抄録は "26 smoothed rhythm symbols over overlapping 30-second windows" だった（私が組み替えで外した）。
- R1 M6: 95 行 "That comparison is made within the data used for fitting" の指す先が直前の AR-HMM の文になっている — 真（MBR 版から）。
- R1 M9: 159 行 "HMMs with 3 and 10 hidden states" は選択の格子（HMM3 と AR1〜AR3）と食い違って読める — 真（MBR 版から）。
- R2 M6: 多層の HMM の話が本文の 4 か所に残る（とくに考察 392 行の仮説の約 120 語） — 真。判断 39 は方法の段落だけを移した。
- R2 M7: 78 行 "methods papers report" は引用 1 本で複数形 — 真。
- R3 M3: 書き手の分割を「楽観の検査」と掲げる（69 行 "checks the optimism"・388 行 "survives a split"・表 3 の題）が、310 行は "leaves little room for optimism to show" — 真（MBR 版から）。
- R3 M4: 取り置いた 30% の書き手で確認していないのに推奨を一般の実践として書く — 真（134 行）。対応の案は「確認の検査をまだ経ていない」の 1 文（計算はしない）。別のデータの確かめ（UB の枠）が予定にある。
- R3 m1: 276 行 "the next two sections test this" は組み替えで指す先がずれた（次は 4.4 と 4.5 で、平滑を試すのは 4.4 と第 5 節） — 真。
- R3 m3: 「計算の前にリポジトリへ固定した」を第三者が確かめられない — 真（著者注は匿名のためリンクを伏せる）。
- R3 n4・R2 M12: 図 1 の \bfseries — 真（規程の "not bold" が図の中に及ぶかは規程から読めない）。
- E Major-3 の前半: CS1 は境界の例で書く研究の問いを照らさない。付録へ下げる案 — 真（136 行）。
- E Major-5: 4.5（歩みの比べ）と 5.3（大きさの確かめ）を付録へ移す（約 700〜800 語） — 真の指摘だが、前の投稿先で研究者が「本文に残す」と決めた論点（Codex の既知の未決にも入れた）。
- E Minor-2: UB の枠に結果を入れると 8,000 語を超える。1,200〜1,500 語空ける必要 — 真（余り 23 語）。
- E Minor-3: 考察の書く研究への含意の順（390 行の支援の例が先・392 行の書く過程の研究が後） — 真。
- E Minor-4: 副題が何の得か・書く研究の問いかを伝えない — 真の指摘。題は判断 28 で研究者が選んだ。
- E Minor-5: 限界が 8 項・749 語で結論の 4 倍 — 真。

Codex（別枠・推奨 major。既知の未決の一覧と重なるものは数えない）:
- ① 抄録と序論が識別できなかった原因を識別済みとして書く — 真。Claude の査読者の一致 A と重なる。
- ② 予測の選択を書き手の記述と支援全般の判定に広げる（56 行 "is not the one to tailor support with"・390 行 "rests on the remainder"）— 真。一致 A・監査 1-3・1-5 と重なる。
- ③ 書く出来の限界が、植えた差の検出の限界を出来との関係の検出に流用する（406 行 "it would first need records that lower this limit"）— 真（判断 35 の (B) の文として私が書いた。別の推定対象）。監査 1-4 と同じ項。Codex だけが流用を指摘。
- ④ パネル外の書き手（6 回未満の 15 人）の共有モデルへの単位の規則が本文から確定できない（163 行 "writers outside the panel included"・536 行 "43 writers; 28 with at least six sessions"）— 真（記述の不足）。実際の規則は本文に無く、kit は記号化だけでモデルの当てはめを含まない。直すときは実験のコードで規則を確かめて S2 に書く。Codex だけ。
- ⑤ 記号化の操作の定義（休止の間の関数・複数文字の挿入と言語モデルの出力の扱い）と査読者の確認の経路 — 一部真。567 行 "All constants are fixed and published with the kit" で式は kit にあるが、匿名の査読ではリンクを伏せる（421 行）。挿入の扱いは一致 F と同じ（kit は提案と言語モデルの挿入を数えず、2 文字以上の挿入を捨てる）。
- ⑥ Hall の要約（78 行 "comparing writers through the parameters of a common set of distributions"）と考察（392 行 "The choice between per-person and common distributions that Hall made"）がずれる — 真（R3 の本文: "impose a common set of distributions on the data, and estimate how the parameters of these distributions vary between individuals"）。考察の文は私が足した。比べたのは「別々に選んだ分布」と「共通の分布の組」で、束ねた母数ではない。言い直すか消す。
- ⑦ 225 行 "Three checks reuse the stored fits" と 227 行 "the per-person AR3 fits are also refitted" — 真（MBR 版から）。冒頭の句を消す。
- ⑧ 表 1 の題が保留の記号数も中央値だと言わない — 真（141 行）。

監査役（別に書く・すべて裏取りした）:
- 1-2【重】抄録と序論で負けたモデルが「HMM 一般」に読める（"three-state" が無い）— 真。MBR の抄録と序論の主張の文は "three-state" を持っていた（mbr.tex:39・54）。組み替えで私が落とした。判断 25 で直した誤りの再発。
- 1-4 "The per-person advantage was not related to writing quality" は「関係が無かった」と読める（78 行で同じ言い方を所見に使う）— 真。
- 1-5 390 行 "A claim that writers differ in stable ways rests on the remainder" — 真（安定した差は同じ構造の得にも現れる・381・392 行）。
- 1-6 抄録 "increasingly used"・"often credited" — 真（本文の実例は Uto 2020 の 1 本）。
- 2-1「人ごとの系列モデル一般の否定ではない」が本文に無い — 真（"in general" 0 件）。MBR 版の本文（mbr.tex）にも無かった（grep 0 件）。外枠の文が本文に届いていない状態は前の投稿先から続いている。
- 2-2 結論の推奨から「平滑も他人で選ぶ」「検出の最小の差を報告」が落ちる — 真（417 行）。MBR 版の結論と同じ文。
- 2-3 経験ベイズの留保 "it is not an estimate of how much writers differ and is not used as support" が本文から消えた（判断 39 に書いていない）— 真。mbr.tex:127 の段落（多層の HMM の留保と同じ段落）にあり、私が段落ごと S4 へ移した。判断 39 の記録漏れ。
- 3-1 外枠の JoWR 版の第 2・3 段落（私が書いた）が、持ち帰り 2・3 と緊張する — 真。outline を直す。
- 3-2 序論の約束 "what the comparison can and cannot detect" と第 5 節の題が、結果（確実には検出しない）より強く読める — 真（軽）。

## 3. 直す順（案・メインの裏取りの後。研究者の承認待ち）

fatal: なし。

major（本文の中身・言い回し。計算は無し）:
1. 抄録・序論の言い切りを根拠の水準へ（A・監査 1-1・1-3・1-6・3-2）: "unrelated to the writer" → "that need not reflect stable writer differences" の類、"In two public keystroke datasets" → CoAuthor に限る、"disappeared"・"removes"・"is not a description of the writer" → "far less remained"・"leaves far smaller"・"does not show"。"often credited" を和らげる。外枠の JoWR 版の段落も直す。
2. 主張の限定を戻す（監査 1-2・R1 M3・監査 2-1）: 抄録と序論に "three-state" と "overlapping"、序論か考察に「人ごとの系列モデル一般の否定ではない」を 1 文（MBR 版の本文にも無かった）。
3. 考察 392 行（B・R2 M6・監査 1-5）: 2.5 と 4 倍の文を縮めて種の但し書きを付けるか参照だけに。多層の HMM の仮説の段は S4 へ移し本文は 1 句。"rests on the remainder" を直す。
4. 書く研究の 3 部の (1)（D）: 関連研究の先頭の段落に、書き手の安定を確かめる手続きの型と、この比べがどこに当たるかを 2〜3 文。書く研究の外の段落（81〜87 行の個人化・知識追跡・キーストローク認証）を縮めて付録 S1 へ。新しい文献を引くときは citation-ssot で登録（本文を読んでから）。
5. 書く研究の 3 部の (2)（E）: 手順を 1 か所に（考察の推奨を番号つきの手順にし、「記号の作り方に依らない」を 1 句。手順の細部は付録の冒頭へ）。
6. CoAuthor の書く条件（F）: 3.1 に提案の挿入の扱い（打鍵として数えない・kit の adapters の動作のとおり）を 1 文、限界の Panels にジャンルと提案の使い方を名指す。
7. 語と言い直し（G・J・K）: 本文の語を per-writer にそろえる（題は研究者に問う）。CS1 は "students" と呼ぶ。"burst" を "typing run (gaps below 200 ms)" に。但し書きの繰り返しを限界と抄録・結論に寄せる。用語表の本文で使わない行を付録へ。
8. 語数の空き（E Minor-2）: 上の 3〜4・7 の移しで空けた分から UB の枠の分を確保する。目安は 7,977 → 7,000 前後。

minor:
9. 書き手の分割の言い方（R3 M3）・確認の検査をまだ経ていない 1 文（R3 M4）・推奨 (2) の直後に約 1% の回収（R1 M2）。
10. 抄録の CS1 の文（H）を本文なしで読める形に。
11. 付録の表の脚注を表の注に（I）。図 1 の太字を斜体に（R3 n4）。
12. 継ぎ目（C・R3 m1・R1 M6・R1 M9・R2 M7）。
13. 書く出来の項（監査 1-4）を "We did not examine the relation to writing quality" の形に。結論に推奨の残り 2 つ（監査 2-2）を短く。
14. 経験ベイズの留保の文を本文 3.3 に戻す（監査 2-3）。判断 39 に記録する。
15. 考察の書く研究の含意の順（E Minor-3）。限界の細部を付録 S8・S10 へ（E Minor-5）。

## 4. 意図の監査役

意図にあって対象物に無い: 2-1（一般の否定ではない）・2-2（結論の推奨）・2-3（経験ベイズの留保）。
対象物にあって意図に無い（漂流）: 1-1・1-2・1-3（主）、1-4・1-5（中）、1-6・1-7（軽）。漂流の多くは外枠の JoWR 版の段落（私が書いた）をそのまま本文にしたことから出た（3-1）。

### 4b. 編集者 E
判定: 直してから回す。理由: 書く研究者に届く貢献は本物（序論の最初の 3 段落）。ただ 3 部の (1) と (2) が本文で弱く、量的方法の雑誌の版の事後の検査の並びが残る。CS1 を書き手と呼ぶことと語の負担が desk reject の文と読者の離脱の口実になる。語数の余りがほぼ無い。→ 1 の判定は major 以上。

### 4c. 本文の分量
- この round の版（54d76886）: 7,977 語（count_jowr.py）。
- 前の round: 前回なし（この series の round 1）。参考に、同じ定義で組み替え前の量的方法の雑誌の版（mbr.tex・5a677872 以降の最新）は 7,936。

## 5. 逸脱・注入の疑い
- 注入の疑い: どの役からも無し。
- 失敗した役: 無し（5 本とも 1 回で返った）。
- 機械の検査: 5 本とも secrets-filter が 0、応答の絶対パスは一覧の中だった。

## 6. 研究者に問うこと
1. 直す一覧（第 3 節の 1〜15 と、Codex の ③④⑥⑦⑧）の承認。推奨: 承認。どれも言い回し・移し・記述の不足で、凍結した結果と主張は変えない。④ は実験のコードで規則を確かめてから書く。
2. 4.5（歩みの比べ）と 5.3（大きさの確かめ）を付録へ移すか（E Major-5。前の投稿先では研究者が本文に残すと決めた）。推奨: 4.5 は付録へ（2 文の要約と図 4 の参照を本文に）、5.3 は本文に短く残す。理由: 4.5 は事後で結論に使わず、移すと約 400 語空いて UB の枠と書く研究の段落の余地になる。5.3 は「得は安定した差にも反応する」を示し、主張の限定（安定した差が無いとは言えない）の根拠なので本文に要る。
3. CS1 の置き場（E Major-3）。推奨: 本文に境界の例として短く残し、"students" と呼ぶ。理由: 抄録と表 3 が 2 つのデータを使い、CS1 は「この手続きが共有モデルを選ぶこともある」ことを示す（手続きが得を作り出すわけではない）。
4. 題（判断 28 で研究者が選んだ）。推奨: "Per-person" を "Per-writer" にそろえるだけにする（JoWR の読者の語で、本文の語もそろえる）。副題は変えない。
- 直した後は Step 5 により round 2 を回す（major のため）。費用は Opus 5 本と Codex 1 回（今回は約 20 万字の入力）。
