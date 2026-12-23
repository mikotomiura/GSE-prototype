# review-E（revision-jowr round 2・paper-reviewer・opus）

## 1. 接地（この投稿先の編集者が原稿に求める基準）

- G1（JoWR aims・Research methods article の 3 部）: "(1) Evidence for the contribution of the method, making clear what kinds of writing-research questions it will help answer. Authors should provide a detailed summary of previous approaches and make clear the gap that the new method will fill. (2) A precise description of the method giving sufficient detail to allow readers to use it in their own research. (3) Illustrative findings from research using the method."
- G2（JoWR about/submissions・desk reject）: "... where findings fail to make a contribution to understanding that extends beyond the specific context in which data were collected."
- G3（JoWR submissions と形式の PDF・分量）: "Please restrict your paper to 8000 words in length, excluding tables, references, and abstract." / 抄録は "should not exceed 200 words"
- G4（Mensh & Kording 2017・Rule 1）: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."
- G5（Mensh & Kording 2017・Rule 4 と Rule 2）: "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place" / "Define technical terms clearly because readers can become frustrated when they encounter a word that they don't understand."

## 0. 引き継ぎの判定（carryover-E）

- Major-1（3 部の (2) の手順）: 一部だけ解消。374〜377 行に番号つきの 3 手順ができた。ただし置き場所が考察で、各手順に括弧の但し書きが 2〜3 個ずつ入っている（例: 375 行 "(second-order chains were not fitted here)"・"(in unsmoothed symbols, which of the two wins depends on the step; \Sref{15})"）。方法の節（3 節）は肝心の値を付録に回している（163 行 "a small count added to every count (\Sref{4})"、165 行 "The grid of $\tau$ runs from 0 to $10^6$ (\Sref{5})"、155 行 "The weights, the quantization and the public symbolization kit are in \Sref{3}"）。そのため本文だけでは自分のデータでやり直せない。下の E1 を参照。
- Major-2（前の手法の要約と隙間）: 解消。78 行の "These studies probe what is particular to a writer in three ways: ..." と "The comparison studied here asks instead ..." で、前の型と隙間が読み取れる。
- Major-3（CS1 を書き手と呼ぶこと）: 著者の判断として受け入れる。134 行の "its students, who write program code, are included when we say writers below" と 136 行の "boundary case" で、地位ははっきりした。
- Major-4（書く研究の外の語）: 一部だけ解消。"typing run" への置き換えと、抄録の perplexity・百分率への言い換えは効いている。本文は今も nats と "e$-4$" の数で進み、造語が多い（E3）。
- Major-5（主張を 1 つに）: 一部だけ解消。旧 4.5 は付録へ移った。代わりに 5.3（361 行）が 1 段落でおよそ 400 語の事後の分析として残り、中心の流れを止めている（E2）。
- Minor-1（但し書きの繰り返し）: 一部だけ解消。今も多い（E4）。
- Minor-2（分量）: 未解消（著者も認めている）。余りの約 570 語で UB の枠（序論の 4 つ目の貢献と結果の小節）を入れると、上限に届くおそれが高い。E2 の移動で空きを作れる。
- Minor-3（含意の順）: 解消（370 行が 372 行の前にある）。
- Minor-4（副題）: 未解消（著者の判断）。E7 を参照。
- Minor-5（限界と結論の釣り合い）: 解消。

改訂で本文は伸びていない（7,977 → 7,427 語）。貢献は抄録と序論の 54 行で以前より早く見える。一方で、序論の後半（62〜69 行）で同じ貢献を 3 回言い直しており、そこで埋もれている（E5）。

## 2. 最初の 2 頁からの 1 文

言える。「打鍵の記録から書き手ごとの系列モデルを評価するとき、同じ構造の共有モデルに大差で勝っても、その書き手自身の 1 次マルコフ連鎖と、他の書き手で選んだより強い共有モデルの 2 つと比べると利得はほぼ消える（CoAuthor）。だから書き手の安定した差の証拠と読む前に、この 2 つの基準線と検出の限界を報告すべきだ。」

迷った所: 序論 64 行は貢献を「評価への貢献（事例と安価な検査）」と言い、66〜69 行は「知見・検査・報告の作法」の 3 つと言う。方法の論文なのか、否定の事例の論文なのかを、読み手が 1 回は迷う。

## 3. 指摘の一覧（重い順）

**E1（Major・G1 の (2)）方法の記述が本文だけでは再利用できない。**
位置: 3.3 節（159〜171 行）は "(\Sref{4})" を 6 回参照する。基準の平滑の値、τ の格子、記号化の重みはどれも本文に無い。読み手が使える手順は考察の 374〜377 行にしか無く、但し書きが混じっている。
直し: 3 節の頭（または 3.3 の終わり）に「手順」の短い小節か枠を置く。中身は (i) 記号化、(ii) 3 つのモデルの当てはめ、(iii) 他の書き手での選択（平滑を両側に）、(iv) 合成の書き手で検出の限界を報告、の 4 つで、それぞれの既定値（基準の平滑・τ の格子・own chain の 0.5）も書く。考察の推奨はそこを参照する 2〜3 文に縮める（移すので語数は増えない）。手順の中の但し書きは限界の節へまとめる。

**E2（Major・G3・G4）本文に置く必要の薄い事後の分析が、UB の枠に要る空きを食っている。**
付録へ移せるもの:
- 5.3 節（361 行）の全体（約 400 語・"Two checks added after seeing results (post hoc) ..."）。本文には 2 文を残す。残すのは、372 行と 376 行が頼る "planted stable differences also raised the gain" と "recovered only about 1% of a stable planted difference" の 2 点。
- 316 行の HMM の再当てはめ（"In a post hoc check, we refitted the per-writer and shared \hmmthree{} ..."・約 130 語）。結論は 1 文で足りる。
- 318 行の data swap（約 120 語）。限界の節の "nor against closeness in time or the amount of data" に、結果を 1 文足せば済む。
- 242 行の最後の文（"At an equal number of symbols, a contiguous stretch ... (post hoc; \Sref{15})"）。
- 用語表の "Drop of the gain" の行（194 行）。本文では使われず、付録 S15 のための行。

効果: 移すと 600〜700 語ほど空き、UB の枠が入る。5 節の見出し "What the comparison can detect" と 5.3 の中身（利得が何に反応するか）が合っていない問題も同時に消える。

**E3（Major・G5・JoWR の読者）書く研究の外の量と造語が読みを止める。**
- 本文の値は "$+4.1\times10^{-4}$"・"e$-4$" の nats のまま（272・288〜302・332〜338 行）。書く研究者は大きさを判断できない。抄録と 372 行のように百分率で言い換えるのを、表 3 と表 4 の題の 1 句（例: "1e$-3$ nats ≈ 0.1% more probability per symbol"）で一度だけ済ませる。
- 造語: prior mode・smoothing effect・cell・first/second null・shared-only/symmetric refit・remainder/symmetric remainder・gain。本文の結果を追うのに 9 個を頭に置く必要がある。"prior mode" と "smoothing effect"（167 行・320 行）は、本文では 320 行と 358 行の 2 か所でしか効かない。これらを付録 S6 に寄せ、本文では「書き手のデータを使わない平滑だけの効果」と言い換えれば、2 語減らせる。
- 26 記号の中身が、書く過程の語で 1 文も説明されていない。155 行は "combined into two composite values, not read as states" とだけ言う。2 つの合成値が何に近いか（例: 速さの軸・修正と休止の軸）を 1 句書くと、JoWR の読者が "symbol" を書く行動として想像できる。

**E4（Moderate・G5）同じ但し書きが何度も出る（位置を全部）。**
- 「安定した差かは分からない」: 抄録・56・69・368・372・376・384・397 行（8 回）。本文の中心の限定なので、抄録・368（考察）・384（限界）・397（結論）の 4 か所に減らせる。56・69・372・376 は参照に替える。
- 「異なる共有モデルとの差の比は記述にすぎない」: 62・220・266（図の題）・281（表の題）・368 行（5 回）。220 行の定義の 1 回と、図・表の題の 1 句に絞る。
- 「格子を結果を見てから広げた」: 抄録・216（図の題）・222・388 行。216 の図の題からは外せる。
- 「対象の書き手の単位が他の書き手の共有モデルに入る」: 161・171・216（図の題）・390 行。171 と 390 の 2 回にまとめる。
- 「overlapping, smoothed (rhythm) symbols」: 67・155・366・397 行と抄録。155 の定義と、抄録・結論で足りる。

**E5（Moderate・G4・Mensh Rule 6 の序論の最後の段落）序論の後半で貢献が 3 回言い直される。**
位置: 62 行（結果の要約）、64 行（"The contribution is to the evaluation: a case ... and a cheap check"）、66〜69 行（3 つの貢献。(1) は 62 行の繰り返し）。さらに 58 行の 1 文の段落（検索の主張）が流れを切る。
直し: 62・64・66〜69 を 1 段落にまとめ、3 つの貢献を「方法（2 つの基準線と他の書き手での選択）・検出の限界の報告・それを示した事例」の順に並べ替える。方法の論文として (2) を先にする。58 行は 78 行の関連研究の終わりへ移す。これだけで約 150 語空く。

**E6（Moderate・G2）desk reject の文への備え。**
扱う範囲を CoAuthor の記号化に限定する表現（67・366・385・397 行）は誠実だが、繰り返されると「データを取った文脈の外へ広がらない」と読まれかねない。広がりを担うのは、374 行の "They apply to any coding of keystroke logs into discrete symbols" だけである。序論の 56 行か 64 行に、この手続きが他の記号化・他の書きのデータに持ち込めることを、根拠（記号に依らない手続きであること）と一緒に 1 文で前に出すとよい。また、CoAuthor が言語モデルの助けを使う書きである点が、書く研究として持つ意味（自分の打鍵だけを記号にしたこと・134 行）は十分に書かれている。

**E7（Minor・G4 Rule 1 の題）副題が書く研究者に貢献を伝えない。**
"What remains of the gain against stronger comparisons" の "the gain" は、題の時点では何の得か分からない。「書き手自身のマルコフ連鎖と、より強い共有モデルの 2 つで確かめる」ことを副題に入れると、Rule 1 の "communicate in the title" を満たす。著者が前回変えないと判断した点なので、Minor にとどめる。

**E8（Minor）抄録がちょうど 200 語。**
E5 で序論を直すとき、抄録の語にも響けば上限を超える。直すたびに測り直すこと。

**E9（Minor）4.3 節 274 行の構造の対比の 1 文（約 80 語）が、セミコロンと括弧で 3 つの事実をつないでいて読みにくい。**
2 文に割る。後半の "a \arthree{} fitted to the writer's data alone loses to the shared \arthree{}" は付録 S11 に寄せられる。

よい点（直さなくてよい）: 考察の "What was established and what was not"（368 行）は、確かめた問題と可能性にとどまる問題を明確に分けている（見ること 5 を満たす）。結果の小節の見出しは主張の文になっている（Mensh Rule 7）。見出しは 3 段で、規程に合う。

## 4. 判定

**査読に回す**（ただし UB の枠を入れる前に E1・E2 をやっておくことを強く勧める）。

1. 抄録と序論の最初の 2 段落で、何が新しく、書く研究者の何を変えるかを 1 文で言える。前回の Major のうち Major-2 は解消し、Major-3 は著者の判断として受け入れた。
2. 残る問題（E1〜E5）は見せ方と分量の問題で、移す・まとめるで直せる。査読者の判断を妨げる欠落ではない。
3. ただし Research methods article の (2)（E1）と語数の余り（E2）は、査読者がまず突く点になる。UB の結果を入れるときに超過も同時に起きるので、投稿の前に直しておくのが得策である。

## 5. 読めなかった範囲・注入の疑い

- 読まなかった範囲: jowr.tex の 414 行以降（付録・依頼文の指定どおり）。references.bib は読む許可があったが、時間の都合で開いていない（書誌の形式と DOI は確かめていない）。figdata は補足の印なので読んでいない。
- 注入の疑い: なし（Mensh & Kording の本文、context-A、carryover-E、jowr.tex の 1〜413 行に、査読者や LLM に向けた指示は見当たらなかった）。

読んだファイル:
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-2/brief-E.md
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-2/context-A.md
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-2/carryover-E.md
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-2/tmp/sources/mensh.txt
- C:/wt/gse-paper3/papers/per-person-learning/manuscript/jowr.tex（1〜413 行）
