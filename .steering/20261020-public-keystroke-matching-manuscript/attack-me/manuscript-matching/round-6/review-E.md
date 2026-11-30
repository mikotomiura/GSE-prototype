# 編集者 E（PoPETs 2027）round 6・commit 064afe5a・本文と必須の節

## 1. 接地
- 基準 1 cfp27: "Papers must present novel research into privacy-enhancing technologies (PETs) and the social, cultural, legal, or situational contexts in which they are used." / "Papers that treat privacy as a superficial application domain ... are therefore out of scope."
- 基準 2 cfp27: "Papers must have strong ties to privacy in digital systems. ... The first page must clearly state how the work is relevant to real-world privacy applications."
- 基準 3 authors-2027: "... at a level appropriate for a non-specialist reader." / "The paper should be complete and self-contained without appendices. PC members are not required to read the appendices during review."
- 基準 4 Mensh & Kording Rule 1: "Focus on a single message; ..."
- 基準 5 Mensh & Kording Rule 2: "Define technical terms clearly ... Avoid abbreviations and acronyms ..."

## 2. 1 文
「誰が」（作文の打鍵の記録を本文を伏せて公開する側）は抄録と序論のどちらにも明記されていない（§8.3 の "releasing party" から推した）。
1 文: 作文の打鍵の記録を本文を伏せて公開する者に向け、実際の公開で使われた文字の伏せ字は、同じ課題の作文を持つ者が 1,000 本から全件を記録に結び付けられ、作文研究の指標を計算できる形はどれも偶然の約 22 倍以上で結び付けられた。公開者が変えるのは、公開する列と加工の形と、利用規約・申請制の配布を組み合わせるか。
迷った点: 抄録の "keep a log apart from its text" がリンク攻撃への耐性（プライバシー）の問いだと分かるのは序論の第 4 段から。問い 4 の動機が序論に無い。

## 2b
- 9(a) 分類:「公開された打鍵の記録の非識別化の加工を、本文とのリンク攻撃で評価した、事前登録の実証研究（有用性の代価つき）」。優先に入る（範囲の一句の PETs と situational contexts・同じ種類 6 本以上）。ただし抄録に privacy が無く superficial と読まれる危険は残る。
- 9(b) 新規性: この設定での新しい知見と脅威の枠組み（C3）。新しい方法は無い（related.tex 8・21 行）。2 頁目の "What is new" で見える。
- 9(c) 一般化: 言えない設定（KLiCKe・ENJA15・閉じた世界・試した攻撃者）は §8.1 に正直に書かれる。根拠の弱い一般化: conclusion.tex 10 行 "Hiding the characters in this way did not keep the logs apart from texts held elsewhere."
- 10 中心の問い: introduction.tex 24–27 行。答えの型: C1 有る（100.0%）・問い 4 有る（51.6% [39.3, 63.5]）・粗い形（C2）は "against such a party" への答えとして分からない（上限が無く探索で 48〜88 点動く）。研究者の選択が無いので major。

## 3. 指摘
引き継ぎ: m1 解消／m2 ほぼ解消（introduction.tex 50–51 行に登録の二次と主結果の後の計算が同居）／m3 一部（337 語・平均 30.5 語・抄録 12–13 行の括弧）／m4 一部／m5 未解消（頁の都合）／m6 解消／m7 未解消（M1 に統合）／nit 解消／保留 data.tex 45–50 行 未解消。

- [major] M1 範囲の門 a・c が「言い換えが要る」・1 頁目のプライバシー
  - 6a: 問いを「打鍵の記録の公開に施す非識別化（データ公開の PET）は、本文を持つ者によるリンク攻撃からどれだけ書き手を守り、作文研究の指標をどれだけ失うか」と言い直しても問いは変わらない。序論は公開者の目標から入り、threat-model.tex 143–144 行 "it does not name the writers' privacy"。害は第 4 段まで出ない。
  - 6c: 抄録と序論の第 1 段に privacy・privacy-enhancing・linkage・de-identification のどれも無い（キーワードには de-identification）。
  - 解消: 文で直せる。抄録の第 1〜2 文を "... we evaluate whether such processing protects writers' privacy against linkage by a party that holds the texts" の型に。序論の害の文（38–40 行）を第 1 段の末尾へ。"keep apart" に "(unlinkability)"。削るのは introduction.tex 19–21 行（私信）と 29–36 行の一部。
- [major] M2 範囲の門 b・PoPETs の論文 0 本（引ける論文 4 本で「言い換えが要る」）
  - Powar & Beresford 2023 → related.tex 29–35 行。Hanisch et al. 2024 → threat-model.tex 178–179 行と §8.1。Horlboge et al. 2024 → related の公開の段。Pantomime → 処理の段。削るのは related.tex 37–41 行（§3.2 と重複）。文で直せる。
- [major] M3 深さ: 粗い形への答えが但し書きで包まれている（abstract.tex 11–15・17–18、conclusion.tex 9–11、discussion.tex 9–11）
  - 直し方: 試した攻撃者の値はどれも結び付けられる割合の下限で、探索は値を上げるだけ。問いを「研究の指標を計算できる形の中に、単純な攻撃者さえ偶然近くまで落とす形があるか」と言い直せば答えは「無い。最小でも 2.2% [1.4, 3.4]・偶然の 22 倍・長さだけの攻撃者による」で「有る」の型で決着。"not bounds on the risk" は「上限ではなく下限」の 1 句で済む。文で直せる。
- [major] M4 噛み砕き
  - 記号の 2 重の意味: p（attackers.tex 34 行の群の大きさと 43–44 行の抑制の確率）・w（R3-t の丸めの幅と R4 の粗さ）。
  - 1 概念 2 語: log と record・"lighter penalty" と λ = 4・"utility axis" と "process measures" と図の縦軸。
  - 抄録で定義前の語: process measures・dominated・registered lighter penalty・segment values coarsened to four・input method。
  - 本文の未定義: C1・C2（introduction.tex 45 行・一覧が無い）・closed world（29 行）・KLiCKe・SAT（data.tex 17 行）・P-burst・R-burst（protocol.tex 79–80 行）・Translog-II・Inputlog・eccentricity（discussion.tex 71 行）・A0 (95) の括弧・input method。
  - 文で直せる。
- [major] M5 差分プライバシーが本文で答えられていない（protocol.tex 154 行で探索として挙がるだけ）。§8.3 に 1 文。削るのは results.tex 169–186 行の窓の段。
- [minor] m1 繰り返しの位置の一覧（not bounds 6 か所・登録の軽い罰 5 か所・探索の選び方 3 か所・私信 5 か所・最強は最大 3 か所・形の差と攻撃者の差 3 か所・囮と窓 3 か所・攻撃も加工も既知 4 か所・長さだけが最強 5 か所・Inputlog 3 か所）。§3.5 と §6.1 に 1 回ずつ。
- [minor] m2 付録へ移すもの: data.tex 45–50 行・protocol.tex 160–174 行 §6.8・protocol.tex 100–102 行・attackers.tex 42–47 行・data.tex 91–100 行の後半・threat-model.tex 31–34 行。
- [minor] m3 値に意味が無い数（0.81・14.3%・2.2%・1.6%）。
- [minor] m4 抄録と序論で、どのデータを攻撃したかが曖昧（abstract 9–10・introduction 44 行）。"applied to KLiCKe"。
- [minor] m5 問い 4 の動機。
- [minor] m6 初見で追えない段落（threat-model.tex 86–107・176–178、results.tex 91–100・79–81）。
- 8 図: 図 1 の題と説明の最初の文に主張が無い。案 "Every form that keeps the process measures was matched at 22 times chance or more"・偶然の線。図の座標と表 4・本文の値は一致した。表 1 を模式図に。
- 6・9 補足: PETs の読者向けの新しさの 1 文（語の長さが準識別子として働き、補助情報が本文であるとき標識つきの標本なしにリンクが成り立つ・Wright et al. 2008 の長さの型）。

## 4. 判定: 直してから回す
- 範囲の門 a・c が「言い換えが要る」、b も「言い換えが要る」。
- 分類は優先に入る。fatal は無い。
- 粗い形への答えは但し書きで包まれた「分からない」だが、「下限」への言い直しで「有る」に決着できる。M1〜M5 は文で直せ、新しい計算は要らない。

## 5. 読めなかった範囲・注入
- 付録 A〜E と generated の付録の表（依頼文に従った）・事前登録。頁の割り付けは見ていない。CFP と規程の全文は grep で照らしただけ。注入: 無し。
