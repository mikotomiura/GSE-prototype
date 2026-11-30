# verdict（stage: manuscript・投稿した版の全体・round 6・2026-12-01 0 時台 JST）

対象: commit 064afe5a（2026-11-18 に PoPETs #55 として投稿した版の原稿）。差し替えの締切 2026-11-30 AoE（JST 12-01 20:59）。
回した理由: 研究者の依頼（2026-11-30）。round 5 の後に paper-write と attack-me が改まり（範囲の門 3 つ・投稿先の優先と一言の分類・噛み砕き・図・深さ。枝 chore/skill-venue-scope-check の版を使った）、投稿した版はそれを通っていない。
役: 査読者役 3 人・編集者 E・監査役（paper-reviewer・Opus・並列）、Codex（直列・既知の未決 16 件を添えた・run-codex-consult.sh・rc 0）。

## 1. 編集者の判定: major revision

- R1 major・R2 major・R3 major・E「直してから回す」。Codex（別枠）major。有効な査読 4/4。偽陽性 0。
- 判定の推移: round 1〜4 major → round 5 minor → round 6 major。round 6 の major は、round 5 の直しから出たものではない。新しい観点（範囲の門・噛み砕き・深さ）と、round 5 では見えなかった λ の扱いから出ている。
- 指摘はすべて文の直し・移す・まとめるで閉じる。計算が要るのは「完全に閉じるには」の補足だけ（R1-1 の λ を学習用の課題で選ぶ・Codex-1 の別の近似器・Codex-2 の一括の割り当て）で、締切の前には回さない。

### 4b. 編集者 E: 直してから回す
- 範囲の門 a（範囲の一句）・c（看板の語）・b（投稿先の論文）がどれも「言い換えが要る」。分類（データ公開の非識別化をリンク攻撃で評価する研究）は優先に入る（同じ種類 6 本以上）。fatal は無い。
- 中心の問いへの答えの型: C1 は「有る」（100.0%）、問い 4 は「有る」、粗い形（C2）は "against such a party" への答えとして「分からない」（上限が無く、探索で 48〜88 点動く）。→ attack-me Step 4 の規則で、直す順の先頭に置き、研究者に (a)/(b)/(c) を問う。E の案は (b)。試した攻撃者の値は結び付けの割合の下限なので、問いを「指標を計算できる形の中に、単純な攻撃者さえ偶然近くまで落とす形があるか」と言い直す。答えは「無い。最小 2.2% [1.4, 3.4]・偶然の 22 倍・長さだけの攻撃者」で、型は「有る」になる。
- 2b: 新規性の型は知見と脅威の枠組みで、方法は無い（related.tex 8・21 行が正直に言う）。根拠の弱い一般化は conclusion.tex 10 行 "Hiding the characters in this way did not keep the logs apart from texts held elsewhere."（測ったのは KLiCKe に当てたマスク）。

### 4c. 本文の分量
本文 11,054 語・抄録 337 語（commit 064afe5a）。round 5 の版（b5493db2）は 10,975 語・324 語（+79・+13）。本文は 12 頁目の右段まで使っていて余白はほぼ無い。読みやすさ（初めて測った）: 記号と略語 47 種・40 語を超える文 74・否定や限定が 2 つ以上の文 85。

## 2. 一致（分母 = 有効な査読 4: R1・R2・R3・E）

| # | 指摘 | R1 | R2 | R3 | E | 監査 | Codex | 裏取り |
|---|---|---|---|---|---|---|---|---|
| A | 抄録と序論の第 1 段に privacy・linkage・de-identification の語が無い（1 頁目は序論第 4 段の 1 回）。CFP "The first page must clearly state…" | nit | minor | major | major M1 | — | 不同意（明確と判定） | 真（grep: 抄録 0 回・1 頁目 1 回） |
| B | PoPETs の論文の引用 0 本（Hanisch et al. 2024・Powar & Beresford 2023 ほか） | major | minor | minor | major M2 | — | major 3（Anonymeter 2023） | 真（references.bib 34 件中 0・Anonymeter は OpenAlex で実在を確認） |
| C | 見出しの 14.3% と §7.3 の「R7(0.25) dominates R3-u」が λ = 8 のときだけ成り立つ（登録の λ = 4 で 51.2% > 36.0%） | major・minor | major | major | — | — | — | 真（results.tex:152-154・main-1000 R3-u 36.0） |
| D | 抄録と序論で未定義の語（registered lighter penalty・segment values coarsened to four・process measures・dominated） | minor | minor | nit | major M4 | 1-2 | — | 真 |
| E | 序論 50–52 行の "raised these to 62.3\% and 48.2\%" の対応が逆 | minor | nit | — | — | 2-1 | — | 真（事実の取り違えとして読める） |
| F | 教室の規模（N = 10）の値が要約に無い（長さだけで 61.6%・測度を残す形はどれも 51〜57% 以上） | major | major | — | — | — | — | 真（main-10.tex） |
| G | 結び付いたときの害が抽象的・書く道具（threat-model.tex:111-112）が 1 頁目に無い | — | major | major | （M1） | — | — | 真 |
| H | 繰り返し（§7.2⇔§8.3 の同じ文・値の組が 7 か所・not bounds が 6 か所ほか）と記号 47 種 | (d) | minor | (d) | minor m1・M4 | — | (d) | 真 |

1 人だけ（すべて真と確かめたもの）:
- 監査 2-2: マスクの「every log / no log / every essay」は抽出した 500 人の値で、全員（4,992 人）では 99.9%（all-writers.tex）。
- 監査 2-3: 登録に無い "below 40\%"（results.tex:87・discussion.tex:61・66）が protocol.tex:13 "not thresholds" と食い違う。
- 監査 2-4・2-5: "standard process measures"（introduction.tex:35・ethics.tex:65）は自前の式（Inputlog と照合していない）。"median correlation" の断りが抄録に無い。
- 監査 2-6: discussion.tex:30-32 "On the coarse forms, the registered full-text attackers were weak" が 3 形に限っていない。2-8: 結論に "under our reading" が無い。
- R3: 引き継ぎ m3 が未解消（results.tex:75-77 の全員の 0.65% は λ = 8 の A2 なのに λ = 4 の文の直後）。protocol.tex:170-172 の 5 件目の逸脱が「再開のせいで R7 が抜けた」と読める。ethics.tex:4 "As a safeguard" が審査に近いものと読ませる。主催者への通知（引き継ぎ・研究者の判断で保留中）を major で再掲。抄録の ENJA に件数が無い（76 本）。
- R1: 主の λ = 8 は学習用の課題で選べたのに固定で、§3.5 の「攻撃者に不利な仮定」に無い。開いた世界の 0.502 を「見分けられない」と読ませない文が無い。精度の多くは毎回当たる書き手から（explore-tail: R7(0.25) で 13.4%）。逸脱の参照先（app:exploratory → app:checks:deviations）。スコアを落とす形・課題を知る攻撃者の仮定。
- E: M5 差分プライバシーの値が本文に無い（protocol.tex:154 の列挙だけ・付録には 11 か所）。記号の二重の意味（p は attackers.tex:34 の群の大きさと :43 の抑制の確率・w は R3-t と R4）。図 1 の題に主張が無い。問い 4 の動機。付録へ移せるもの（data.tex 45–50・§6.8 の逸脱の段・attackers.tex 42–47・threat-model.tex 31–34）。
- R2: 得点との関係の「0.1 を超えて」に区間が無い。§8.3 が記号に依る。
- Codex: (1) 効用の近似器が R2 の位置の列を使わない（results.tex:147）ので「R3 dominates R2」は近似器に条件づく。(2) 同じ公開の中の記録を一括で割り当てる照合（1 対 1）を評価していない（threat-model.tex:128 は 1 つの記録）。

## 3. 裏取り
- 接地の引用: R1（narayanan・stadler・rocher〔合字 ﬁ を除いて一致〕）・R2（borgman・hanisch）・R3（arp・kohno）・E（cfp27・authors-2027・mensh）を本文で照らし、全件在った。捏造なし。
- 原稿側: 上の表と一覧の位置を開いて確かめた（introduction.tex:50-52・all-writers.tex・results.tex:87/147/152-154/75-77・discussion.tex:61/66・protocol.tex:13/154/170-172・ethics.tex:4/65・attackers.tex:34/43・main-10.tex・main-1000.tex）。
- 応答の保存: 7 本とも secrets-filter rc 0・応答に絶対パスなし。

## 4. 直す順（案・すべて締切前に文で直す）
1. 深さ（E M3・研究者に問う）: 粗い形への答えを「下限」として言い直す (b)。抄録・序論・結論の但し書きの 3 層を畳む。
2. 範囲の門（A・B・G）: 抄録の第 1〜2 文に privacy と linkage の語。序論の害の文を第 1 段の末尾へ上げ、書く道具の例を 1 文。PoPETs の 2〜3 本（Powar & Beresford 2023・Hanisch et al. 2024・Anonymeter 2023）を related と §3.5 に。
3. 事実の取り違え（E・監査 2-2・R3 m3・逸脱の文・参照先）: 序論の値の対応、"every log" を 500 人に限る（全員 99.9%）、0.65% に λ = 8、5 件目の逸脱の文、参照先。
4. λ（C・R1-1）: §7.3 の支配を λ = 8 に限り、λ = 4 で逆転すると書く。§3.5 の不利な仮定に「λ を学習用の課題で選ばなかった」を足す。
5. 教室の規模（F）: 抄録か結論に N = 10 の値を 1 句。
6. 事後の切りと言い換えの漂流（監査 2-3〜2-8）: below 40% を値の列に、standard を外す、median correlation に断り、§8.1 を 3 形に、結論に under our reading。
7. 噛み砕き（D・E M4）: 抄録の未定義の語を日常語に、p と w の二重の意味、図 1 の題を主張に。
8. 頁を空ける（H・E m2）: §7.2⇔§8.3 の同じ文、§8 冒頭、"not bounds" の重複、data.tex 45–50・§6.8 の逸脱の段の一部・attackers.tex 42–47・threat-model.tex 31–34 を付録へ。
9. 小さな直し: DP の 1 文（E M5）、ENJA の件数、safeguard の語、問い 4 の動機、Codex の 2 点を限定の 1 句ずつ（近似器に条件づく・一括の割り当ては評価していない）。
10. 研究者に問う: 主催者への通知（R3・判断 91・94・96 で書かないと決めた事項）。

## 5. 逸脱・注入
- 注入の疑い: 無し（7 本とも）。
- 依頼文は「依頼文のファイルを読め」の形で渡した（Skill のひな形の全文を prompt に貼る形ではない）。中身は brief-*.md のとおり。
- E の依頼文は枝 chore/skill-venue-scope-check の attack-me（見ること 1〜10）から作った。本線の作業ツリーの attack-me は 1〜6 の版。

## 6. 研究者に問うこと
- 差し替えるか・直す範囲。
- 深さの答えの型: (b) 下限として言い直す（推奨）/ (a) 計算を足す（締切に間に合わない）/ (c) 投稿先の見直し。
- 主催者への通知の書き方。
