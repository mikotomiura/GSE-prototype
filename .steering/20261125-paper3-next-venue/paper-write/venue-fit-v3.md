# 投稿先の適合 v3（論文 3・MBR の desk reject の後・paper-write Step 0）

作成: 2026-12-23（G-GEAR）。きっかけは判断 30（MBR の desk reject・"not well suited to the MBR readership" ・ "a better outlet to consider may be a more specialized journal"）。研究者の指示は「一回具体的に調べて、かつ本当にそことの整合などが合うかなどを厳密にジャッジして」。
対象の版: MBR に出した版（`mbr.tex`・本文 43 頁（二重の行間）・補足 27 頁・図 4）。数値と主張は変えない。
規程は原文から逐語で取る。WebFetch の要約・第三者の転写は「未照合」。保存した原文は scratchpad の `venue4/`（repo の外・消えうる）。
手本と引き継ぎ: v2（`venue-fit-v2.md`）の第 0 節（目的）・第 1 節（条件）・第 3 節（1 次の篩い）・第 5.1 節（基準 C の式と数）。v2 の判定は消さない。

## 0. v2 から何が変わったか

- v2 の推奨（MBR）は、v2 の基準 B（読者）を「方法論の一般の読者が読むか」で当てていた。MBR の編集長は、範囲と読者が合わないこと、より専門の誌が合うことを理由に査読へ回さなかった。v2 の B は「読者の一部がこの問いを読む」ことは示したが、「誌の範囲がこの論文の主題を自分のものとして名指すか」は見ていなかった。
- 同じ形の外れを繰り返さないため、v3 では誌の範囲の文が論文の主題を名指すかを、独立した基準（B1）として当てる。
- 「主題」は論文を 1 段ずつ分けて書いておく（第 1 節）。当てる前に固定する。

## 1. 論文の主題（当てる前に固定・2026-12-23）

- 持ち帰りの 1 文（v2 第 0 節と同じ）: 行動の記録の本人ごとの系列モデルで、同じ構造の共有モデルに勝つ得の大半は比べの弱さから来ており、他の人で選んだ強い共有モデルの前では大きく縮み、本人の 1 次マルコフ連鎖にはすべての書き手で負ける。本人ごとのモデルの得を言う前に、この 2 つと比べる。
- 主題の 4 つの面（誌の範囲の文と照らす単位）:
  - T1 データ: 打鍵の記録（書く過程の記録・共同執筆の記録・プログラミングの記録）。公開データ 2 つ。
  - T2 手法: 行動の系列の確率モデル（HMM・マルコフ連鎖）。新しい手法は無い。
  - T3 問い: 本人ごと（個人化・idiographic）と共有（pooled・nomothetic）のモデルの比べ方・評価の作法。
  - T4 貢献の種類: 既存の手法の比べ方の点検（reality check）と、注意を促す否定寄りの知見。事後を含む探索。
- 読者（v2 第 0 節）: 行動の記録から本人ごとのモデルを作り、共有モデルとの比べで個人化を報告する研究者と、その査読者。

## 2. 条件（研究者の決まり）

- 登壇なし・著者の費用ゼロ（APC・投稿料・頁料が 0）。購読の枠で 0 の誌と、ダイヤモンド OA の誌は候補。APC のある OA は選ばない。有料の DB・有料の本文は使わない。
- これまで: UMUAI（11-25・"lack sufficient depth"）・MBR（12-23・範囲と読者）で査読に回らなかった。この 2 誌は外す。
- 同じ研究者の他の論文の投稿先（基準 G）: IME の論文＝BRM（審査中）・段 1 の論文＝BRM（12-19 投稿・BR-Org-26-1787）・照合の論文＝JEDM・P321＝JSS。

## 3. 母集団

v2 の 1 次を通った 15 誌から MBR を外した 14 誌と、v2 で未照合だった誌のうち主題（T1〜T3）に近い誌と、「専門の誌」の側から新しく足す誌。足す誌は当てる前にここに書く。

- (v2 の通過) TMLR・Machine Learning・DMLR・JAIR・Statistics and Computing・Journal of Data Science・ADAC・BRM・Psychological Methods・BJMSP・Meta-Psychology・Journal of Behavioral Data Science・JEDM・Journal of Writing Research。
- (v2 で未照合・主題に近い) Computers in Human Behavior・Journal of Writing Analytics・IEEE Transactions on Learning Technologies・IEEE Transactions on Affective Computing・IEEE Transactions on Biometrics, Behavior, and Identity Science・Interacting with Computers・Behaviour & Information Technology・Pervasive and Mobile Computing・Computers & Security・Journal of Educational and Behavioral Statistics。
- (新しく足す・専門の誌の側・2026-12-23 にメインが挙げた) 書く過程: Written Communication・Reading and Writing（v2 では範囲で外した。T1 の面で当て直す）。過程データと測定: Journal of Educational Measurement・Large-scale Assessments in Education・Behaviormetrika。行動の記録と学習: Journal of Learning Analytics（v2 では範囲で外した。T1〜T3 の面で当て直す）。人とコンピュータ: International Journal of Human-Computer Interaction・International Journal of Human-Computer Studies（v2 では範囲で外した。当て直す）。方法論の一般の誌の参考: Methodology（PsychOpen）。

## 4. 基準（当てる前に書く・2026-12-23）

各誌に順に当てる。逐語で引けないものは「未照合」。

- **S 費用と登壇**: 著者の費用が 0 か（逐語）。0 でなければここで外し、以下を当てない。
- **A 種類を受けるか**: 範囲・記事種別の文が、新しい手法なしで既存の手法の比べ方を実データで点検する研究（T4）を受けるか。逐語。拒む文（例: Psychometrika の「既存の道具の比べは優先が低い」・JMLR の「応用は載せない」）があれば外す。
- **B1 範囲が主題を名指すか（新）**: Aims & Scope の文が、T1〜T3 のどれを誌の対象として名指すか。逐語で引き、面ごとに「名指す／一般の語に含まれるだけ／無い」の 3 段で書く。T1 か T3 のどちらかを名指すことを通過の条件にする（T2 だけでは方法論の一般の誌と同じで、MBR の外れを繰り返す）。
- **B2 読者の証拠**: その誌の 2022〜2026 年の論文で、主題に近いものの数（OpenAlex・v2 の C1・C2 に C3 を足す）と、題を読み直した数。
  - C1（同じ問い）・C2（同じ手法の読者）は v2 第 4 節の式のまま。
  - C3（同じデータの読者・新）: `("keystroke" OR "keystroke logging" OR "keylogging" OR "typing behavior" OR "typing behaviour" OR "writing process" OR "writing processes")`。
  - 検索語は一般の語だけ。原稿の文と数値は入れない。
- **R 最近の近い論文を読む（paper-write Step 0）**: B1 を通った誌のうち上位の誌で、主題に近い最近の論文を 3〜10 本（無料で読める版だけ）読み、本文の長さ・節の並び・貢献の種類（新しい手法・新しい測定・反証・資源・再現・点検）を記録する。点検や否定寄りの知見の論文が載っているか。
- **D 優先の明言**: 新しさより正しさ、控えめな貢献・否定の結果・点検を受けると原文で明言しているか（逐語）。
- **E 査読に回さない理由の文**: 原文が desk reject の理由として挙げる文（範囲・新しさ・単一のデータ・応用の誌への誘導）。
- **F 分量**: 本文と補足の扱い。今の本文（二重の行間で 43 頁・約 7,500 語）が収まるか、縮めが要るか。
- **G 重なり**: 同じ研究者の他の論文の投稿先と同じか（BRM は 2 本が審査中）。同じなら、同じ誌に単著 3 本が並ぶ危険を書く。
- **H 査読の形と期間**: 単盲・二重盲・公開。受付から初回判定の日数（あれば）。

## 5. 決め方（当てる前に書く・2026-12-23）

1. S・A・B1 をすべて通る誌を候補にする。
2. 候補を B2 と R の証拠で並べる。数より、R で読んだ論文が T3 か T4 に当たるか（この誌がこの種類の論文を実際に載せているか）を重く見る。
3. 同じ順位なら E の危険が小さい方、次に D を明言する方、次に G の重なりが無い方を上に置く。
4. 推奨 1 誌と次点 1 誌を出し、それぞれについて「この論文をその誌の読者に向けて出すとき、何を書き直す必要があるか」（題・抄録・序論の枠・関連研究）を書く。書き直しが主張や数値を変えるなら、その誌は推奨しない。
5. S・A・B1 を通る誌が 1 つも無ければ、そう書き、B1 を T2 まで緩めた場合の候補を参考として別に並べる（推奨はしない）。

## 6. 1 次の篩い（S・A・B1）

（このあとに書く）

## 7. B2（OpenAlex）

（このあとに書く）

## 8. R・D〜H（上位の誌）

（このあとに書く）

## 9. 表と推奨

（このあとに書く）
