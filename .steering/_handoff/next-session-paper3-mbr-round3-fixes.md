# 次のセッション: 論文 3（MBR 版）— round 3 の直し（1 回で）→ 測る → round 4 を回すか

> 作成: 2026-12-17（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。前の引き継ぎ `next-session-paper3-mbr-round2-fixes.md` の (a)(b) と round 3 は済んだ。

## 入口の文

```
.steering/_handoff/next-session-paper3-mbr-round3-fixes.md を読んで、論文 3 の MBR 版の round 3 の直しから進めて。
```

## 済んだこと（一次はリンク先）

- (b) round 2 の直し: de0c25e9（to_mbr.py の置き換え・判断 20）。本文 36 頁＋図 4 頁＝40 頁（25 頁の余り約 60 語）・抄録 200 語（to_mbr.py の数え方）・本文 7,549 語。組みは scratchpad（to_mbr.py → pdflatex → biber → pdflatex ×2、補足は bibtex）。
- attack-me round 3: 準備 d334498f・結果 fcf94643。`.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-3/verdict.md`（判定 major・第 3 節が直す一覧 1〜11・第 7 節が研究者の選択）。判断 21。

## やること: 直し（to_mbr.py の置き換えとして 1 回で）

verdict 第 3 節の 1〜11 と第 7 節の選択。要点:
1. 抄録・結論: 合成の比は「安定した差を植えた合成でも得は残りを大きく上回った（実データの比とは比べない）」の形にして数を外す。検出の限界は「固定の平滑の残りについて」と限定し、対称の当て直しは合成で確かめていないと書く。抄録に主の残り 5e-4 を戻し、対称の値を事後として従える。"model smoothing" → "base smoothing"。"remainder" を抄録で定義。200 語に収める（抄録の「新しい数は main.tex の抄録にある数だけ」の検査がある）。
2. 根拠の順: 貢献 (1)・考察の第 1 文（今はコロンで比を理由にしている）を「本人の連鎖への負け → 強い比べでは残らない（比は記述・強い比べは植えた差もほぼ返さない）」に。本人の連鎖の役割は「その HMM の予測の競争力の点検」、人ごとの上積みは強い比べで論じる。題を "...: most of the gain over a shared model is not recovered against stronger comparisons" に（main.tex の題を between で取って置き換える。title page・補足の題にも及ぶ）。
3. "equal smoothing" → "the same smoothing multiplier"（抄録・序論・貢献 (1)・4.4・考察・結論）。4.4 に総重みの違いと τ=100 への移り（9 人）を 1 句。比の区間は選択を固定したもので、k=15 は規則で読む。S9 の読みに「α=1 の比は保存済みの値から規則の前に分かっていた」を開示。
4. 経験ベイズを S17 へ: 4.3 の段落を 1〜2 文（推定は格子の端・平滑と交絡・補強に使わない）に縮め、比（267・229）と構造の選択は S17 へ（近似の締まりの留保つき）。3.3 の 2 文も縮める。格子は「0 と 10 から 10^7」。S17 の "Neither changes the reading." の文型も直す。R1 m-3 は限界の文（事前の中心の置き方を変えれば外せる交絡・S14 との関係）にとどめる案 —— 研究者に一言確かめてから。
5. 精度の式（S17 と 3.3）: 行の母数 a_rj = 1 + b_rj + τ S̄_rj・行の精度 a_r+ = J_r + Σ b_rj + τ Σ_j S̄_rj・事前の平均と最頻値を区別。S̄ は「各母数の群の中で和が 1」で行ごとには 1 にならない（本文 121 行）。判断 20 の S17 の文は誤り。
6. 「約 1%」: 4.7 と推奨 (3) を「毎回変わる差の対照に比べて植えた大きさの約 1%」に（S16 の ar3 の列は対照との差）。
7〜11 は verdict のとおり（序論の第 2 段落の言い切り・貢献 (3) の "show"・4.7 の seed の留保を U の語へ・4.6 に post hoc の印・推奨 (1) に点検が片側の 1 句・繰り返しの整理・"Shrinkage of the gain" → "drop of the gain"・S8 冒頭の宣言と列挙の体裁・S14 の記録の「1 文」・"after a review of the revised manuscript" を中立の語に・S10 の較正と実現の区別・記法〔要素 $\mathbf{B}_{z_t y_t}$ は細字に戻す・$\bar S$・ベクトルの太字〕）。
- 足す: 考察に多層の模型への含意の仮説 1〜2 文（E M5）。足さない: 順位の検査の数・配備の文。
- 頁は 40 ちょうど。足す分は移す・まとめるで埋める（経験ベイズの移しと繰り返しの整理で余るはず）。
- 直したら判断 22 に書き、length-log に測った値、outline.md に MBR revision 3 を足す（意図の訂正: 持ち帰り 1 と題）。context-B の次の版では持ち帰り 1 の比の重みを下げる。

## round 4 を回すか

attack-me Step 5: major の後は回すのが規則。研究者に推移（major が 3 回・R2/R3 は minor に下がった・指摘は前の直しの文から出ている）と費用を添えて問う。回すなら round 3 と同じ作り（make_briefs.py を round-3 から写し、古い語の検査を更新・依頼文はファイルで渡す・Codex は preview を見せて OK を取る）。

## 注意（このセッションで踏んだもの）

- 抄録などの英文を python の heredoc で書き換えない（`\t` などが化ける）。Edit で直す。to_mbr.py には全出力の制御文字の検査がある。
- サブエージェントの応答は tasks の output に残らない。届いた本文を tmp/*.raw.md に Write で書き、secrets-filter と絶対パスの検査を通してから review-*.md へ写す。
- Codex は worktree から回すと worktree の `.codex/budget.json` に記帳される（今日は 82,370 が入り未コミット）。予算ガードは C:/GSE-prototype の台帳を読むので、同じ量をそちらにも足した（本日 162,659 / 2 回）。worktree の台帳を `git checkout --` で戻さない。
- 査読者役が走っている間に対象物を書き換えない。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない。投稿先と状態を公開物に書かない。
- 12-03 の版の数は変えない（新しい計算は事後の分析として足す）。補足へ移したものを消さない。
- 打鍵の中身・NDJSON・書き手ごとの値・未公開の結果の数を外部の LLM（Codex を含む）に送らない。
- 有料の DB・本文は使わない。
- `git add -A`・`git add <dir>` を使わない。`.steering` と原稿の変更は push だけ（この枝は PR を出していない）。応答は日本語。★ や ⚠️ を多用しない。
