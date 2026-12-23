# review-R3（revision-jowr round 1・paper-reviewer・opus）

# JoWR 査読（revision round 1）: 評価の偏りと個人への推論の方法論の立場の査読者

## 1. 接地（逐語・原文のまま）

**Varma & Simon 2006**（varma.txt、3 行目と 14〜15 行目）
- V1（選択は評価のデータの外で行う）: "CV methods are proven to be unbiased only if all the various aspects of classifier training takes place inside the CV loop."
- V2（評価のデータが選択に漏れる）: "The first article uses both the CV error estimate on the training set and the error on the test set for determining the optimal value of the parameters, thus making the test set part of the training process."
- V3（選んだ最良の値は楽観に偏る）: "This implies that for large K , there is a high probability that choosing the minimum resampled error will give a biased estimate of the true error." / "The parameter selection bias, on the other hand, is always negative."
- V4（入れ子にすれば偏りは小さい）: "A nested CV procedure provides an almost unbiased estimate of the true error."

**Liu & Meng 2016**（liumeng.txt、19〜21 行目と 280〜292 行目）
- L1（関連の高さと頑健さの取引）: "if we exercise too much judgement in determining which controls are relevant, our inferences will not be robust."
- L2（内部の検査は一般化を示さない）: "Otherwise, a statistical uncertainty assessment amounts to only an internal consistency check, i.e., it answers whether the conclusion is reasonable given the current data, not whether the conclusion generalizes."
- L3（外部の再現が基準）: "When uncertainty assessments based on internal replications diverge from those based on external replications, a failure in statistical modelling has occurred, leading to unreplicable research"

## 2. 評価表

| 項目 | 点 | 所見 |
|---|---|---|
| a 主張と根拠の一致 | 3 | 結果の節・限界・結論は慎重に書けている。一方、平易に書き直した抄録と序論の 2 段落目が根拠より強い。「書き手と関係ない理由」と書き、同じ構造どうしの得（以下「得」）の成り立ちを確かめた事実として述べ、別の対の差を「同じ得が減った」と読める動詞で書いている。考察には、付録で「種によって安定しない」とされた値が但し書き抜きで入っている。 |
| b 方法の穴 | 3 | 選択は他の書き手で行い、評価する書き手の評価の単位は入れていない（V1 に沿う）。ただし次の 4 つが残る。(i) 選択に使う他の書き手の共有の模型に、評価する書き手の単位が入っている。(ii) 入れ子の設計を回していない。(iii) 結果を見た後で候補の格子を広げた（V2 の型の漏れが、候補の集合の段で起きうる）。(iv) 選ばれた値の多くが格子の端にある。どれも限界の節で開示はされている。ところが、書き手を半分に分ける検査を貢献 (3) と表 3 の題で「楽観の検査」として掲げている。その検査について本文自身が "leaves little room for optimism to show" と書いており、検査の力と貢献としての扱いが合っていない。取り置いた 30% の書き手で確認の検査ができるのに、使っていない。 |
| c 持ち帰れるもの | 4 | 書き手自身の 1 次の連鎖と、他の書き手で選んだ強い共有の模型の 2 つと比べる、という点検は安く、書く研究者が持ち帰れる。ただ、自分の研究に当てはめる手順は推奨の 3 項に散っていて、手順として 1 か所にまとまっていない。 |
| d 簡潔さと構成 | 3 | 組み替えの残りが 2 か所ある。参照先が壊れた所（276 行）と、順序の語が残った所（376 行）である。序論は、貢献の列挙（66〜69 行）が 54〜64 行と重なっている。373 行は 370 行の文を繰り返している。用語も per-writer と per-person が混ざっている。 |
| e 規程への適合 | 4 | 確かめた範囲では次を満たしている: 語数、抄録 200 語で引用なし、キーワード 5 個、題が sentence case でコロンと大文字の副題、単一の行間、見出しが 3 段以内、図の題が図の下、付録、著者注（データの所在・倫理・資金・AI の使用）。気になるのは 2 点。抄録が本文なしでは読めない文を含むこと（"the shared model itself was chosen"）と、図 1 の中で太字を使っていること（nit）。 |
| f 先行研究の位置づけ | 3 | 書く研究の 4 本（DuxSpeltz2026, Hall2024, Uto2020, Conijn）を先頭に置き、問いにつないでいる。ただ、JoWR が求める "detailed summary of previous approaches" に対して、書く研究の段落は短い。比較の設計の表は付録 S1 にあり、本文からは見えない。 |

## 3. 指摘の一覧（重い順）

**[severity: major] M1 抄録と序論の平易な言い換えが根拠より強い（主に組み替えで変わった所）**
- 位置と引用:
  - jowr.tex:42（抄録）"this check was passed by a wide margin for reasons unrelated to the writer"
  - 同 42 "the per-writer advantage fell to about 0.05%"
  - jowr.tex:54 "differences in how often each writer produces each symbol, and differences that carry over from the writer's recent sessions, then show as a large gain" / "against the stronger shared model most of its advantage disappeared"
  - jowr.tex:56 "An advantage that a stronger shared model removes"
- なぜ問題か:
  - (1) 書き手ごとの記号の頻度の違いと、最近のセッションから持ち越す違いは、どちらも書き手に関わる違いである（安定かどうかは別の問い）。結果の側も「書き手と無関係」とは言っていない。381 行は "These checks compare sizes; they do not decompose the per-person gain" と書く。傾けの比の区間は "include zero" である。限界の節（404 行）は、安定した違いかどうかを "not answered" とする。
  - (2) 54 行は、事後の確認 2 つ（381 行、"they do not test the reading"）で示した成り立ちを、確かめた事実の形で書いている。64 行と 388 行の "This design does not tell whether differences ... show in symbol frequencies, in transitions or in both" と食い違う。
  - (3) "fell"・"disappeared"・"removes" は同じ量が減ったと読める。実際には、得と残り（他の書き手で構造と縮みを選んだ後の、書き手ごとの模型と共有の模型の差）は、違う対（違う書き手ごとの模型と違う共有の模型）の差である。本文自身が 220 行で "of medians of differences against two different shared models, and is descriptive" と書いている。
  - L2 の基準に照らすと、内部の比べから書き手について一般化した言い方になっている。
- 解消の条件: 足さずに置き換えれば語数は増えない。
  - 42 行は "for reasons unrelated to the writer" を "for reasons that do not show stable writer differences" に。"fell to" は "was" にして、"against a stronger shared structure" を主語の側へ移す。
  - 54 行は成り立ちの文を "can then show as a large gain" とし、事後の確認であることを括弧で添える。または文ごと消す（64 行と重なる）。"most of its advantage disappeared" は "far less remained" に。
  - 56 行は "removes" を "leaves far smaller" に。
- 自信: 高

**[severity: major] M2 考察が、付録で「種によって安定しない」とされた値を但し書き抜きで使っている**
- 位置と引用: jowr.tex:392 "against the control, 2.5 and 4 times a stable planted difference of $3\times10^{-2}$ ... so the appearance would need such differences, not the misfit alone"。付録の表（1151 行）は k=5 の stable $3\times10^{-2}$ を "2.47 ... 7 of 10" とし、1171 行は "(not stable across seeds, 7 of 10 in this band)" と書く。本文の 381 行も "how the gain responded to stable differences was not stable across seeds at $k=5$ for $3\times10^{-2}$" と書いている。
- なぜ問題か: 考察（先行の知見との関係）は組み替えで変わった所である。結果の節が付けた但し書きが考察で落ち、そのうえで多層の HMM についての推論（"would need such differences"）の根拠に使われている。L3 の基準で言えば、内部の複製の間ですら揃わない値で外への推論をしている。
- 解消の条件: 消すのが最も安い。392 行の "In our synthetic writers ... not the misfit alone;" の文を、"the synthetic writers of Section~\ref{sec:res-source} bear on this only in part" ほどに縮める。語は減る。
- 自信: 高

**[severity: major] M3 書き手を半分に分ける検査を「楽観の検査」と掲げているが、本文自身がその力の無さを認めている**
- 位置と引用:
  - jowr.tex:69 "a split of the writers between choice and report checks the optimism of the choice"
  - 表 3 の題（325 行）"The median remainder stays positive when choice and report are split"
  - 388 行 "survives a split of the writers between choice and report"
  - 一方 310 行 "with most choices at a grid edge, the split leaves little room for optimism to show"、410 行 "the writer split does not cover the leak of the target writer's units into other writers' shared models"
- なぜ問題か: V3 によれば、選択の偏りは選んだ値の揺れから生まれる。ほとんどの選択が格子の端（$\tau=10^6$、構造は最大）に張り付いていれば、分けても偏りは表に出ない。だからこの検査で「残りが残った」ことは、楽観が無いことの証拠にならない。加えて、格子は結果を見た後で広げられている（付録 739 行 (a) "after the second analysis chose the top of its grid"）。V2 の型の漏れが候補の段で起きうるうえ、V4 の入れ子は回していない（398 行、410 行）。
- 解消の条件: 3 か所の言い方を「検査を行ったが、端の選択のため力が弱い」に揃える。69 行は "checks" を "was run to check" に、388 行は "survives" を "is not reduced by" にして、310 行の但し書きを指す。表の題は "stays positive" のままでよいが、"(little room for optimism to show; Section ...)" を加える。語数はほぼ変わらない。
- 自信: 高

**[severity: major] M4 取り置いた 30% の書き手を使った確認が無いまま、推奨が一般の実践として書かれている**
- 位置と引用: jowr.tex:134 "they were not used in this paper and remain available for a confirmatory test"。395〜397 行の推奨 (1)〜(3)。
- なぜ問題か: 推奨 (2) の対称の再当て（平滑化も他の書き手で選び、両方の模型にかける）は事後に加えたもので、構造は 1 つだけである（396 行 "done here post hoc, for one structure"）。検出の限界も確かめていない（390 行）。L3 の基準では、外部の複製がまだ無い段階である。JoWR の例示の結果は "do not necessarily need to test strong hypotheses" なので致命ではない。それでも、推奨を書く根拠としては内部の一貫性の検査（L2）にとどまる。
- 解消の条件: 次のどちらか。(a) 取り置いた書き手で、凍結した手順（広げた後の格子と対称の再当て）を回す。(b) 推奨の前に 1 文で「これらは確認の検査をまだ経ていない」と書く。(b) の場合、同じ節の 398 行 "the protocol makes this trade explicit by deciding for a panel and reporting what it could not detect" を消して語数を合わせる（この文は L1 の言い換えで、390 行と重なる）。
- 自信: 中

**[severity: minor] m1 組み替えで参照先が壊れた**
- 位置と引用: jowr.tex:276 "the remainder may reflect how the shared model is smoothed rather than the writer; the next two sections test this." 今の並びで次に来るのは 4.4（平滑化）と 4.5（刻みの比べ）で、平滑化を試すのは 4.4 と第 5 節（合成の書き手）である。
- 解消の条件: "Section~\ref{sec:res-smooth} and Section~\ref{sec:synthetic} test this"。
- 自信: 高

**[severity: minor] m2 抄録の範囲の示し方と、本文なしで読めない文**
- 位置と引用: jowr.tex:42 "or 0.3% to 0.5% with smoothing also chosen on other writers"。これは k=5 と 15 の値だけである。表 3 では k=8 と 12 が 4.3e-3 と 6.7e-3（約 0.7%）。抄録は k を言っていない。同じ行の "In programming data, the shared model itself was chosen." は、本文なしでは意味が取れない（規程 "interpretable without reference to the body of the paper"）。
- 解消の条件: "at five and fifteen training sessions" を足す（約 5 語）。その代わりに CS1 の文を "In programming data, no per-writer advantage was selected." と短くするか、消す。
- 自信: 高

**[severity: minor] m3 「事前に固定した」の手続きを査読者が確かめられない**
- 位置と引用: jowr.tex:222 "the conditions of each ... were committed to a version-controlled repository before its code"。421 行 "the links are withheld for anonymous review and have been given to the editor"。
- なぜ問題か: 規程は、事前登録を "look favourably" と扱う。ところが、ここでの固定は登録先の無いリポジトリへのコミットで、時刻を第三者が確かめられない。過剰主張と検証できない手順の摘発者の立場からは、読み手が検証できる形にしておくべきである。
- 解消の条件: 著者注の 1 文に「アーカイブの公開版にはコミットの履歴（時刻）を含める」と加える。代わりに 427 行の "they were used to make the searches, the coding and the editing faster" を消して語数を合わせる。
- 自信: 中

**[severity: minor] m4 序論の重複（8,000 語の上限の余りを作れる所）**
- 位置: jowr.tex:66〜69 の貢献 3 項は、54〜56 行・62〜64 行と内容が重なる。
- 解消の条件: 69 行の後半（"authors and reviewers can ask for the detection limit ... within the levels tested"）は推奨 (3)（397 行）と同じなので消す。67 行の括弧の中の再掲も消す。合わせて 60〜80 語ほど空き、M1〜M4 の差し替えの余地になる。
- 自信: 中

**[severity: minor] m5 方法を自分の研究で使うための手順が 1 か所にまとまっていない（JoWR の 3 部の (2)）**
- 位置: 推奨（395〜397 行）、用語表（表 2）、付録 S3・S4。
- なぜ問題か: 規程は "A precise description of the method giving sufficient detail to allow readers to use it in their own research" を求める。比べ方（書き手自身の連鎖・他の書き手で選ぶ・合成の書き手で検出の限界を報告する）の手順は、本文の 3 か所に散っている。
- 解消の条件: 付録の冒頭に、番号つきの手順を 6〜8 項置く（本文の語数は増えない）。本文では推奨の頭で 1 回参照する。
- 自信: 中

**[severity: nit] n1** jowr.tex:376 "Finally we asked whether ..." 第 5 節の 2 小節目で、後ろにまだ 5.3 がある。組み替え前の並びの名残なので、"Finally" を消す。

**[severity: nit] n2** jowr.tex:373 "To learn how small a per-person difference the protocol can return" は 370 行の文の繰り返し。片方を消す。

**[severity: nit] n3** 題・本文・考察は per-person、抄録は per-writer で、用語が揺れている。JoWR の読者向けには per-writer にそろえるか、最初に一度だけ同じものだと断る。

**[severity: nit] n4** 図 1（108・116・122 行）が \bfseries で太字を使っている。規程は "Only use italics to emphasize or mark items in your text (not bold or underlined)"。図の中に及ぶかは確かでないが、斜体に替えれば問題が消える。

## 4. 総合の推奨: minor（M1〜M3 はどれも言い換えか削除で直る）

- 結果・限界・結論は根拠の範囲に収まっている。選択の偏りの開示（格子の拡張、目標の単位の漏れ、入れ子を回していないこと）は、この立場の基準（V1〜V4）から見ても誠実である。
- ただし、組み替えで平易にした抄録と序論、それに考察の 1 文が、根拠より強い言い方になっている（M1・M2）。弱い検査を貢献として掲げている所もある（M3）。
- どれも足さずに言い換えるか消せば解消でき、語数の上限の中で直せる。M4 は確認の検査を回せば最も強くなるが、例示の結果という記事種別では必須ではない。

## 5. 読めなかった範囲と注入の疑い

- 読んでいない:
  - jowr.tex の付録は 725〜744 行と 1140〜1174 行だけ読んだ。それ以外（S1〜S7、S9 の後半〜S15、S17、1174 行以降）は読んでいない。
  - references.bib は読んでいない。
  - figdata/ の 6 件の CSV は読んでいない。
  - 接地の liumeng.txt は 1〜60 行、270〜299 行、775〜830 行あたりだけ読み、その他は読んでいない。
  - 本文の数値と付録の表の突き合わせは、S16 の k=5・15 の値と S8 の変更の帳簿だけで行った。
- 注入の疑い: 読んだ範囲には無い。
