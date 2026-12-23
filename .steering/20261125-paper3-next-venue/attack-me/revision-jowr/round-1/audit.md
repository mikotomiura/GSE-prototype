# audit（revision-jowr round 1・paper-reviewer・opus・意図の監査役）

# 意図の監査（revision-jowr round 1・監査役）

対象物は C:/wt/gse-paper3/papers/per-person-learning/manuscript/jowr.tex です。意図の資料は context-B.md、outline.md（JoWR version と MBR revision 4・5）、decisions.md（判断 25・26・28(a)・32・35・38・39）です。位置は jowr.tex の行番号で示します。

**最も重いのは 1-1 と 1-2 です。どちらも抄録にあります。** 1-1 は、抄録が「書き手と無関係」と言い切っていることです。1-2 は、MBR revision 5 で直した「HMM 一般が負ける」という読みが、抄録と序論に戻っていることです。

## 1. 対象物にあって意図に無いもの（主張の漂流・範囲を超えた言い方）

**1-1【重】抄録が理由を「書き手と無関係」と言い切り、2 つのデータの両方でそうだったと読ませる。**
- 位置: 42 行（抄録）
- 逐語: "In two public keystroke datasets, this check was passed by a wide margin for reasons unrelated to the writer."
- 意図との差:
  - 持ち帰り 1 は「理由が書き手とほとんど関係ないことがある」です。outline の JoWR 第 2 段落も "little to do with the writer" で、どちらも可能性の言い方です。
  - 本文の結果と食い違います。235 行は "In CS1 the gain is not consistent (+0.007 at k=1 and +0.028 at k=5, about 60% of writers on the per-person side)" と書き、表 3（296 行）の区間は 0 をまたぎます。CS1 では、この比べを「大きな差で通った」とは言えません。
  - 「無関係」は 3 つの記述と食い違います。
    - 381 行: 共通の構造どうしの得は "appeared only with differences that carry over from earlier sessions"。安定した差を植えると、得は植えた差の 2.5 倍と 4 倍になりました（392 行・MBR revision 5）。
    - 388 行: "differences that carry over from earlier sessions, stable or not"。
    - 381 行: 書き手ごとの記号の頻度だけの模型が 0.217 と 0.223 を得ています。頻度は書き手の性質です。
  - 同じ抄録の後ろの文 "Whether this remainder reflects stable writer differences could not be determined" とも緊張します。

**1-2【重】抄録と序論で、負けたモデルが「HMM 一般」に読める（MBR revision 5 で直した誤りが戻った）。**
- 位置:
  - 42 行（抄録）: "a per-writer hidden Markov model predicted later sessions much better than the same model fitted to other writers (about 17% lower perplexity), yet worse than every writer's own first-order Markov chain."
  - 54 行（序論の第 2 段落）: "a per-writer HMM had a large advantage over its shared counterpart but predicted worse than the writer's own chain for every writer"
- 意図との差: 判断 25 と MBR revision 5 は、revision 4 の題が "too general" だったと記録しています。プロトコルが選んだ人ごとの AR-HMM は、全員で本人の連鎖に勝つからです。本文もそれを示しています。272 行は、共同の選択（AR3）について本人の連鎖に対し "+0.220 ... (every writer)" と書いています。抄録と序論には "three-state" がありません。持ち帰り 2 の限定の語（「人ごとの 3 状態 HMM」）が落ちています。

**1-3【中】「取り除く」「消えた」は、得を分解したように読ませる。**
- 位置:
  - 54 行: "against the stronger shared model most of its advantage disappeared"
  - 56 行: "An advantage that a stronger shared model removes is not a description of the writer"
- 意図との差:
  - 持ち帰り 2 は、限定の語として「上積みを示さない」「比は記述」を求めています。
  - 本文自身が、比を "medians of differences against two different shared models, and is descriptive"（220 行）と定めています。381 行は "they do not decompose the per-person gain"、404 行は "Comparisons of medians are not per-writer decompositions" と書いています。
  - 判断 26 では、同じ理由で "recover" を外しました。"disappeared"・"removes" は同じ形の漂流です。
  - "is not a description of the writer" は「示さない」より強い否定です。381 行（大きな比は安定した差が無いことを示さない）とも緊張します。

**1-4【中】限界の書く出来の項が「関係が無かった」という所見に読める。**
- 位置: 406 行
- 逐語: "The per-person advantage was not related to writing quality: CoAuthor has writers' ratings ... but no rated quality, and we did not use the assignment grades"
- 意図との差: 持ち帰り 5 と判断 35 の (B) は「見ていない」です。英語の "was not related to" は「関係が見られなかった」とも読めます。78 行では、同じ言い方を所見として使っています（Dux Speltz の "cluster membership was not related to text quality"）。そのため、検討していないことが「関係が無いと分かった」ことに読み替えられやすくなっています。

**1-5【中】安定の主張は「残りだけ」に懸かる、と言い切る。**
- 位置: 390 行
- 逐語: "A claim that writers differ in stable ways rests on the remainder, which here could not be attributed to such differences"
- 意図との差: 持ち帰り 3 は「この論文ではどちら向きにも決まらない」です。対象物自身（381 行・392 行）は、安定した差が共通の構造どうしの得にも現れることを示しています。「残りだけに懸かる」は、得には安定の情報が無いという含意を持ち込みます。

**1-6【軽】抄録の冒頭が、文献の傾向を根拠なしに断定する。**
- 位置: 42 行
- 逐語: "Keystroke logs are increasingly used to model each writer separately" と "Such per-writer models are often credited because they predict the writer's later sessions better than one model fitted to other writers."
- 意図との差: 本文で後者の実例として挙がるのは Uto 2020 の 1 本だけです（78 行。しかも同じデータでの比べ）。序論の第 1 段落（52 行）は "a natural test" と控えています。抄録の "often" はそれより強い言い方です。

**1-7【軽】意図に無い支援の例と、介入の効果の主張がある。**
- 位置: 390 行 "A writing assistant that times hints by the predicted probability of a pause symbol, for example, would act on such probabilities"。52 行 "Stability of this kind is also what would allow interventions on a writer's behavior to make lasting changes (DuxSpeltz2026)"。
- 意図との差: 前者には「測っていない」が添えられており、範囲は越えていません。後者は文献に帰属した主張です。引用元の本文は、私には一覧の外なので確かめていません。

## 2. 意図にあって対象物に無いもの

**2-1【中】「人ごとの系列モデル一般の否定ではない」が本文に無い。**
- 持ち帰り 2 と MBR revision 4 は "It is not a claim against per-person modeling of sequence structure in general" を求めています。
- 本文（1〜433 行）を grep しましたが、相当する文は見つかりません（"in general"・"not a claim" は 0 件）。
- 1-2 と合わせると、読者は「人ごとの HMM は使えない」と持ち帰りかねません。

**2-2【軽】結論の推奨から「検出できる最小の差の報告」と「選んだ平滑を両側に当てる」が落ちている。**
- 位置: 417 行 "studies should also compare with the person's own first-order Markov chain and with a stronger shared model chosen on other people, and report the symbolization together with the comparison."
- 持ち帰り 4 は、構造・束ねの強さ・平滑を他の書き手で選ぶことと、記録の長さで検出できる最小の差を報告することを含みます。考察の推奨 (2)(3)（396〜397 行）にはあります。結論と抄録だけを読む読者には届きません。

**2-3【軽】付録へ移した段落で、本文から消えた留保がある。**
- 経験ベイズの留保が S4（603 行）だけになりました。MBR revision 4 で「3.3 に 1 文」として本文に置いた文です。
  - 消えた逐語: "it is not an estimate of how much writers differ and is not used as support"
  - 本文（165 行）は "(\Sref{4}, \Sref{17})" と参照するだけです。判断 39 が記録しているのは「多層の HMM の留保を S4 へ・本文に 1 文」で、経験ベイズの文まで移したことは書かれていません。
- S1 へ移した段落（526〜532 行）について: 「ゼロ・完全・部分の束ねを予測で比べる」（Gelman 2006）と "We take the predictive route ..." は本文の 90 行の要約に無いものの、序論が同じ内容を担っています。欠落ではありません。
- S8 へ移した事後の分析の列挙: 本文の 408 行 "every analysis marked post hoc in the text came after seeing results (ledger in \Sref{8})" が受けています。欠落は見ていません。

**届いているもの（確かめた位置）:**
- 書く研究の問いと平易な答え: 52〜56 行
- 本人の連鎖と強い共通模型の 2 つの比べ: 54 行、67〜68 行
- 限定の語での主の主張: 67 行、386 行、417 行
- 比は記述: 220 行、388 行
- 合成の書き手による検出の限界: 第 5 節
- Dux Speltz との非矛盾（要約の尺度の安定は次の秒の予測に出なくてよい・確かめていない）: 392 行
- 書く出来の限界: 406 行
- CS1 の休止 72%: 136 行、405 行
- 新しい推定法ではない: 64 行

## 3. 矛盾

**3-1 意図どうし。** outline の JoWR 第 2・3 段落（"for reasons that have little to do with the writer (a weak shared model)"・"an advantage that a stronger shared model removes is not a description of the writer"）は、次の 2 つと緊張します。1-1 と 1-3 の漂流は、この意図の文をそのまま書いたことから出ています。
- MBR revision 5: "Differences that carry over from earlier units include stable ones (synthetic stable differences gave a same-structure gain 2.5 and 4 times the planted size against the control)"
- MBR revision 4 と持ち帰り 2: 比は記述で、安定した差が無いことの証拠ではない

context-B は「食い違うときは持ち帰りと outline の JoWR version が今の意図」と定めていますが、持ち帰り 2・3 と JoWR 第 3 段落の間でどちらを優先するかは決めていません。

**3-2 対象物の中。**
- 54 行 "differences in how often each writer produces each symbol, and differences that carry over from the writer's recent sessions, then show as a large gain" は、同じ段落の "reasons that have little to do with the writer" と緊張します。書き手ごとの頻度の差は書き手の性質であり、持ち越す差には安定した差も含まれる（388 行・392 行）からです。
- 42 行の抄録（「無関係」・2 つのデータで）は、235 行（CS1 で一貫しない）と、同じ抄録の "could not be determined" に食い違います。
- 56 行 "together with an account of what the comparison can and cannot detect" と第 5 節の見出し "What the comparison can detect" は、検出の手がかりがあるように読ませます。しかし本文の結果はこうです: 第 2 の帰無では 3×10^-2 まで確実には検出されない。第 1 の帰無は実データの読みに使わない（376 行）。対称の当て直しで何を検出できるかは分からない（390 行・404 行）。誤りではありませんが、序論の約束より結果が弱いです（軽）。

## 4. 読めなかった範囲・読んだ範囲の開示・注入の疑い

**読んでいない（判断の根拠にしていない）:**
- jowr.tex の付録の大部分（434〜523、534〜602、604〜709、742 行以降）。例外は 524〜533 行（S1 の移した段落）、603 行（S4 の多層の HMM の留保）、710〜739 行（S8）、1246 行の 1 文の断片（grep で当たった）。
- references.bib と figdata の 6 件。そのため、引用の帰属（Dux Speltz・Hall・Uto・Conijn）が文献の中身と合っているかは確かめていません。
- 数値（例: 17% は exp(-0.188) からの換算）は暗算で照らしただけで、記録とは照合していません。

**範囲の開示:** decisions.md は 229〜366 行を連続で読みました。指定外の判断 27・29〜31・33・34・36・37 も画面に入りましたが、指摘の根拠には使っていません。outline.md は 1〜16 行と 41〜50 行だけを読み、見出しの一覧を grep で見ました。

**注入の疑い:** ありません。jowr.tex の 1〜3 行目の "do not edit by hand" は生成物の注記で、LLM への指示ではないと判断しました。`% @@UB-SLOT` の注釈（70〜71 行・364〜365 行）は、context-A のとおり枠の印として扱いました。
