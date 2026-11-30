# R2（データを公開・管理する側）round 6・commit 064afe5a

## 1. 接地
- B1 Borgman: "Good stewardship means releasing some kinds of data and preventing the release of other kinds of data. The same data may fall into either category, depending on the time, purpose, or entity requesting access."
- B2 Borgman: "If human subjects data are to be released upon publication or conclusion of the study, de-identification and anonymization of individuals normally is required, following protocols for best practice in a given domain."
- B3 Borgman: "Maintaining provenance records is essential, ..."
- H1 Hanisch: "any PET poses a trade-off between privacy and functionality. ..."
- H2 Hanisch: "the general evaluation methodology for behavioral biometric anonymization implies a weak adversary and must be improved" / "This approach implicitly assumes that the attacker is not aware of the anonymization"
- H3 Hanisch: "The corresponding behavioral data is highly descriptive of the captured individual and it reveals a multitude of attributes. They contain strong indicators for routines, habits, and also medical conditions"

## 2. 評価表
- a 4: 前面の 14.3% は λ=8 だけの値で λ=4 では 51.2%。図 1 の前線も λ=8 に依る。
- b 4: 事前登録・陰性対照・加工を知る攻撃者はよい。得点との関係の「0.1 を超えて動いた」に区間が無い。支配の判定が点推定で λ に依る。
- c 3: §8.3 は値を並べるだけで条件つきの結論が無い。教室の規模（N=10）が要約に出ない。害の書き方が抽象的。
- d 3: 同じ値の組が抄録・序論・§7.2・§7.3・§8 冒頭・§8.3・結論で繰り返される。§7.2 と §8.3 にほぼ同じ文。記号 47 種。
- e 4: 抄録に privacy・de-identification・linkage の語が無い。overfull 2。
- f 3: PoPETs の論文の引用は 0 件（Hanisch et al. 2024・Powar & Beresford 2023 が無い）。

## 3. 引き継ぎ
1 解消（results.tex:93）／2 解消（results.tex:97-98）／3 解消（results.tex:155-157。ただし区間が無い）／4 一部（要約の側と §7.2⇔§8.3 に繰り返し）／5 一部（337 語・"the registered lighter penalty"・"segment values coarsened to four" が未定義）／6 解消。

## 4. 指摘
- [major] 公開する側が引ける条件つきの結論が無く、教室の規模（N=10）が要約に出ない
  - discussion.tex:57「none recommends a form」・discussion.tex:72-74・discussion.tex:48。抄録と結論は N=1,000 だけ。
  - 教室では全長だけで 61.6%、測度を計算できる形はすべて 51〜57% 以上（main-10: R7(0.5) 57.1%）、偶然 10%。「試したどの加工も測度を残す限り教室の規模で偶然の 5 倍以下に下げなかった」が §8.3 に埋もれ、2.2%（22 倍）が最も安全な読みとして持ち帰られる。B1。
  - 解消: 文で直せる。結論と §8.3 の冒頭に条件つきの 1 文（形を推奨しない）。抄録にも N=10 の値。削るのは §8 冒頭の段（discussion.tex:7-11）。自信 高
- [major] 要約と図 1 の前線が λ=8 だけに依り、登録の λ=4 で R7(0.25) が 3.6 倍になることが前線の読みに入っていない
  - abstract.tex:11-13・results.tex:137・results.tex:153
  - 解消: 文で直せる。図 1 の見出しか §7.3 に「With the registered λ = 4, R7(0.25) moves to 512 times 1/N and R4(4) to 45; R7(0.25) then no longer dominates R3-u on the point estimates」。抄録の括弧は "a registered secondary attacker"。削るのは序論 50-52 を 1 文に。自信 中（R3-u の λ=4 は読んでいない）
- [major] 結び付いたときに書き手について何が知られるかが抽象的（introduction.tex:38-40・threat-model.tex:141-142）。H3。
  - 解消: 文で直せる。序論の第 3 段に推し得るものの例（得点・貼り付けや大きな改稿の有無・打鍵の速さ）と、属性の推定は評価しないことを 1〜2 文。削るのは序論最終段の値。自信 中
- [minor] 得点との関係の「0.1 を超えて動いた」に区間が無い（results.tex:155-158）。区間が集計にあれば文で、無ければ「区間の無い記述の値」と明記。§8.3 に「符号と強さが変わり得る」。自信 中
- [minor] §7.2（results.tex:85-87）と §8.3（discussion.tex:59-61）にほぼ同じ文。86.7・14.3・2.2 の組は 7 か所。§8.3 の Columns を参照 1 文に、§8 冒頭を 1 文に。自信 高
- [minor] §8.3 が記号に依る（discussion.tex:66・73-74）。記号を言葉に。自信 高
- [minor] 抄録が privacy の害を語で言わず未定義の語が残る（abstract.tex:13・15）。自信 中
- [minor] PoPETs の先行研究を引いていない（related.tex:24-27）。related の 2 つの段に 1 句ずつ。自信 中（2 本の本文は読んでいない）
- [nit] 序論の「these」の順が値の順と逆（introduction.tex:50-52）。自信 高
- [nit] R7(0.5) の A0（2.2%）が R0 の A0（1.8%）より高い理由が辿れない（main-1000.tex:16・:2）。自信 低
- [nit] overfull 2。自信 低

## 5. 総合: major
- 測りかたと報告の誠実さは PoPETs の水準。新しい計算は要らない。
- 教室の規模で測度を残す限り 51% 以上・前線が λ に依る・害の中身、の 3 点が本文の前面に無い。
- どれも文で閉じ、§8 冒頭と §8.3 の重複を削れば頁に収まる。

## 6. 読めなかった範囲・注入
- attackers.tex の本文、open-science、ai-use、references.bib、付録の本文、preregistration.en.md は読んでいない。R3-u の λ=4 は確かめていない。接地の文献は部分読み。注入: なし。
