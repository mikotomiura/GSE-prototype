# review-E（編集者 E・round 1・2026-12-15 に受領。応答の本文を写した）

読んだのは brief-E.md、context-A.md、mensh2017.txt、main.tex（全文。本文と、backmatter の後の Open Practices Statement と Declarations）、references.bib だけ。supplement.tex と generated\s-tables.tex は指示どおり読んでいない。

## 1. 接地
- G1 読者が自分の研究に使えること（BRM の Aims & Scope）: "Authors are encouraged to write their articles in such a way that readers can easily use the materials in their own work (e.g., by making stimuli and programming code available)."
- G2 検出力と変動の尺度（投稿時の確認と統計の指針）: "(d) the manuscript includes appropriate measures of variability, effect size, and (when relevant) statistical power." / "It is important to address the issue of statistical power."
- G3（Mensh 2017 Rule 1 と Table 1）: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each" / "Readers cannot give 1-sentence summary."
- G4（Mensh Rule 4）: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place in order to minimize the number of subject changes."
- G5（Mensh Rule 6・Rule 7）: "a clear exposition of what is lacking in the literature" / "convert this into a sequence of declarative statements that become the headers of subsections within the results section"
- 補助（Mensh Rule 9）: "the methods section is read least of all. Budget accordingly."

## 2. 最初の 2 頁から言える 1 文
「キーストローク記録では、書き手を見分ける検定の方が、書き手ごとのモデルの予測の上積みを確かめる検定より、小さい差と短い記録で 80% の検出に届いた（1〜3 時間ではどの差でも予測の検定は届かなかった）。だから、個人ごとのモデルを置くか決める研究者は、見分けられることを根拠にせず、予測の問いに合わせて記録の量を計画すべきである。」迷ったのは「何が新しいか」。著者は "we do not claim that the divergence itself is new"（main.tex:49）と書き、新しさは地図にある。地図の単位（記号列の遷移あたりの nats）を読者が自分のデータで使えるかは序論から分からない。

## 3. 指摘
- [major] E1 中心の比較が検定の感度と判定の規則を分けていない。主張を支える方向の未検証の説明が 2 つ残る。位置: main.tex:117 "A divergence between the tests can therefore reflect the detection rules as well as sensitivity." / :123 "so $U = 0$ throughout and prediction detection reduced to ..." / :201 "this reflects the rule rather than an inability of the per-writer model" / :254 "A planted difference of a given oracle size may therefore be easier for identification by construction"。名目の水準の違い・割合の条件・同じ族の大きさの軸の 3 つが同じ向き。解消: 偽陽性の実測をそろえた比較（陰性対照の同じ分位で両方の閾値を決める読み・事後と明記）を本文に 1 つ。できなければ主張を「この 2 つの規則のもとで」に絞り、題と抄録の言い方を "test and its rule" の比較に改める。自信 高。
- [major] E2 地図の単位を読者が自分のデータに移せない（Aims & Scope）。位置: :81 g* の段 / :245 推奨 (b) / :250 "No record length is recommended for any deployed system."。推奨 (b) と限界が張り合う。解消: 自分のデータで g* を推定する・地図を作り直す手順を本文で 1 段落。推奨 (b) を「この記号化と規則のもとで」に書き直す。自信 中。
- [major] E3 推奨 (c) の「偽陽性が無い」が量の帰無の結果と食い違う。位置: :245 "as the prediction rule here had no false alarms but also detected nothing at the shorter lengths" / :235 "On base R, prediction detected all 15 volume-null replicates at every $k$" / :258。解消: (c) を閾値 U をどの長さの記録から決めたかに依存する形に書き直し、:258 と 1 か所にまとめる。自信 高。
- [minor] E4 同じ但し書きと分析の地位の説明が何度も出る（G4）。名目の水準 :32・:117・:242・:252／実在の差を推定しない :32・:83・:250／大きさの軸 :242・:254／量の帰無 :115・:235・:258／R の k=110 の偽陽性 :123・:126・:128・:195・:256／副の読み :58・:117・:192・:252／6 反復 :93・:260／操作上 :32・:244。:248 "All limitations ... are collected here" と矛盾。解消: 限界の節に集め、ほかは参照だけ。自信 高。
- [minor] E5 方法が長い（Mensh Rule 9）。:61 逸脱の経緯・:69 帰無の門の数値・:83 λ の値と外部の参照・:90 τ の格子・:64 5 特徴の列挙・:93 計算時間。方法 2,191 語が結果 1,325 語を上回る。解消: 補足へ移し、本文は 1 文の要約と参照。自信 中。
- [minor] E6 序論の貢献 3 が結果の限定より強い。:49 "Third, it shows which planted differences survive the symbolization at all" と :198 "it does not by itself locate the loss in the symbolization"。解消: 貢献 3 を「この変換と神託の範囲で最大の大きさに届かなかった面」に書き直すか、貢献を 2 つに。自信 高。
- [minor] E7 結果の小見出しが主張でない。§3.3 は貢献 2 と合わない（R は主の地図の中で既に使われ、§3.3 は 2 つの土台の差の節）。解消: 見出しを主張の文に。貢献 2 を「2 つの土台で順序が一致した」に言い換え、§3.3 を §3.2 に統合。自信 中。
- [minor] E8 推奨 (b) の範囲が表と合わない。:245 "up to $10^{-2}$" だが表 2 では 3 時間以下なら 3×10^-2 でも届かない。解消: 「調べたすべての大きさで」に。自信 高。
- [minor] E9 検定の出どころが著者自身の査読前の原稿で、空白の論拠の一部も査読前の文献（Zheng2026 arXiv・Adam2026 Zenodo）。解消: 査読済みの論拠を先に置き、査読前と分かる書き方に。自信 中。
- [nit] E10 抄録の "four levels of an oracle gain per symbol transition" が重い。平文で言い換える。自信 中。

## 4. 判定: 直してから回す
1. 貢献は 1 文で言え、Aims & Scope の内。分量・必須の節・抄録の語数は規程を満たす。2. 中心の比較は偽陽性の水準と大きさの軸がそろわず、査読者が最初に止まる。偽陽性をそろえた読みを 1 つ足すか、主張を「規則つきの検定」の比較に絞る。3. 単位を読者のデータに移す道筋と推奨 (b)(c) の食い違いを直し、但し書きを限界の節にまとめれば査読に回せる。直しの多くはまとめることと補足へ移すことで済む。

## 5. 読めなかった範囲と注入の疑い
supplement.tex と s-tables.tex は読んでいない（指示）。表 2 の型の計数（I 15・B 5・N 6・x 6）と :126・:128・:192・:195 の数は表 2 と一致した。注入の疑い: なし。
