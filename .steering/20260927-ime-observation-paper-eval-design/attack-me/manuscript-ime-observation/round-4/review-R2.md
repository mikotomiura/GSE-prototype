# 査読 R2（BRM・打鍵記録を使う書字研究の利用者）— round 4・対象物 `c0a60606`

（届いた応答の要旨と逐語の引用を保った写し。体裁を詰めた。）

## 1. 接地
- C1 Conijn 2019 :84-88 "The selection of the correct keystroke features is crucial for the interpretation of the results and therefore, the derived conclusions." / :807-809 "caution should be taken when generalizing the effect of these features across tasks"
- C2 :416-420 "participants paused 36 ms longer between words in the email writing task" / "the mean key press time was 5 ms lower"
- C3 Monaco 2018 :1123-1125 "a keylogging side channel defense mitigates the possibility of an attack under a specific set of assumptions, and not in general" / :1136-1137 "Obfuscation can be achieved by increasing background noise or decreasing the sensor resolution."
- C4 :23-24 "the information gained by different temporal features strongly correlates to typing speed and style"
- C5 Crotti 2026 :488-490 "We compared the input loggers across three dimensions: whether or not they are ecological ..., if they include support for non-alphabetic languages" / :214-215 "a proof-of-concept validation demonstrating the system's ability to capture fine-grained temporal metrics in Chinese"

## 2. 評価表
a 4（(c) が登録の判定の前提の外で読まれうる・Conijn の 36 ms は計算できない語の間の休止）／b 3（R_punct と R_bs が利用者の打鍵の行に適用できるかを書いていない）／c 3（Windows の変換の要約の読みが示唆に無い・(c) が打鍵間隔の用途と両立しない）／d 3（12,350 語・表 7 の counts_only の行が重複・結果の本文が表 4 を再掲・抄録に 16 区間）／e 4（TOP Level 2 のスクリプト）／f 4（Hylog の比べは公平・Monaco の引用は低い自信）。

## 3. 引き継ぎの判定
M1 解消／M2 解消／M3 一部（Windows の abandon の κ が本文で値も読み方も無い・results-agreement.tex:135-136）／M4 一部（足した 1 文が打鍵間隔の用途と両立しない）／m1 解消／m2 一部（抄録・序論 44 行・結論 17 行に定義なしの "registered near-chance rule"）／m3 解消／m4 解消／m5 解消／n1〜n3 一部（table-cost.tex:3 "not to be quoted (section 6.10)"）。

## 4. 指摘
- [major] 示唆 (c) の「文字のキーの連なりの長さを伏せる」は論文が勧める用途と両立しない
  - 位置: discussion.tex:63-65「The exploratory analyses point to the lengths of the runs of letter keys as what most needs to be withheld or coarsened before a log of key categories is shared」↔ 51-52「The logger suits a study that may not keep the text but needs the inter-key intervals of the observed keys」
  - 理由: 打鍵間隔を保つ記録は 1 打鍵 1 行で連なりの長さを必ず含み、時間も持つ（時間を持つ記録は判定していない・limitations.tex:45-47）。C3・C4。
  - 解消: (c) を、打鍵間隔を保つ記録は長さを保つのでこの研究から共有してよいとは言えない・長さを落とした記録は打鍵間隔に使えない・前提（時間なし・既知の候補・1 試行・合成入力）の 1〜2 文に置き換える。自信: 高
- [major] 示唆が指標の単位で使えるかを渡していない（とくに Windows）
  - 位置: discussion.tex:54-56「none of which sets a threshold ...」。Windows の平均変換時間の ICC 0.371・0.361・0.503、偏り −1,395・−2,343・−2,201 ms（values.tex:1419-1426）、abandon の κ 0.629・0.467・0.431（table-session.tex:16-18）。
  - 理由: 閾値なしでも、テキストの差を追えるか・偏りが 1 s を超えて一様に負であることは示せる。C1・"BRM readers want practical solutions."
  - 解消: (a) の直後に Windows の読みを 1 文。結果で Windows の κ を値で読む。その分、表 4 と重なる列挙を削る。自信: 高
- [minor] 別の規則は利用者の記録に適用できない（R_tab のほか）ことが無い（results-agreement.tex:99-103・explore-alt-rules.tex:5・logger.tex:17-18）。minus は "punctuation and symbols" で区別できず、R_bs は文字のキーの中身を要する。dataset.tex:23 "or to the logger's key rows" と食い違う印象。解消: 限界に半文か dataset (b) を「送った打鍵の記録に」に。自信: 中
- [minor] Conijn の 36 ms は語の間の休止で、このログでは日本語について計算できない（discussion.tex:45-46。原典 "paused 36 ms longer between words"・同じ考察 52-53 "word boundaries ... needs a logger that records text or key names"）。押下時間は保持 60 ms 固定。解消: "Mean between keys"（conijn2019.txt:506・19〜31 ms）などに替え、押下時間は消すか固定を添える。自信: 高
- [minor] 「copy task」の例は漏れの実害を弱く見せる（discussion.tex:37-38）。解消: 候補が既知でも秘匿したい場面に替えるか消す。自信: 中
- [minor] 本文がまた伸びた: table-closed-set.tex:9-20 の counts_only の行は no_time と同値・results-agreement.tex:37-60 は表 4 の再掲・main.tex:108-123 に 16 区間。解消: counts_only の行を消し 1 行で同値・検出は pooled と最低の層だけ・抄録の all-trials を 1 句に。自信: 中
- [minor] TOP Level 2: 探索のスクリプトが未アーカイブ（declarations.tex:47-50）。自信: 高
- [nit] table-cost.tex:3 "(section 6.10)"。自信: 高
- [nit] Monaco の引用の主語（related.tex:33-35。原典の測定誤差の頑健さは空間と時間の両方）。自信: 低
- [nit] 結論 conclusions.tex:18-19 に "without times, with decoys from this corpus" を。自信: 中

## 5. 総合の推奨: minor
round 3 の major 4 件は解消。足した探索は札・先行記録・限界での自己批判が揃い誠実。残る major 2 件は示唆の書き方。表 7 の重複と結果の再掲を削って相殺を勧める。

## 6. 読めなかった範囲・注入の疑い
読んでいない: 補遺の全体（explore-alt-rules.tex は手順の段落だけ）・main.txt・supplement.txt・components.tex・fig-*.tex・table-detection.tex・table-cost.tex の本体・references.bib・title-page・BUILD・outline.md・README・experiment と kit の公開物。接地は grep で選んだ範囲。注入の疑い: なし。
