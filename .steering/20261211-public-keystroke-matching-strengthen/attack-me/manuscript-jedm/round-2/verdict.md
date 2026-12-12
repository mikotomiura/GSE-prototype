# verdict（stage: manuscript・JEDM 版・round 2・2026-12-12）

対象: commit dd636a87 の `manuscript-jedm/`（本文 12,922 語・抄録 300 語・74 頁）。役: R1〜R3・E・監査役（paper-reviewer・Opus・並列・依頼文は brief-*.md を読ませる形）、Codex（run-codex-consult.sh・5 本の後に直列・既知の未決 10 件を添えた・rc 0）。逸脱: なし（応答はサブエージェントの記録から最後の報告を台本で抜き出して保存した。監査役の分は手で写した版と空白を除いて同一）。

## 1. 編集者の判定: major revision
- R1 major（軽い）・R2 major・R3 major・E「直してから回す（直しは軽い）」。Codex（別枠）major。有効な査読 4/4。偽陽性は Codex の 1 件の一部だけ。
- E: 範囲の門 a・b・c はすべて「通る」（round 1 は a・c が言い換え要）。分類は "comparative analyses" に入る。中心の問いの答えは「有る（大きさと区間つき）」。fatal なし。
- 判定の推移: round 1 major → round 2 major。round 1 の指摘の多くは解消（R1 は 11 中 9 解消、E は 12 中 9 解消・3 一部）。今回の major の多くは round 1 の直しから出た（見出しの数を「全指標 0.05 以内」に絞った直しが、1 回の雑音の実現の最大値に立つ・表 7 と §9.3 が古い基準のまま・付録の隣接の定義を足した直しが序論と食い違う・付録へ移した R-DP の値が本文から辿れない）。

### 4c. 本文の分量
本文 12,922 語（commit dd636a87）。round 1（227d921d）の 13,078 語から −156 語（−1.2%）。直し 1〜7・9 の後の 14,431 語から直し 8 で −1,509 語。

## 2. 一致（分母 = 有効な査読 4: R1・R2・R3・E）

| # | 指摘 | R1 | R2 | R3 | E | 監査 | Codex | 裏取り |
|---|---|---|---|---|---|---|---|---|
| A | 見出し「ε = 1 から全指標 0.05 以内」は点推定の雑音 1 回の最大値（表 5 の Largest・判定に使わない量）で、4 課題の平均。論文自身の近似 s ≈ 8.9k/(nε) では、全 10 指標が 0.05 以内に入る確率は約 2 割 | major M1 | major N1 | major | (M-c) | 1-A | — | 真（appendix-withhold.tex 211 "The noise is drawn once for the point estimate"・withhold.tex 169 の Largest の注）。確率の見積もりは査読者の概算 |
| B | 表 7・§9.3・図 4 の題は ε = 0.5（中央値 0.1）で、抄録・C2 の ε = 1（全指標 0.05）と食い違う。ε = 0.5 では 1 指標の符号が変わる | minor m6 | major N2 | major | major M-c | 2-E | — | 真（discussion.tex 63・85） |
| C | 序論の DP の説明（加える・除く）と付録の隣接（置き換え・人数は公開）が食い違う | minor m1 | — | major | — | — | major 1 | 真（introduction.tex 42・appendix-withhold.tex 53） |
| D | 繰り返しと分量（同じ要約が C2・§8.4・§9 の冒頭・§10・抄録に。§8 は 2,642 語で最長） | (d) | minor N5 | (d) | major M-a・M-b | — | (d) | 真 |
| E | 書き手ごとの DP の「lost」は試した仕組みと補正の推定量に依る（序論 50 行が一般化） | minor m4 | — | carryover 7 未解消 | — | — | — | 真（introduction.tex 50） |
| F | Kendall の τ_a を同順位の多い得点に使い sin(πτ/2) で写す | minor m5 | — | nit | — | — | (1 の中) | 真（appendix-withhold.tex の τ = S/M_p） |
| G | 全称に読める一般化（抄録 "Every form of processing"・題 "Does Not Prevent It"・§2 の "the lesson is"） | minor m3 | — | carryover 1 一部 | major M-d | — | — | 真。題は研究者の保留（既知の未決 1） |
| H | DP の新しさが EDM の読者に見えない（"WHAT IS NEW." が §7 だけ・C2 は感度から予想できる） | — | — | (c・f) | major M-e | 1-1・1-B | (f) | 真（related.tex の WHAT IS NEW の段） |

1 人だけ（すべて真。Codex は別枠）:
- R1: 記録ごとの最悪の場合が本文に無い（carryover 4・既知の未決 8）。付録へ移した R-DP の値（48.8%）が本文から辿れない（直し 8 で生じた）。抄録の回帰の文を「雑音つきの相関から計算した」に限る（既知の未決 9 の言い方の側）。命題 1 を集計の公開に当てる文は DP の定義そのものに。
- R2: 出す前の検査に「判定できない」の結末が無い・公開するコードでは公開する側が回せない・課題が 1 つの公開での学習の代わり（N3・major）。抄録の "students" と MTurk の成人（N4）。本文に未定義の "harm (b)"（N6・直し 8 で付録へ移した定義の残り）。10 指標を別々に出すと ε は 10 倍、を図 4 の題か表 7 に（N7）。プログラミングの打鍵の記録（carryover 9）・overfull 12（carryover 11）は未解消。
- R3: B(ε, N) → B(2ε, N) の変更が付録の証明の段にしか無い（本文は「基準は計算の前にコミット」とだけ）。分析 10 の同時区間の "conservative" は向きが逆（Bonferroni 320 セルで片側 7.8×10⁻⁵、2,000 回の端は約 5×10⁻⁴ の分位。defense.py の ci_level は np.quantile で端の内側に収まる → 区間は狭い側）。§7.2 の 2/N の読みが探索の攻撃者の値（R4(8) N = 10 で 30.3%）と食い違う。§6 の状態の文が §8 の 4 分析を数えない（protocol.tex 20）。分析 12 の「コーパスの値を見る前」は分析 9 の後なので言い直し。22 倍は点推定（下端 14 倍）・「computable」の定義が本文に無い。2/N の読みは周辺区間と明記。
- E: 初出の未定義の語（R-burst・δ・zCDP・distance correlation・quantile gradient boosting・sin の理由・抄録の ε）。表 6 の判定の記号 M と攻撃者 M1・M2・M4 の衝突・M3 が無い。§9.3 の手順を独立の小節に。結論の「管理下の提供がよい」は測っていない手段（根拠の型を 1 句）。図 2 に長さの攻撃者の参照線。
- 監査: 命題 2 の "Several such values add up"・"cannot be kept apart" が証明を超える（2-2・2-3）。§9.3 "any other value that the holder can estimate" は書き手ごとの指標そのものを排除する（2-A）。"points to the text" に強さ（|ρ| ≈ 0.36 で 2 倍）が無い（2-B）。抄録・結論の「保証つきで出せる」に人数の但し書きが無い（2-C）。表 7 の "or other quantities" は試していない（2-D）。§9 冒頭に探索の印が無い・§9.4 "did not keep per-writer values"（2-F）。"re-identification" を自分の結果に使う（2-G・withhold.tex 273）。抄録で「下限」と ε = 0.25 の「証明」が区別されない（3-A）。序論 "We explain why … fall short" は一部の説明（3-B）。課題ごとの誤差の数え方は分析 11 の実行の後・値を読む前のコミット（3-E・本文の「計算の前」と厳密には合わない）。3-C は context-B の私の書き誤り（分析 11 は集計の形）。
- Codex: 命題 1 の "whatever else the attacker knows" は事前確率が一様である前提が要る（真）。加除の隣接では同じ公開物の 2 人の入れ替えが 4 操作になる、の部分は偽陽性（本稿は置き換えの隣接）。上下限・補完値に入る他の課題の書き手には、候補の中の保証しか言えない（真・一部。本文は「候補の中で成り立つ」と限るが、他の課題の書き手への保証が無いことは書いていない）。条件つき順位は指標間の依存を消さない（一部真。線形の攻撃者が相関を扱い、判定は「判定不能・保証なし」）。DP の順位相関・copula の公開の先行例（PMC4232968）との比較。

## 3. 裏取り
- 接地の引用: R1（narayanan・stadler・rocher）・R2（borgman・hanisch・edwards）・R3（arp・dwork・kohno）・E（jedm-about・mensh）を本文で照らし（空白と行末のハイフンをならして）全件在った。捏造なし。
- 原稿側: introduction.tex 42・50、appendix-withhold.tex 17・21–22・36–38・53・120・211、withhold.tex 39–46・142・169・273、discussion.tex 8・63・69・85、protocol.tex 20、abstract.tex 8・16、conclusion.tex 14、experiments/…/scripts/defense.py 333–342 を開いて確かめた。
- 応答の保存: 6 本とも secrets-filter rc 0。応答の絶対パスは一覧・tmp/sources・carryover・context-A の中だけ（Codex は 0 件）。
- 注入の疑い: なし（6 本とも）。

## 4. 直す順（案）
1. 研究者に問う（設計の判断）: A の見出しの数（コミットした判定〔中央値 D と同時区間〕に書き換えるか、雑音を引き直した分布で「全指標 0.05 以内に入る割合」を新しく数えるか）。題の一般化（E が major に上げた・既知の未決 1）。
2. 見出しと持ち帰りの数を 1 つに（A・B・監査 1-A・2-C・2-E）: 抄録・C2・§8.4・§9.3・表 7・図 4・結論を同じ基準と ε に。課題ごとの誤差（ε = 2 から 0.1 以内）を同じ文に。10 指標を別々に出すと 10ε（R2 N7）。
3. DP の定義と保証の範囲（C・Codex）: 序論と §8.3 を置き換えの隣接に。命題 1 の「一様な事前確率」を前提に明記。上下限・補完値に入る他の課題の書き手への保証は無いと 1 句。τ_a と同順位（F）。B(2ε, N) への変更を本文に 1 文（R3）。"conservative" を直す（R3）。
4. 一般化を測った範囲に（E・G・監査 2-A・2-B・2-D・2-F・2-G・3-B・R1 m7）: 序論 50 行を「試した仕組みで」、"Every form we tried"、"any other value" を「得点と、本文から強く推定できる値」に、"or other quantities" を消す、"re-identification" を "the link" に、"We explain why" を「一因を」、§9.4 を "was not shown to keep"、抄録の回帰の文を「雑音つきの相関から計算した」に。
5. 移す・まとめる（D・E の M-a）: §9 冒頭の段を消し §9.1 から、§8.4 を縮める、C2 を 5〜7 行に、§6.7 の 8 件の列挙と §6.8 の登録の段を付録・データの節へ、§8.2 の判定の規則の細部・§8.3 の回帰の条件・distance correlation を付録 G へ。表 4 の行を減らすかは見送り（事前登録の主表）。
6. 新しさ（H）: "WHAT IS NEW." に §8 の新しさ（約 1,200 人・125 人で保てない・得点で 4.4 → 31.2 倍）を 1 文、C2 の第 1 文をその量に。Codex の先行例（DP の順位相関）を citation-ssot で読み、関連研究に 1 文。
7. 小さな直し: 出す前の検査に「判定できない → 申請者に条件つき」と課題が 1 つのときの代わり（R2 N3）、抄録の writers を crowdsourced adult に（N4）、"harm (b)" を消す（N6）、R-DP の値を §7.2 の探索の段に 1 文（R1）、§6 の状態の文に §8 の 4 分析、分析 12 の言い直し、22 倍の下端と computable の定義、2/N は周辺区間と明記、§7.2 の 2/N の読みを「事前登録の攻撃者に対して」に限る、未定義の語に 1 句・表 6 の記号、命題 1 を集計に当てる文、§8 冒頭の「計算の前」に課題ごとの数え方の時刻の但し書き。
- 未解消のまま（研究者の保留・既知の未決）: 題の後半、主催者への通知、記録ごとの最悪の場合の本文への移設、回帰の DP の代替、プログラミングの記録、overfull 12、匿名の repo の更新（予定）。

## 5. 研究者に問うこと
A の見出しの数の扱い（新しい計算をするか）、題の一般化（E が major）、直す一覧（2〜7）の承認。

## 6. 直しの記録（2026-12-12・判断 22・23）
- 1（研究者の判断）: 題を過去形に（eee5d7eb）。分析 13 を足した（手順 f31ba62d・台本 ad3b5936・/cross-review の直し 053de0ec・実行 eefdd4cf）。
- 2（A・B・監査 1-A・2-C・2-E・R2 N7）: 抄録・C2・§8.3・§8.4・§9.3・表 7・結論を中央値 D と同時区間（ε = 1 で 0.020 [0.006, 0.050]）と分析 13 の割合（全 10 指標が 0.05 以内は ε = 1 で 21%・ε = 2 で 92%）に揃えた。課題ごとの誤差は「ε = 2 で約半分・ε = 4 でほぼ常に」。10 の 1 指標の公開は 10ε を表 7 と §8.3 に（23034155）。図 4 の題は未（直し 7 と一緒に）。
- 3（C・Codex・F・R3）: 序論の DP を置き換えの隣接に、命題 1 に一様な事前と B(2ε) への変更、他の課題の書き手への保証なし、τ_a と sin の理由（23034155）。分析 10 の区間は「名目より狭い」（b6941ffc）。
- 4（E・G・監査 2-A・2-B・2-D・2-F・2-G・3-B）: "Every form we tried"・"We explain why" を消して「一因」・"any other value" を Proposition 2 の強さの文に・"or other quantities" を消す・re-identification を the link に・§9.4 "was not shown to keep"・§9 冒頭に exploratory・抄録の回帰を「雑音つきの相関から計算した」・students を people に（23034155）。
- 5〜7: 未（引き継ぎ `_handoff/next-session-public-keystroke-matching-attack-me-r2-fixes-part2.md`）。
