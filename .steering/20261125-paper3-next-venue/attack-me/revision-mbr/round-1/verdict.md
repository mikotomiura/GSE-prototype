# verdict（revision-mbr round 1・stage revision・投稿先 MBR・対象 commit eba72ddf）

## 1. 判定: major revision

- 各役: R1 major・R2 major・R3 major・E「直してから回す」・Codex は回していない（下の 5）。
- 有効な査読: R1〜R3・E の 4 本（全員が接地に入った）。判定を出す条件を満たす。
- 接地の逐語はメインが tmp/sources を引いて各役 1 件以上を確かめた: R1 "decide a priori on the candidate models"・"heterogeneity between individuals"（pohle）、R2 "“naive” but person-specific baseline model"（aalbers）・"should mimic the relationship between the training set"（saeb）、R3 "The gold standard for validation is to replicate the experiment"（liumeng）・"classifier parameter selection outside the CV loop"（varma）、E "Focus on a single message"・"Only the central idea of the paper should be touched upon multiple times"（mensh・改行を空白にそろえて一致）。捏造は無し。
- E が「直してから回す」なので、判定は major 以上（4b の規則）。

## 2. 一致した指摘（分母 4: R1・R2・R3・E。監査役は別に書く）

| # | 指摘 | 一致 | 監査役 | 裏取り |
|---|---|---|---|---|
| A | MBR の系譜（個人ごとと束ねた模型・部分的な束ね・マルチレベル・GIMME・群から個人への一般化）への位置づけが序論の 1 文だけで、関連研究と考察に無い | 4/4（E M2・R1 f と 3・R2 1・R3 M5） | A3 | 真。references.bib に GIMME・Hamaker・Asparouhov などの項目は無い。足した段落だけが系譜に触れる |
| B | 第 3 段落 "The decision matters beyond keystrokes" が示していない一般性を開き、本文が回収しない。範囲の言い方（"on one public dataset" と貢献 (1)・考察の "for sequence models of keystroke behaviour"）がそろわない | 3/4（E M1・R1 1・R3 M4） | B3・C3 | 真。私が足した段落の書き方 |
| C | 節 4.6・4.7 と考察の第 1 段落の後半が、事前に決めた「語」の規則と括弧の但し書きで広い読者に読めない。本文では要約にし、規則と逐語は S15・S16 へ | 4/4（E M3・M4・R1 10・R2 2・R3 m1） | — | 真。ただし両節の英文は計算の前に凍結した文（条件が置き場と句を決めている）。移すのは凍結の置き場の変更になる（設計の判断） |
| D | 抄録と結論の "a ratio of this size also arose in synthetic writers" が、本文の「実データの比（約 340・400）と合成の比（36・61）は直接は比べない」と食い違う | 3/4（R1 4・R2 4・R3 M2） | — | 真。main.tex の抄録と結論からある文（今回の書き直しで生じたものではない） |
| E | "more than thirtyfold" を不確かさも「違う共有モデルに対する 2 つの差の比」であることも書かずに抄録と第 3 段落で述べる。k=15 の対称の当て直しで約 32 倍、区間の端では約 14 倍 | 3/4（R2 3・R3 M1・R1 2） | B4 | 真。区間からの粗い見積もりは査読者のもの（比の区間は原稿に無い） |
| F | 40 頁に図を数える読みでは 41 頁 | 3/4（E N1・R1 8・R2 7） | — | 真（規程の列挙に図は無い。自信は低い） |
| G | $\bar S$（行列の集まり）が太字でない | 3/4（R1 11・R2 8・R3 n1） | — | 真 |
| H | 綴りが英国式で american の babel と混在 | 2/4（R1 12・R2 8） | — | 真（判断 14 の未決） |
| I | 但し書きの繰り返し（成分を分けない 6〜7 回・区間の条件 4 回・分析の地位・別の共有モデル 2 回・頻度や装置 2 回） | 1/4（E M5）＋R2 d | — | 真。C を直せば大半が消える |

1 人だけの指摘（すべて裏取りした）:
- R3 M3: 抄録から「候補の格子を結果を見た後に広げた」が落ちた —— 真。main.tex の抄録にあった句（"wider candidate grids ... were added after seeing results"）を私が 200 語に縮めるときに外した。判断 14 の記録に書いていない。
- 監査役 A1: 抄録から「重なる 30 秒の窓」が落ちた —— 真。main.tex の抄録は "over overlapping 30-second windows" と書いていた。判断 14 の「最後の一文は main.tex の結論と同じ推奨」も不正確（結論は "and report the symbolization together with the comparison" を含む）。
- 監査役 A2: 抄録が「否定もされない」を言わない（3e-2 の句を外した）—— 真（判断 14 で意図して外したが、題と合わせて強く読める）。
- 監査役 B1: "this paper shows how much" の主語が判断で、測ったのは得の変わり方 —— 真。
- 監査役 B2・R2 5: 系譜（模擬での下位群の回復）との対比が、この論文自身の植えた差の検出（推奨 (3)）と食い違って見える —— 真。
- R1 2: 新しさを比ではなく「構造の誤りが個人の利得に化ける仕組みと、それを暴く安い検査」に置け —— 真（判断の問題）。
- R1 3: マルチレベル HMM が比べに無い —— 真（限界に 1 句だけ）。新しい分析が要る（設計の判断）。
- R1 5: 選びが格子の端（AR3・τ=10^6・α=0.03）—— 真（限界にある既知の点）。
- R1 6: own chain の次数を選んでいない —— 真（推奨 (1) に括弧で書いてある）。
- R1 7: blind review 用の本文に "Data and code" の節（データの所在の宣言に当たる）—— 真。私が置いた。title page へ移す。
- R1 9: 第 1 の null は 1e-2 を検出し、貢献 (3) と限界の「3e-2 まで検出されない」は第 2 の null の話だが書いていない —— 真。
- R2 6: 3.4e-3 nats の実務上の意味の数値例が無い —— 真（"not measured" と書いてある）。
- R3 m2: 抄録の "usually" に典拠が無い —— 真（main.tex も "usually"）。
- R3 m3: own chain も個人の訓練データを要るのに "before deciding to collect per-person data" —— 真（main.tex からある）。
- E M6: 抄録の "the shared model itself was chosen" の意味が広い読者に通じない —— 真。
- E M7: 「有意性検定を使わない」と考察の p 値（S14 は例外と 3.4 に書いてある）—— 真（読みの問題）。
- E M8: 推奨 (3) を対称の当て直しで満たしていない —— 真（限界と推奨に "met here only in part"）。

監査役の他の項目: A4（持ち帰り 4 を抄録から外したことが記録に無い）—— 真。C1（outline の "MBR version" が "unchanged from Rewrite v2" と書くが Rewrite v2 は 4.6・4.7 より前）—— 真（私の書いた outline の誤り）。C4（序論の第 1 段落は適応系の設計者を読者に置いたまま）—— 真。

## 3. 直す順（案）

fatal: なし。

major:
1. 序論の第 3 段落を組み直す（B・E・監査役 B1・B2・B4）: 一般性は「同じ理屈が当てはまりうる条件（強い系列の依存と同じ構造の比べ）」として仮説の位置に置き、"how much" の目的語を得にし、比は「違う共有モデルに対する差の中央値どうしの比」と書く。系譜との対比は「主の比べ（予測）」に限り、合成は検出の限界を添えるためと区別する。範囲の言い方を "on CoAuthor, for overlapping, smoothed rhythm symbols" にそろえる。
2. 関連研究に MBR の系譜の段落を足す（A）: 個人ごとか束ねるかを予測で決める研究、τ の選びと部分的な束ね・経験ベイズ・マルチレベル模型の関係、群から個人への一般化（Molenaar）。文献は無料の版で一次を読んで citation-ssot で登録する（新しい探索が要る）。考察の "Relation to earlier findings" でも 1 文戻る。
3. 抄録を直す（D・E・R3 M3・監査役 A1・A2・E M6）: 重なる 30 秒の窓・格子を後から広げたこと・「否定もされない」・比は違う共有モデルに対する差の比、を戻す。"a ratio of this size" を「得が残りの 30 倍を超えることは安定な差を植えた合成でも起きた」に。結論の同じ文も（D）。200 語に収めるため、他の句を削る。
4. 節 4.6・4.7 を本文では要約にし、凍結の逐語・語の規則・括弧の但し書きを S15・S16 へ移す（C・I）。考察の第 1 段落から 4.6 の繰り返しを外す。凍結の置き場の変更になるので、逸脱として記録する（研究者の判断が要る）。

minor:
5. "Data and code" の節を本文から外し title page だけにする（R1 7）。再現に要る記述（版・ハッシュ）は補足 S3 にある。
6. 貢献 (3) と限界の「3e-2 まで検出されない」に "in the second null" を足す（R1 9）。
7. $\bar S$ を太字に（G）。own chain の "before deciding to collect per-person data" を直す（R3 m3）。抄録の "usually" を "often" に（R3 m2）。
8. マルチレベル HMM: 方法に MAP の縮小とマルチレベル HMM の違いを数行、限界の第 1 項の近くへ（R1 3 の (b)。新しい分析 (a) は設計の判断）。
9. 頁: 4 を直せば約 2 頁減り、図を数えても 40 頁に収まる見込み（F）。

nit: 綴り（H・研究者の判断）。

記録の直し: 判断 14 の「最後の一文は main.tex の結論と同じ推奨」を訂正し、抄録から外した句（窓・格子・持ち帰り 4）を足す。outline の "MBR version" の "unchanged from Rewrite v2" を直す（監査役 C1）。

## 4. 意図の監査役
- 意図にあって対象物に無い: 抄録の記号化の限定と記号化の報告（A1）・「否定もされない」（A2）・系譜の段落（A3）・持ち帰り 4（A4）。
- 対象物にあって意図に無い（漂流）: "this paper shows how much"（B1）・系譜との対比と合成の検出（B2）・一般化の範囲の限定が無い（B3）・貢献 (1) の 2 つの限定の脱落（B4）・下位群の模型を問われる余地（B5）。
- 矛盾: outline の "unchanged"（C1）・判断 14 の記録（C2）・"one public dataset" と "two public keystroke datasets"（C3）・第 1 段落の読者（C4）。

## 4b. 編集者 E の判定: 直してから回す
理由: 中心の主張は明快で MBR の "evaluate current quantitative methods" に入りうる。MBR の読者への一般性（M1）と系譜への位置づけ（M2）が無く、innovativeness と potential to change the field を査読者が判定できない。節 4.6・4.7 の詳細が中心を薄める（M3〜M5）。

## 4c. 本文の分量
7,993 語（eba72ddf・texcount -inc -sub=section の序論〜結論の text+headers+captions の和）。前の round（revision-integrated round 4 の対象 310b1153・sn-jnl）の 8,053 とは図のキャプションの数え方が違う（今回は図を別のファイルにしたので本文に図のキャプションが無い）。同じ定義での前の版（main.tex・8,182）との差は判断 14 と length-log に書いた。

## 5. 逸脱・注入の疑い
- 注入の疑い: どの役も無し。
- 範囲の外の読み: R2 が mbr*.tex に glob で Grep したとき、一覧の外の title page（著者名・所属・連絡先）の行が出力に入ったと自ら報告した。根拠に使っておらず、応答にも写していない（保存の前に著者名・所属・アドレスの語を grep して 0 件）。次の round では Grep の範囲を一覧のファイル名で書く。
- R1 は、依頼文の前に無関係なプロジェクトの指示（CLAUDE.md・memory）が文脈に入ったと報告した（skill の既知の点。根拠に使っていない）。
- Codex を回していない: 前の series では研究者の指示で 5 本の後に加えていた。今回は 4 本がそろって major（E は直してから回す）で、直す一覧が組み直しになるため、組み直した版（round 2）に加えるのが費用に見合うと判断した。研究者に知らせる。
- 応答の保存: 5 本とも secrets-filter で変化なし（終了コード 0）、応答に出る絶対パスは一覧と接地の中だけ。記録は応答の内容を項目を落とさず写した（整形と圧縮だけ）。
- 費用: Opus 5 本（各 8.4〜12.2 万 tokens）。

## 6. 研究者に問うこと
1. 直す一覧（3 の 1〜9）を入れてよいか。
2. 節 4.6・4.7 の凍結の逐語を補足へ移してよいか（凍結の置き場の変更・逸脱として記録）。
3. 系譜の段落のための新しい文献の探索（無料の版・citation-ssot）を行ってよいか。
4. マルチレベル HMM を新しく当てるか（R1 3 の (a)）、方法と限界の記述で済ませるか（(b)）。
5. 綴りを米国式にそろえるか。

## 7. 研究者の選択（2026-12-17）
- 直す一覧（3 の 1〜9）を全部入れる。節 4.6・4.7 の凍結の逐語は補足へ移す（逸脱として記録）。綴りは米国式に。
- マルチレベル HMM: 「客観的に見て強いほう。計算の方が強いなら計算」→ メインは計算する方が強いと判断した（判断 15）。round 2 は計算と文献の探索と直しの後。
