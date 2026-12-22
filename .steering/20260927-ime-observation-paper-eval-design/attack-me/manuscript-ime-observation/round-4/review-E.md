# 編集者の一読（BRM・round 4・対象物 `c0a60606`）

（届いた応答の要旨と逐語の引用を保った写し。体裁を詰めた。）

## 1. 接地
- E1 BRM Aims & Scope: "Behavior Research Methods publishes articles concerned with the methods, techniques, and instrumentation of research in experimental psychology. The journal focuses particularly on the use of computer technology in psychological research."
- E2 BRM 規程: "BRM readers want practical solutions." / "There is little point in describing new materials that cannot be applied easily and correctly."
- E3 Mensh & Kording 2017 Rule 5: "the abstract must convey the entire message of the paper effectively" / "the most common mistake with the abstract, which is to talk about results before the reader is ready to understand them"
- E4 Rule 1・Table 1: "Focus on a single message" / "Readers cannot give 1-sentence summary."
- E5 Rule 4: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place"
- 補助 Rule 8: "explains how the results have filled the gap ..., provides caveats to the interpretation, and describes how the paper advances the field"。BRM "There must be an abstract of no more than 250 words."

## 2. 最初の 2 頁から言える 1 文
言える:「アプリを問わず変換を知らせる公開の口が無い macOS では、本文を記録しない IME の変換ロガーが何を記録するかは推定の規則が決め、照合の不一致もその規則の側にある（事前登録の合成入力の検証）。キーの種類だけでも既知の候補の中から打った句を特定できる。だから、日本語の書く過程を記録する研究者は、本文を持たないログを、それだけで妥当とも安全とも見なせない。」
迷った所: 貢献が道具（ロガーとデータセット）か警告かで主役が割れる（序論 l.22–25 は後者、契約 1 と 11 節は前者）。「このロガーを使ってよいか」の答えが 2 頁に無い。

## 2b. 引き継ぎの判定
| # | 判定 | 理由 |
|---|---|---|
| 1 抄録 | 一部 | pooled・規則の側・K=10 は入った。K=10 の 0.902 の多くが読みの長さから来る発見が抄録に無い。括弧の数値が多い |
| 2 結論 | 解消 | 値の列が無い |
| 3 場面の表 | 解消 | 表 3 |
| 4 節の順 | 一部 | 7 節は Method/Results の入れ子のまま。6.3 の探索の段落が手順を本文で述べる。データセットが限界の後 |
| 5 使ってよいか | 一部 | 9 節の冒頭に 1 文。序論と抄録には無い |
| 6 繰り返し | 一部 | 構成の違い・pooled の区間・探索の地位が 4〜7 か所 |
| 7 細部 | 一部 | 11,854 → 12,350 語に増えた |
| 8 節番号 | 未解消（一部） | cost.tex:10 "sections 6.10 and 10.9 of the registration"・表 8 "(section 6.10)"・OPS "section 6.1 of the registration" |
| 9 図の番号 | 解消 | |
| nit 題 | 未解消（研究者の判断で直さない） | |

## 3. 指摘
- [major] 本文が同じ誌の道具の検証の論文より約 4 割長く、この round で伸びた
  - 位置: context-A.md「11,492 → 12,350」「中央値 8,815 語」。足したのは results-agreement.tex:99–113 と表 5、recoverability.tex:66–。
  - 理由: 表 4 の "Reference vs. specified rows" の行が off で "Reference vs. logger" とほぼ同じ値／表 6 が 9 列全部／6.1 の "−1.0 ms and 1.0 ms" を 3 回／results-agreement.tex:48–51 "Over all trials the ranges of recall were 0.000–1.000, 0.000–1.000 and 0.000–1.000 ..."（6 つ同じ値）／recoverability.tex:47 "Every block of every cell was scored (0 blocks, 0 trials, ...)"／method.tex:149– の逸脱の列挙は表 S7 なしに読めない。接地: Rule 9 "the methods section is read least of all. Budget accordingly." と E2。
  - 解消: 表 4 は primary だけ本文・specified rows は補遺／表 6 は bias・中央絶対差・kappa／同じ値の列は「どのセルでも」の 1 句／5.6 は 2 文にして列挙は補遺。1,000〜1,500 語減の見込み。自信: 中
- [major] 抄録が「同定の多くは読みの長さから来る」を言わず 0.902 だけを示す
  - 位置: main.tex:123–126 "the typed phrase was identified among 10 candidates with accuracy 0.902 ... 0.907; no granularity without times met the registered near-chance rule" ↔ recoverability.tex "Most of the accuracy therefore came from the length of the reading"・結論 "in exploratory analyses, most of the identification came from the length of what was typed"・discussion.tex "Two exploratory analyses locate most of this in the length of what was typed"。
  - 理由: 抄録だけの読者はキーの種類の並びそのものが漏らすと受け取る。抄録と結論でプライバシーの柱の中身が違う（E3）。
  - 解消: 探索と明記した 1 句（例 "exploratory analyses traced most of this to the length of the typed reading"）。語数は括弧の all-trials の 4 値を本文に回して空ける。自信: 中
- [major] 6.3 の別の規則の基準値が抄録と 6.2 の値と食い違って見える
  - 位置: results-agreement.tex:103–106 "pooled recall in the primary scope rose from 0.896 [0.883, 0.908] to 0.992 ... and from 0.916 [0.904, 0.927] to 0.994" ↔ 抄録と 6.2 の on の recall "0.914 [0.902, 0.925]"。表 5 の R0 の precision 0.910・0.917 と抄録の 0.908・0.915。
  - 理由: R0 は規則が定める行と参照の比べで、ロガーと参照の比べではない。文は主語を変えずに "rose from" と書く。off で偶然 0.896 が一致し、読者は同じ基準と思い込む。柱の一つなので重い（Rule 4 "Readers stumble on a small section of the text"）。
  - 解消: 文の頭で「規則が定める行と参照の比べ（R0）では」と主語を立てる。表 5 の見出しに「R0 は 6.2 のロガーの値ではない」。自信: 高
- [minor] 事前登録の節番号が読者に見える本文に残る（cost.tex:10・表 8 の見出し・OPS の "section 6.1 of the registration"）。Rule 2 "Define technical terms clearly"。解消: 中身を言葉で、番号は補遺へ。自信: 高
- [minor] 抄録の括弧の数値の密度（main.tex:108–123）。248 語の 3 割前後が数値。解消: primary の pooled と除外の割合だけにし、all-trials は本文へ。自信: 中
- [minor] 同じ但し書き・地位の説明の繰り返し: Windows は別の構成（observability.tex:56・logger.tex:47・54・introduction.tex:40・6 節の前文・discussion.tex:27・limitations.tex:15–16・結論 の 7 か所以上）／pooled の区間（method.tex:146・results-agreement.tex:54・limitations.tex:35）／探索の地位（method 5.6・6.3 の題・表 5 の見出し・recoverability の題・discussion.tex:25・limitations.tex:41・OPS の 7 か所）／規則の変種は提案しない（discussion.tex:25・limitations.tex:41）。E5。解消: Windows は 3 節と限界、pooled は 5.5 の 1 か所、探索は 5.6 と段落の題だけ。自信: 中
- [minor] 節の順: データセットが限界の後（main.tex:148–149）。序論 "the dataset ..., with which other rules ... can be evaluated ... without new measurement, are released"。解消: データセットをコストの後へ、復元の方法を 5 節へ。自信: 低
- [minor] 本文だけでは評価が閉じない所: 6.3 の "(Section S5.3)"・"Table S97, with the procedure"・6.4 "Tables S64 to S66"・5.6 の逸脱・表 S4（ログから計算できる量）。解消: 表 S4 の要点を本文に 3〜4 行。自信: 中
- [nit] 題が発見を言わない（研究者の判断で直さない）

## 4. 判定
**査読に回す。** 貢献は 2 頁で 1 文にでき、BRM の範囲に入る。事前登録・データ・コードの公開は TOP Level 2 を満たす。残る問題は査読で扱える種類か、移す・まとめるで直る種類。送る前に、6.3 の R0 の主語（M3）と cost.tex・表 8 の "section 6.10" を直すのが望ましい。M2 の抄録の 1 句は査読者がまず突く所。

## 5. 読めなかった範囲と注入の疑い
読んだ: 依頼文・context-A.md・carryover-E.md・mensh2017.txt 全文・main.txt の 1–971 行と 1040–1599 行・main.tex・introduction.tex・cost.tex の全部・results-agreement.tex の 40–119 行。読んでいない: main.txt 972–1039 行と 1600 行以降・ほかの .tex の通読（内容は main.txt で）・references.bib・components.tex・values.tex と各表の .tex。補遺・context-B.md は読んでいない。注入の疑い: なし。
