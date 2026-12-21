# verdict — attack-me・stage `manuscript`・round 3（BRM への差し替えの縮めた版）

作成: 2026-12-22（G-GEAR・メイン）。対象物: commit `f2abb0bf`（枝 `docs/ime-brm-shorten`）。

## 1. 編集者の判定: **major revision**

- 有効な査読: R1・R2・R3 の 3 / 3（3 人とも接地に入り査読まで進んだ）、E も有効。判定を出す条件を満たす。監査役 1 本と Codex 1 本も返った。
- 推奨: R1 major・R2 major・R3 major（軽め）・Codex major。E は「直してから回す」→ Skill の 4b により major 以上。
- 甘くしない理由:
  - (i) 組み直しで立てた論の軸 "bounds"（序論・考察の第 1 段落と見出し）は、推定していない上限の主張で、考察自身の "better agreement requires other rules" と両立しない。R1・R2・R3・監査役・Codex の全員が指摘した。
  - (ii) round 2 で直した限定（「主の範囲で・主に」、評価の語の禁止、idle の言い方と並行の負荷、NTP）が、縮めたときに本文から落ちて補遺だけに残った。本文と補遺が食い違う。4 人が指摘した。
  - (iii) 抄録と結論が層ごとの区間の端（全試行の 0.000–1.000 が 8 回）で埋まり、柱の 2 つの発見を伝えない。E・R2・R1・Codex が指摘した。
- どれも新しいデータも解析も要らない（全員一致）。文の直しと本文・補遺の間の移しで直せる。
- 注入の疑い 0・捏造 0・失敗した役 0・偽陽性 0（下の 2 の判定）。

## 2. 裏取り

- 応答はサブエージェントの記録ファイルを使わず、届いた本文を `tmp/<名>.raw.md` に書いた（R1・R2・R3・監査役は要旨を保ちつつ体裁を詰めた写し、E と Codex は全文）。`scripts/secrets-filter.sh` は 6 本とも 0。応答の中の絶対パスは原稿の dir だけで、一覧の中。
- 接地の引用は査読者ごとに照らした: R1 Plant "without using external chronometry"・Giavarina "Acceptable limits must be defined a priori"・"analyzed both as unit differences plot and as percentage differences plot"（PDF の改行 "diffe rences" を正規化して一致）・Pinet "precision higher than 8 ms"／R2 Conijn "paused 36 ms longer between words in the email writing task"・Monaco "nontrivial information gains"・Crotti "results are only illustrative"／R3 Wicherts "is key"・Koo & Li "should include software information"・Gebru "the primary objective is to ensure"／E Mensh "Only the central idea of the paper"。全部在った → 捏造 0。
- 対象物の箇所: 指摘された文は全部、対象物のその位置に在った（メインが書いた文なので、`discussion.tex`・`cost.tex`・`method.tex`・`main.tex`・`declarations.tex` を開いて確かめた）。

## 3. 指摘のまとめ（Z 番号・◎ は 2 人以上の一致・分母は有効な査読 4〔R1〜R3・E〕・A = 監査役・C = Codex 別枠）

★ = 研究者の判断が要る。

| # | 指摘 | 誰 | 判定 | 直す案 |
|---|---|---|---|---|
| Z1 ◎ | 論の軸 "bounds"・考察の見出し "Validity is bounded by what can be observed" は推定していない上限の主張 | R1・R2・R3・A・C | 真 | 示したことに言い直す: アプリを問わない口の範囲では、macOS は規則で推すしかなく記録されるものは規則が定める、Windows は窓を記録する。この研究は系ごとに 1 組の規則を測った。見出しを記述に |
| Z2 ◎ | 「規則の性質であって実装ではない」が「主の範囲で・主に」を落とした・"followed those rules closely" は評価の語・"the prediction located them" は S10 の Tab に広げる（補遺 S10 の断りが消えた） | R1・R2・R3・A・C | 真 | 補遺の直した言い方に戻す。"closely" を値の参照に。「層は S6 と句読点の分割を印し、S10 の Tab は印さない。登録が挙げたものと挙げなかったものを分けていない」を 1 文 |
| Z3 ◎★ | 抄録が層ごとの区間の端で埋まり、柱の 2 つの発見（不一致は規則にある・K=10 で約 0.9）を伝えない。"thus settles neither" は値から導けない | E・R2・R1・A・C | 真 | 下の 6 の問い 1 |
| Z4 ◎★ | 結論が抄録と結果の値を全部繰り返す | E・R1・R2・C | 真 | 下の 6 の問い 2 |
| Z5 ◎ | 場面の対応表が補遺だけで、本文の S2・S6・S8・S10・S12・S13 が読めない | E・C | 真 | 15 の場面を 1 行ずつの短い表を本文に戻す |
| Z6 ◎ | 読者が道具を選ぶ手がかりが無い・示唆 (c) は自然な書字で実行できず一般化が強い | E・R2 | 真 | 示唆の冒頭に道具の選び方を 1 文。(c) を補遺 S11 の言い方（登録の判定として・公開してよいとは判断していない）に戻す |
| Z7 ◎ | 打鍵の行の時刻: 分解能（1 ms）を書かず、ログの節で「打鍵間の間隔を支える」と無条件に言う／逆に、ソフトウェアの経路では Conijn の ms 単位の差を分けられることを読まない | R1・R2 | 真 | logger の文を「注入の経路で・ms の分解能で」に。結果に分解能を 1 句。考察の比べの段落を結論の形に（打鍵の行の間隔はソフトウェアの経路で ±1 ms・USB の経路は試していない・セッションの長さは休止の閾値とは別） |
| Z8 ◎ | idle の "nothing operating the machine" が並行の負荷の記録と食い違う・限界から並行の負荷が消えた（round 2 の後退） | R3 | 真 | 補遺の言い方に戻し、限界に 1 文 |
| Z9 ◎ | 本文の方法 "never typed by hand" が補遺と Declarations と矛盾 | R3・A | 真 | "copied or computed by a script; statements that name strata are written from them" に |
| Z10 ◎ | "Figures 2 to 5"・"question 5/4"・表の見出しの "section 6.10" が縮めた本文に無い | E・R1・R2・R3・C | 真 | Declarations を直す。表の見出しは生成物なので変えず、本文で「section 6.10 of the registration」と読めるようにする |
| Z11 | 探索の結果からの「ランの長さが多くを担う」に探索の印が無い・"near chance" を平易な語に使う | R1・R2・A | 真 | 「この探索の比べでは」と値（0.902 → 0.168）。"below the registered margin of 2/K" に |
| Z12 | テキストごとの ICC と Windows の abandon の κ を本文で読まない | R2・E | 真 | ICC の範囲と κ の範囲を 1 文ずつ（値は生成済み） |
| Z13 | D11 の登録の値 0.000 ときっかけ（模擬の査読）が本文に無い | R3・A | 真 | 「登録の値 0.000 の横に値なしで」・方法の節にきっかけ |
| Z14 | §Status の "Unless marked otherwise, every analysis ... is registered" に、未登録の観測の分析・示唆・範囲の端を名指す文が標識されていない | R3・C | 真 | 1 文でまとめる |
| Z15 | ICC の model が本文に無い | R3 | 真 | "two-way mixed, absolute agreement, single measure" |
| Z16 ★ | 抄録の "in any cell" は Windows が独立でないことを伏せる | R3 | 真 | 問い 1 の中で直す |
| Z17 | 標本の大きさの基準の目標精度が本文に無い | R3・C | 真 | 「75 試行で 0.95 付近の Wilson 区間の半幅が約 5 ポイント」を 1 句（補遺の値） |
| Z18 | NTP を止めていたかを記録していないことが本文から消えた | R1 | 真 | 限界に 1 句 |
| Z19 | 考察の "none of the documented interfaces examined reports a conversion" が「アプリを問わない口のうち」の限定を落とし、観測の節と矛盾 | A | 真 | 限定を戻す |
| Z20 | 限界の near-chance の Wilson 区間に、ブロック内の依存で甘くなる向きが無い | A | 真 | 向きを 1 句 |
| Z21 | 方法の除外に `log_truncated` が無い・「いつも添える」が無条件（round 2 の後退） | A | 真 | 除外を足し、「本文か補遺で」 |
| Z22 | 結果の層の外の値にプールの印が無い・最初のプールした値に下限の断りの参照が無い | A・R2 | 真 | "pooled" と方法の節の参照 |
| Z23 | Open Practices が、抄録の最後の文の差し替え・結果の新しい小節・結論の pooled の除去を開示していない | A | 真 | 開示の文に足す |
| Z24 ★ | 結論に軸の芯を足した（round 2 #24 の研究者の決定「足さない」の逆） | A | 真 | 問い 2 の中で決める |
| Z25 | AI の宣言 "the author checked and approved it" は今は事実でない | A・E | 真 | 送る前に研究者が読む。言い方は事実に合わせる（研究者の承認の後に残す） |
| Z26 | Hylog が報告した値と比べない理由が本文に無い | R2 | 真 | 補遺の 1 文を本文へ |
| Z27 | Windows の idle の CPU（5.56）の理由が無い | R1・R2 | 真 | "the cause was not examined" |
| Z28 | D12 の「層ごとの推定が動いた」は範囲を見た後に数えたことの断りが無い | R3 | 真 | 1 句 |
| Z29 | 研究の節の構成: 復元の方法が "Results:" の見出しの下・コストとデータセットが結果と考察の間 | E | 真（中） | 第 7 節の題から "Results:" を外し、コストを短くして結果の最後に、データセットを限界の後へ |
| Z30 | 一致の限界の比例誤差・差対平均の図が無い | R1 | 真 | ★ 新しい解析になる → 問い 3 |
| Z31 | 区間を「不確かさの下限」と言うのは強い | C | 一部（登録 §6.1 の言い方） | 「登録どおり下限として読む」の形のまま。直さない |
| Z32 | 一致の組だけの長さの誤差は条件つき | C | 真 | "over the paired sessions" に "conditional on pairing" を 1 句 |
| nit | "not a criterion of privacy" の繰り返し・(a) の法・"estimates and tests no hypothesis"・コードのライセンス・題（結果の前に固めたので変えない） | R2・R3・E | 真 | 直す（題は変えない） |

Codex の別枠: Z1・Z2・Z3・Z10・Z14・Z17・Z32 は Claude の査読者の指摘と重なる。Codex だけのものは Z31（直さない）と、Windows の 2 経路の混在（既に限界に在る）、D13 の粒度の重なり（既に開示）。

## 4. 意図の監査役（A）

- 意図にあって対象物に無いもの: S10 の断り（Z2）・near-chance の向き（Z20）・`log_truncated`（Z21）・書き手の特定を判定しないこと（限界の Recoverability に 1 語）。
- 漂流: Z1・Z2・Z19・抄録の "thus"（Z3）・探索の言い切り（Z11）・プールの印（Z22）。
- 矛盾: Z9・Z21・Z24・Z23・Z25。
- 意図の側の誤り: context-B の持ち帰り 2 と outline-shortened の C2 が「よく一致し」「だから規則の性質」と評価の語と言い切りを含み、本文の漂流はそこから来た（3-3）。C2 の値も live on だけ（3-6）。→ outline-shortened を直す。

## 4b. 編集者 E の判定: 直してから回す

理由: 範囲は BRM に合い、序論は 1 頁で穴と貢献を示す。ただし抄録が層の幅の列で柱の発見を載せず、結論が値を繰り返し、場面の表が本文に無い。直しは数値の移動と要約。

## 4c. 本文の分量

- この round の対象物（`f2abb0bf`）: 本文 11,492 語（pypdf・Declarations の前まで）・雑誌の体裁 39 頁。前の round（round 2・`b8849a6a`）は測り方が違う（表紙から References の前まで約 25,900 語）。同じ測り方の比べは、提出した版（`f4fabc36`）の 31,566 語から −20,074 語。
- 直しの見込み: 結論を値なしにして −500〜600 語、抄録は同程度、場面の表と数文で +300 語前後。

## 5. 逸脱・その他

- 返った時間: E 2.3 分・R1 3.7 分・監査役 3.8 分・R3 4.6 分・R2 4.8 分（締切の中）。
- Codex: 1 回・54,758 token（メインの台帳 `C:\GSE-prototype\.codex\budget.json` に記帳。予算 800,000 の内）。入力から著者の氏名・メール・ORCID・所属・repo の利用者名を除いた。ラッパーの決まった前置き（設計相談向け）が付いた。
- 応答の写し: R1・R2・R3・監査役は、届いた本文の要旨と逐語の引用を保ったまま体裁を詰めて写した（全文の逐語ではない）。E と Codex は全文。

## 6. 研究者に問うこと（推奨つき）

1. ★ Z3・Z16 抄録: 推奨は「outline.md の抄録の選び方（層ごとの区間の端）をやめ、事前登録 §6.1 の範囲で書き直す」。§6.1 が求めるのは「区間の範囲で書く・評価の語を使わない・主の範囲の値に範囲で外した割合と全試行の値を添える」で、層ごとの端を求めてはいない。Open Practices はすでに「§6.1 を越えた抄録と結論の値の選び方は登録していない」と書く。案: 各セルのプールした recall と precision（区間つき・ブロックを無視した下限と注）・範囲で外した割合・全試行のプールした recall、不一致が規則の側にあること（主の範囲で）、K=10 と K=100 の正答率、Windows は macOS の押下を共有するので独立でないこと。外枠の規則から外れたことは Open Practices に開示する。
2. ★ Z4・Z24 結論: 推奨は「値の列をやめ、範囲を限った論と、根拠の節と、適用の範囲だけにする」。§6.1 は値を書くときの書き方なので、値を書かなければ満たす。round 2 で「足さない」とした軸の芯は、今回の研究者の言（いちばん強く出られる所に）で入れる。
3. ★ Z30 比例誤差の図（差対平均）: 推奨は「足さない」。新しい解析になり、編集部への約束（研究・データ・結論を変えない）と年末の期限に触れる。限界に「比例誤差は確かめていない」を 1 句足す。
4. 直す一覧（★ 以外の Z1・Z2・Z5〜Z15・Z17〜Z23・Z25〜Z29・Z32・nit）の承認 → 推奨: 全部承認。直さないもの（Z31・題）も承認。
5. 直した後: Step 5 では major なので次の round を回す。推奨は round 4 を回す（Opus 5 本・Codex 1 本）。ただし研究者が先に本文を読んで直しを入れるなら、その後で回す。
