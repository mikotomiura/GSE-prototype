# 次のセッション: 論文 3（MBR 版）— round 4 の直し（1 回で）→ 測る → round 5 を回す

> 作成: 2026-12-17（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。前の引き継ぎ `next-session-paper3-mbr-round4.md` の round 4 は済んだ。研究者は「直す一覧を全部・題に本人の連鎖への負けを入れる・直した後に round 5」と決めた（判断 23）。

## 入口の文

```
.steering/_handoff/next-session-paper3-mbr-round4-fixes.md を読んで、論文 3 の MBR 版の round 4 の直しから進めて。
```

## 済んだこと（一次はリンク先）

- attack-me round 4: `.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-4/verdict.md`（判定 major は 4b の規則による・R1〜R3 は minor・E は軽い直し・Codex major。第 3 節が直す一覧 1〜18・第 7 節が研究者の選択）。判断 23。対象は 562a081d（本文 7,560 語・36＋図 4＝40 頁・抄録 200 語〔to_mbr.py で 199〕）。

## やること 1: 直し（to_mbr.py の置き換えとして 1 回で）

verdict 第 3 節の 1〜18 と第 7 節。要点:
1. 主張の文（Codex ①）: 考察の第 1 段落と "What was established" の "not evidence for per-person modeling of sequence structure" を「この 3 状態 HMM を選ぶ根拠にならない／他の人で選んだ強い共有モデルを超える人ごとの上積みを示さない」に限定。本人の連鎖は「構造が予測で競えるかの点検」、強い比べは「上積みの点検」。:286 の凍結の文 "mainly because ... not because of this ratio alone" も言い換え（逸脱として判断に書く）。序論の第 4 段落を連鎖への負け → 取り戻されない → 比は記述の順に（比の留保も 1 句）。
2. 題: 本人の連鎖への負けを入れる（例 "Per-person sequence models of keystroke behavior: the gain over a shared model loses to each person's own Markov chain and is not recovered against stronger comparisons"。語は研究者に見せてから）。title page・補足の題・shorttitle を確かめる。
3. 抄録: 残りを fixed-smoothing / symmetric（post hoc）の名で呼び first/second をやめる・"the ratio of the gain to the remainder"・中央値どうしの比と分かる語・"not checked against synthetic writers"・単位。"stayed large" は 1e-2 の k=5 で 6 なので言い過ぎ（監査役 2-6）。200 語に収める。
4. 貢献 (1) の "as the stronger comparison returned little even of stable differences ..." を外す（S16 の Status・1 つの生成器・対照の限定）。
5. 対称の当て直しの地位: 限界の第 1 項に「書き手の分割もしていない」・貢献 (3) で検査とどちらの残りかを書き分け・考察 :288 に「判断に効くという位置づけは後付け（S8 (c)）・検出の限界は分からない」。
6. 多層の HMM の仮説（考察に残す）: 機構を「構造が依存を取り逃すと、持ち越す差や頻度の差が安定した個人差より大きく見えうる」に、差を植えない合成で得がほぼ 0、比べは各人の後のデータの本人の連鎖。
7. 4.4: 区間・読みの規則・α=1 の開示・τ=100 の内訳を S9 へ移し、本文は 2 つの比と「一桁以上」（判断 23 のメインの選択）。
8. 「約 1%」: 推奨 (3) の括弧は 4.7 への参照だけ。4.7 に「3e-2・固定の平滑で」。S16 の ar3 列の seed の幅は保存済みの値から出せるか確かめ、出せなければ「示していない」と書く（新しい計算はしない）。
9〜18 は verdict のとおり（経験ベイズを本文 1 か所・S17 の読みの規則の文型と "so it mostly reflects" と S14 の使い方・図 3 と表 2 のキャプション・繰り返しの整理・"as sources of the gain"・序論の第 5 段落を 2 文に・4.5 の 0.03 は生成器の平滑・3.3 に中央値の選択の理由・S8 の数え方の例外と句読点・補足の版の履歴の語・記法〔本文 3.3 の要素を細字（mbr.tex:117・今回は grep で確かめる）・S10 の C_w/C_0/D_w を太字・S16 の遷移を Π と添字 j・S17 の格子の添字〕・S10 の生成器の仕様と 2 つ目の null の較正の値・留保の書き手と S3 の検査の関係）。
- 頁は 40 ちょうど。足す分は 4.4 の移しと経験ベイズ・繰り返しの整理で埋める。
- 直したら判断 24 に書き、length-log に測った値、outline.md に MBR revision 4 を足す。直した箇所は原稿を grep して確かめてから記録に書く（判断 22 の記録の誤りを繰り返さない）。

## やること 2: round 5

round 4 と同じ作り。`round-4/make_briefs.py` を写して round-4 → round-5 に直し、古い語の検査を更新（"for the first"・"the second was unchecked"・"returned little" など直した句を依頼文に残さない）。R の stage 文と監査役の「とくに見てほしいこと」を今回の直し（主張の限定・題・抄録の名づけ・対称の当て直しの地位・多層の HMM の仮説・4.4 の移し）に替える。context-B は持ち帰り 1 を主張の限定に合わせて書き直す。引き継ぎは round 4 の各役の指摘と判断 23・24 の対応を 1 件ずつ、原稿を grep して書く。Codex は preview を研究者に見せて OK を取ってから 1 回。既知の未決の一覧に round 4 で保留したもの（4.6/4.7 を縮めない・E M2 の移しをしない）を足す。

判定の後は Step 5: R1〜R3 が minor のままで E が「回す」なら閉じて投稿の準備を推奨。

## 注意（このセッションまでに踏んだもの）

- 引き継ぎの「対応」を判断の記録から写さない。原稿を grep して書く（round 4 で 2 件の誤りが引き継ぎに入った）。
- 英文を python の heredoc で書き換えない。Edit で直す。to_mbr.py には全出力の制御文字の検査がある。
- 組みは scratchpad で: `pdflatex mbr` → `biber mbr` → `pdflatex` ×2（出力を `mbr.out` にリダイレクトしない）、補足は bibtex。7 語の並びの検査は `python paper-write/ngram7.py <mbr.tex のパス>`。
- サブエージェントの応答は tasks の output に残らない。tmp/*.raw.md に Write → secrets-filter と絶対パスの検査 → review-*.md へ。
- Codex は worktree の台帳に記帳される（本日 165,626 / 2 回・未コミット）。予算ガードは C:/GSE-prototype の台帳を読むので同じ量を足す（本日 245,915 / 3 回）。台帳を `git checkout --` で戻さない。
- 出版社の規程のページは curl で UA を装うと自動モードに止められる。規程は Chrome で照合した 12-17 の抜粋（日が変わったら Chrome で取り直す）。
- 査読者役が走っている間に対象物を書き換えない。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない。投稿先と状態を公開物に書かない。実在の個人を査読者として名乗らせない。
- 12-03 の版の数は変えない（新しい計算は事後の分析として足す）。補足へ移したものを消さない。main.tex は変えない（MBR 版だけの変更）。
- 打鍵の中身・NDJSON・書き手ごとの値・未公開の結果の数を外部の LLM（Codex を含む）に送らない。
- 有料の DB・本文は使わない。
- `git add -A`・`git add <dir>` を使わない。`.steering` と原稿の変更は push だけ（この枝は PR を出していない）。応答は日本語。★ や ⚠️ を多用しない。
