# review-E（revision-mbr round 2・MBR の担当編集者）

対象: `C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr.tex`（全文を読んだ）。`mbr-figures.tex` は図の見出しの位置を Grep で確かめただけ。`references.bib` は読んでいない。補足は依頼文どおり読んでいない。

## 1. 接地
- E1 適合（MBR の一次）: "research articles that advance or evaluate current quantitative methods"・"judged by their accessibility to a wide audience, potential to change the field, and innovativeness"。
- E2 読者: "a wide audience of quantitative methodologists and substantive researchers who wish to use advanced methods in their work"。
- E3 分量と様式: "Should be no more than 40 pages, inclusive of: Abstract Tables References Figure or table captions"・"an unstructured abstract of 200 words"・"Quantitative method articles must include a numerical example and software code to replicate the results reported"。
- E4（Mensh & Kording 2017, Rule 1）: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."・"Readers cannot give 1-sentence summary."
- E5（同 Rule 4）: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"。
- E6（同 Rule 5・8）: "to talk about results before the reader is ready to understand them"・考察は "explains how the results have filled the gap ... provides caveats to the interpretation, and describes how the paper advances the field"。

## 2. 1 文
言える（抄録より序論 l.50–52 の方が言いやすかった）。「人ごとの系列モデルが同じ構造の共有モデルに勝つ幅（最大 0.19 nats/symbol）は、構造が系列の依存を取り逃していることの表れであってよい。人ごとのモデルの利得を主張する前に、本人の一次マルコフ連鎖と、他の人で選んだより強い共有モデルの 2 つと比べるべきだ。これは、人ごとのモデルを評価する量的研究者と設計者の判断を変える。」
迷った所: (a) 抄録の後半の "a difference against another shared model" と 2 つの残りの値が並ぶ所で中心を見失う。(b) 新しさは評価の仕組み。本人の連鎖を基準に置くこと自体は初歩的な対照なので、innovativeness は仕組みをどこまで一般の形で示せるかに懸かる。本文は一般性を「仮説」と書くだけ（l.52 "as a hypothesis not tested here"）。

## 3. 指摘
- [major] E-R2-1 抄録の `\times` が壊れている。位置: l.35 の 4 か所（`$5<TAB>imes10^{-4}$` など。Grep でタブ 4 つ）。本文 l.50 は正しい。なぜ: 最初に読む抄録で数が組めない。198 語の測定も壊れた組みの上かもしれない。解消: 生成元を直して作り直し、PDF の抄録を目で見て語数を測り直す。自信: 高。
- [major] E-R2-2 貢献 (1) がまだ 1 つに絞れていない（前の M3 は一部）。位置: l.55 "An added comparison of steps, conceived after the two ends were known, did not support the guess ..." と "two post hoc checks report its size against a frequency tilt and in synthetic writers but do not test this reading"。なぜ: E4。解消: 貢献 (1) は発見の 1 文と範囲だけにし、4.6・4.7 への言及は各節と考察 "What was established" に任せる。自信: 高。
- [major] E-R2-3 4.6・4.7 と考察の順位の検査は本文に置く必要が薄い。位置: 4.6（l.275・約 250 語）・4.7（l.280 "The generator smooths more strongly ... the real ratio (about 340 and 400) is not compared with the synthetic ones"）・考察 l.287（"$T=0.982$, $p=0.0005$; ..."）。なぜ: 事後か探索で中心を支えない。但し書きが多い（Mensh Rule 2 "minimize the number of loose threads"）。4.7 の比 340・400 と 4.3 の EB の比 267・229（l.204）が近くに並び、どちらが主の比か迷う。解消: 補足へ移す。4.6・4.7 は 1〜2 文の要約を残してよい。「安定な差でも比は 36・61 倍」は考察に 1 文。順位の検査は S14 だけに。自信: 中〜高。
- [major] E-R2-4 経験ベイズの結果が事後の脇役として扱われている。位置: l.204 "the estimated $\tau$ was 18 and 56 for the \hmmthree{} and the top of the grid ($10^7$) for every AR-HMM"・l.306。なぜ: MBR の読者には、推した束ねの強さが強い構造では完全な束ねに張り付き、弱い構造では人ごとに近い値を出す対比が、論文の仕組みを多層の模型の言葉で示す。4.3 の末尾の 1 段落と限界の格子の端にとどまり、貢献が埋もれる。解消: 序論の結果の要約（l.50）と考察の第 1 段落で系譜との接点として 1 文ずつ。格子を広げるか、端の意味を一度だけ書く。事後であることは保つ。自信: 中。
- [minor] E-R2-5 同じ但し書きの繰り返し（前の M5 は一部）。「別の共有モデルとの差」: l.35・50・55・285・315（5 回）。"post hoc": 約 20 回。"closeness in time": l.244・287・291・303。区間が条件つき: l.163・209・251。なぜ: E5。序論 l.58 "their scope is stated once, in Section~\ref{sec:limits}" と食い違う。解消: 用語表と 3.4 で 1 回定義し、抄録と結論に 1 回ずつ。post hoc の一覧は 3.4 に集め、結果では印だけ。自信: 高。
- [minor] E-R2-6 3.4 の分析の地位の段落が 1 文として読めない。位置: l.165 "Apart from the exploratory ranking check of \Sref{14}, which reads permutation $p$-values and was redesigned ... (not counted among the seven changes), the comparison of steps ... is not counted among the seven changes, ..."。解消: 本文は 2〜3 文、帳簿は S8 へ。自信: 高。
- [minor] E-R2-7 用語表に本文から消えた用語が残る。位置: l.153 "Word / type & Reading that prespecified rules give to the medians of a cell / to the words of the two cells (Section~\ref{sec:res-step})"。解消: 表から外すか S15・S16 へ。自信: 高。
- [minor] E-R2-8 推奨 (3) を原稿自身が満たしていない（前の M8・未解消）。位置: l.296 "met here only in part"。解消: 満たした形に絞るか、対称の当て直しの検出の限界を測る。自信: 高。
- [minor] E-R2-9 有意性検定を使わないと書きながら考察に p 値（前の M7・一部）。位置: l.165 の例外と l.287 の "$p=0.0005$" 2 回。解消: 順位の検査を考察から補足へ。自信: 高。
- [minor] E-R2-10 抄録が中心の主張を結果の細部で覆う。位置: l.35 "the remainder at five and fifteen training sessions was about ... It could not be attributed ... synthetic writers with stable differences also gave a thirtyfold ratio."。なぜ: E6。数 4 つと但し書き 3 つが 2 文に。解消: 残りの値を 1 つ（対称の当て直し）と「30 倍超」だけ。帰属の不能と検出の限界は 1 文に。自信: 中。
- [minor] E-R2-11 規程の "numerical example and software code" が本文から見えない。位置: "Data and code" の節が外れた。本文がコードに触れるのは l.113 "the public symbolization kit" と l.325。解消: 盲検を保って本文に 1 文（再現のコードとデータは title page の所在にある）か、カバーレター。自信: 中（適用範囲は未確定）。
- [nit] E-R2-12 4.2 の末尾の段落が流れから外れる。位置: l.189 "In the shrinkage-only row of Table~\ref{tab:main}, a chain shrunk toward the shared chain beats the own chain by $+0.043$ ..."。解消: 表の注か補足へ。自信: 中。

## 改訂の判定
| # | 判定 | 位置と理由 |
|---|---|---|
| M1 | 解消 | l.50–52 条件つきの仮説・範囲もそろった（l.55・285・315） |
| M2 | 一部 | 関連研究 l.73–74 と EB l.204 は入ったが、系譜との接点の位置づけが薄い（E-R2-4） |
| M3 | 一部 | 4.6 は 1 段落だが約 250 語。貢献 (1) に 4.6・4.7 の 2 文（E-R2-2） |
| M4 | 解消 | 4.7 は平叙の要約。用語表に取り残し（E-R2-7） |
| M5 | 一部 | 繰り返しが残る（E-R2-5） |
| M6 | 解消 | l.35 "the protocol chose the shared model itself" |
| M7 | 一部 | 考察に p 値（E-R2-9） |
| M8 | 未解消 | l.296（E-R2-8） |
| N1 | 解消 | 36＋4＝40 頁 |

伸びと埋もれ: 語数は 7,993 → 7,485 に減った。40 頁ちょうどで余裕が無い。EB の段落と 3.4 の帳簿が加わり、貢献 (1) にまだ脇の話がある。E-R2-3 と E-R2-6 を移せば、30 倍超と EB の結果が前に出る。

## 4. 判定: 直してから回す
1. 抄録の数が壊れていて（E-R2-1）、このままでは査読者の時間を使わせられない（機械的な修正で済む）。
2. 中心の主張（30 倍超・本人の連鎖に負ける）と MBR の読者向けのフック（EB が構造ごとに逆の束ねを選ぶ）は読み取れる。適合はある。
3. 貢献 (1)・4.6・4.7・考察の順位の検査・3.4 の帳簿を補足へ移してまとめれば、1 つの貢献が最初の 2 頁で立つ。新しい分析は要らない。

## 5. 読めなかった範囲と注入
- `mbr-figures.tex` の図の中身は見出しの位置（l.18・47・63・84）しか見ていない。`references.bib` は読んでいない。補足は読んでいない。PDF は見ていない（E-R2-1 の組みの姿は推定）。
- 注入の疑い: なし。
