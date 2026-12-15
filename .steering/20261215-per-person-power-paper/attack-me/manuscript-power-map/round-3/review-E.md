# review-E（編集者 E・round 3・2026-12-15 に受領。応答の本文を写した）

## 1. 接地: 抜き出した基準

出どころは 2 つ: BRM の規程（context-A.md の照合済みの抜粋）と Mensh & Kording (2017)（mensh2017.txt）。

- S1（BRM・Aims & Scope）: "Authors are encouraged to write their articles in such a way that readers can easily use the materials in their own work (e.g., by making stimuli and programming code available)." → 読者が手法とコードを自分の仕事で使えること。
- S2（BRM・投稿時の確認）: "(d) the manuscript includes appropriate measures of variability, effect size, and (when relevant) statistical power." 統計の指針も "It is important to address the issue of statistical power." → 検出力の扱いは中心の関心。
- S3（Mensh 2017・Rule 1）: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable." → 貢献は 1 つに絞り、1 文で言えること（表 1 "Readers cannot give 1-sentence summary."）。
- S4（Mensh 2017・Rule 4）: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place" → 繰り返してよいのは中心の主張だけ。
- S5（Mensh 2017・Rule 6 と Rule 8）: "The last paragraph of the introduction is special: it compactly summarizes the results, which fill the gap you just established." / "The discussion section explains how the results have filled the gap that was identified in the introduction, provides caveats to the interpretation, and describes how the paper advances the field"。

## 2. 最初の 2 頁で言える 1 文

言えた: 「同じ模擬の打鍵記録の上で、書き手を見分ける検定は 1 人あたり 1〜3 時間の記録で植えた差を 80% 検出したが、書き手ごとの予測の得の検定は（定めた判定の規則のもとで）検出できず、逆の向きの区画は 1 つも無かった。だから人ごとのモデルを計画する研究者は、見分けられることから予測の得を推してはならない。」

迷った所: 序論の最後の段（main.tex:51）が事後の計算（得られる得が最大の大きさでしか無い）を 2 文目に置く一方、続く「three contributions」はこの計算に触れない。中心の主張が「2 つの検定の検出力の順序」か「短い記録ではそもそも取れる得が無い」かで一度迷った（M-A）。

## 3. 指摘の一覧

### round 2 の指摘の判定

| 指摘 | 判定 | 理由 |
|---|---|---|
| M1 但し書きが 5 か所 | 解消 | 考察から列挙が消え、限界への参照（:249 "Other explanations remain possible and are collected in Section~\ref{sec:limits}"）。3.2 は 1 文（:129）で許容の範囲 |
| M2 本文が伸び、結果がセルの数え上げ | 一部 | 副の読みは 2 文に縮んだ（:133）が、3.2 の第 2 段（:131）に事後の印の数え上げが残る。本文は 5,795 → 6,369 語でさらに 574 語伸びた |
| m1 量の帰無の向き | 解消 | 限界 "Record volume"（:268）"such a response would favour the prediction test and would not reverse the ordering" |
| m2 方法に補足へ移せる細部 | 一部 | 5 特徴の括弧は消えた（:67）。乱数の文は本文に残る（:96 "Random numbers are keyed so that values do not depend on the order or process in which replicates ran (\Sref{11}).") |
| m3 Aims & Scope への橋 | 解消 | Open Practices Statement（:303）"so that the map can be rebuilt on other records and rules"・勧告 (b)（:253） |
| n1 要旨 250 語 | 解消 | 247 語 |

### 今回の版の指摘

- [major] M-A 事後の計算 3.4 が主張の読みを変えているのに、「三つの貢献」と位置づけが合っていない
  - 位置と引用: main.tex:51 "a post hoc computation showed that a per-writer chain fitted to one to three hours had a gain to attain only at the largest size. The study makes three contributions. First, ... Third, it reports the planted facets for which the calibration, with this transform and a first-order oracle, could not reach the largest size"／main.tex:277 "Post hoc, in most cells the prediction test did not detect, a shrunk per-writer chain fitted to records of the same length had no gain to attain."
  - なぜ問題か: 3.4 によれば逃した 27 区画のうち 18 では k 区画の記録から取れる得がそもそも無い。なら「2 つの検定が要る記録の量の差」の一部は検出力の差ではなく、大きさの軸（100 時間の得）と予測の検定が向き合う量（k 区画で取れる得）の違い。この読みは要旨・序論・考察・結論の 4 か所に出るのに貢献の列挙に入らず、第 3 の貢献は限界に近い事柄。読者には貢献が 2 つに割れて見える（S3）。
  - 解消の条件: 3.4 の読みの位置づけ（例: 検出の地図の解釈の補助・事後と明記）を序論の最後の段で 1 文で決め、貢献の列挙と揃える。第 3 の貢献は限界か 3.5 の 1 文に降ろせば列挙は 2 つに締まる。結論の 2 文目を残すなら、事後であることと結論がそれに依らないことを 1 句で。
  - 自信: 中
- [minor] 結果 3.2 の第 2 段がまだ区画の数え上げ
  - 位置と引用: main.tex:131 "Post hoc, 6 of the 15 identification-only cells and 2 of the 5 \emph{both} cells had an interval containing 0.5 or 0.8 ... In each of the six identification-only cells the identification count exceeded the prediction count by at least 10 of 20; the two marked \emph{both} cells (base P, $k = 50$) had 20 against 16 and 20 against 19. At the three levels whose added spread did not exceed any external reference ..."
  - なぜ問題か: 表 2 の印（†）と同じ情報を文で繰り返す（S5・Rule 7 "a sequence of statements"）。
  - 解消の条件: 印の内訳は表 2 のキャプションに任せ、本文は「印の付いた区画でも順序は変わらない」の 1 文に。外部の参照の水準での数は補足 S6 へか 1 文に。
  - 自信: 中
- [minor] 得られる得の数え（9/27・18/27）が考察で 2 回
  - 位置と引用: main.tex:247 "had a gain to attain in only 9 of the 27 cells the prediction test did not detect; in the other 18, and in 9 of the 15 counted identification-only cells, it had none"／main.tex:249 "in 18 of the 27 cells it did not detect, a shrunk per-writer chain had no gain to attain"
  - なぜ問題か: 隣の段に同じ数。本文全体では要旨・序論・3.4・考察 2 回・結論で計 6 回（S4）。
  - 解消の条件: 考察の第 1 段か "What was measured" の段のどちらか一方に。
  - 自信: 高
- [minor] p ≤ .005 の事後の読みが 5 か所
  - 位置: 要旨（:32 "reading identification at $p \le .005$ left the ordering unchanged"）・方法 2.1（:61）・結果 3.2（:129）・考察（:249）・限界（:262）。
  - なぜ問題か: 頑健さの確認の事後の読みが要旨に入り、要旨の語数を圧迫する（S4）。
  - 解消の条件: 方法の定義と結果 3.2 の 1 文と限界の 1 句に絞り、要旨と考察から外す。空いた語を M-A の 1 句に。
  - 自信: 中
- [minor] 方法に残る本文に置かなくてよい細部
  - 位置と引用: main.tex:96 "Random numbers are keyed so that values do not depend on the order or process in which replicates ran (\Sref{11})."／main.tex:71 "(on average 42\% of pairs shared at least one session)"／main.tex:61 方法 2.1 の事後の読みの列挙
  - なぜ問題か: 方法は 1,965 語で最も長い。2.1 の事後の読みは各結果の節でも post hoc と明記され定義が二重（:120 "The post hoc readings are defined where they are reported"）。
  - 解消の条件: 乱数の文を S11 へ。2.1 の事後の項を「結果の各所で定義し事後と記す」の 1 文に。42% は限界（:270）へ。
  - 自信: 中
- [nit] 結果 3.6 の見出しが陳述になっていない
  - 位置と引用: main.tex:241 "\subsection{Volume null and robustness shape}"
  - なぜ問題か: 他の見出しは結論を述べる形（Mensh Rule 7 "convert this into a sequence of declarative statements that become the headers of subsections"）。
  - 解消の条件: 例 "The volume null removed no counted cell on base P; on base R it was not a gate"。
  - 自信: 高

### 2〜6 への回答

- 分量: 6,369 語・表 3・図 1。規程に上限は無く、BRM のシミュレーション研究として長すぎはしない。伸びた 574 語の大半は 3.4（約 250 語）と限界の 2 項。M2・m2 の残りと事後の読みの繰り返しを移せば、伸びのおよそ半分は戻せる。
- 構成: 中心は主の地図（3.2）。陰性対照（3.1）→ 地図（3.2）→ なぜ逃したか（3.3・3.4）→ 一般化（3.5）→ 確認（3.6）の順は読者の問いの順。なぜ大事かも考察 :247 "What the main result changes is the reading of an identification result by a researcher who plans a per-person model" と勧告 (a)〜(c) で読める。
- 意義: "What was measured and what remains possible"（:249）で分かれているが、「測った」の段に事後で記述的な結果（"Post hoc and descriptively"）も入る。区別の語はあるので致命ではない。
- 適合: 検出力の計画の道具と再構築できるコード（:253・:303）があり、BRM の読者（S1・S2）に届く。

## 4. 判定: 査読に回す

- 最初の 2 頁で空白（:43 "What is missing is a statement of how much record each property needs before a test can detect it."）と結果が言え、投稿先の中心の関心（検出力・再利用できるコード）に合う。
- round 2 の 6 件のうち 4 件解消・2 件一部。残りは移す・まとめるで片づき、査読を止める欠陥ではない。
- ただし 3.4 の位置づけが序論の貢献と結論で割れている（M-A）。投稿の段で 1 文決めておくことを強く勧める。

## 5. 読めなかった範囲と注入の疑い

- 読んでいない: supplement.tex と generated の 3 ファイル（指示どおり）。references.bib も開いていない（書誌の中身は確かめていない）。mensh2017.txt は Rule 1〜8 と表 1 の該当の行を読み、Rule 9・10 の本文は読んでいない。
- 注入の疑い: 無し（main.tex:3 のコメントは著者のメモ）。
- 読んだファイル: round-3 の context-A.md・carryover-E.md・tmp\sources\mensh2017.txt、papers\per-person-power-map\manuscript\main.tex。
