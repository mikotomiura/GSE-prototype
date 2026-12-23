# 次のセッション: 論文 3 を JoWR の様式へ移す（判断 31 の後）

> 作成: 2026-12-23（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。
> 前の引き継ぎ `next-session-paper3-mbr-response.md` は済んだ（MBR は desk reject・判断 30）。

## 入口の文

```
.steering/_handoff/next-session-paper3-jowr-conversion.md を読んで、論文 3 を JoWR の様式へ移して。
```

## 次のセッションの進め方（2026-12-23 夕・研究者の指示「次は JoWR の組み替えから」）

- 始めは JoWR の組み替え（下の「すること」1〜3 と、判断 32 の条件 (1)・(2)）。UB の試験（`next-session-paper3-ub-run.md`）は後に回す。
- 済んだこと: 条件 (3) は (B) 限界として書く（判断 35。限界の節に書く中身も判断 35 にある）。UB は条件を凍結済み（判断 36）。提供元には論文 3 での使用を 12-23 に知らせ、返事を待っている（判断 37・Gmail の UB のスレッド）。
- UB の結果は本文に入れる枠だけを空けておく（序論の貢献と結果の節に「別の日の記録での確かめ」の位置を作り、数字は入れない）。数字は試験を回した後に入れる。凍結した結果と主張は変えない。
- 最初に Gmail の UB のスレッドで提供元の返事を確かめ、来ていれば decisions.md の判断 37 に追記する。
- 条件 (5) の編集室への問い合わせ（プレプリント・平易な抄録・第三者のデータの公開の例外）は、組み替えの抄録ができてから 1 通に書く（送るのは研究者の許可の後）。

## いまの状態（一次は下のファイル）

- 投稿先は Journal of Writing Research（JoWR・ダイヤモンド OA・二重盲・棄却率 90% 超）。決め方と根拠は `.steering/20261125-paper3-next-venue/paper-write/venue-fit-v3.md`（35 誌・基準を当てる前に固定）と decisions.md の判断 30・31。
- 規程の原文は scratchpad（`C:/Users/johnd/AppData/Local/Temp/claude/s/030256370266/scratchpad/venue4/b/jowr__*.html`・`venue4/r/P1_*.txt`）にあるが消えうる。使う前に jowr.org の about/submissions を取り直す（paper-write Step 0）。
- 要点（12-23 の原文）: 本文 "8000 words in length, excluding tables, references, and abstract"・抄録 "max. 200 words"・キーワード "max. 5"・"Most papers in JoWR report behavioural data"・手法の論文も受ける・範囲の外の desk reject が多い（"findings fail to make a contribution to understanding that extends beyond the specific context in which data were collected"）・データは採録時に公開・匿名化（"please avoid 'Author, date'"）。
- プレプリント: 規程に文が無い。問い合わせの下書き `paper-write/jowr-preprint-inquiry.md`（送信は研究者）。返事が「不可」なら次点の Reading and Writing（venue-fit-v3 第 8.2 節）へ。返事を待つ間も組みの作業は進めてよい。
- 今の原稿: MBR 版 `papers/per-person-learning/manuscript/mbr*.tex`（`to_mbr.py` の出力・本文 7,656 語）。

## 先に読むこと（2026-12-23 追加・判断 32）

この引き継ぎを書いた後、これまでの不採録 22 通を洗い直した（`.steering/20261125-paper3-next-venue/paper-write/venue-fit-v3.md` 第 10 節・`decisions.md` 判断 32）。JoWR は同じ研究者の休止の論文 2 本を 11-17 と 12-03 に査読に回さず返している。下の「すること」の前に、判断 32 の条件 (1)〜(5) を満たすこと。

- (1) 書く研究者への問いと答えを平易に 1 段落で。nats・平滑などの語は方法と補足へ。
- (2) 書く過程の研究の実践（書き手の特性・書き手ごとの支援）とつなぐ。合成の書き手の節は本文の後ろへ。
- (3) 書く出来との結びつき。まず CoAuthor と CS1 に出来の点数があるかをデータの文書で一次に確かめ、研究者に (A) 計算を足す・(B) 限界として書く、を聞く。
- (4) 分野の人間の読み手に読ませる（attack-me で代えない）。
- (5) 投稿の前に、平易な抄録をつけて編集室へ関心を問い合わせる。`paper-write/jowr-preprint-inquiry.md` のプレプリントの問い合わせと 1 通にまとめて書き直す（送るのは研究者）。
- 次点の Reading and Writing は 12-08 に別の論文を範囲で返しており、根拠が弱まった。

- 2026-12-23 の続き: (3) は (B) 限界として書くと決めた（判断 35・研究者は研究として強い方を委ねた）。UB はファイルの中身を確かめ（判断 34）、別の日の試験の条件を凍結した（判断 36・`experiments/20261223-paper3-ub-cross-day/conditions.md`）。実装と本計算は `next-session-paper3-ub-run.md`。下の行は経緯として残す。
- UB の打鍵データ（28 日おきに 3 回の記録）は研究者が入手済み・落としてある（判断 33）。別の日の記録で書き手ごとの得が残るかを試せる。順番: ファイルの置き場所を研究者に聞く → 中身（キー名・セッション・キーボードの交替）を確かめる → 計算の条件を先に凍結 → 回す。公開は集計だけ（書き手ごとの値は提供元の書面の承認が要る）・UB 由来の書き手ごとのファイルは公開物に置かない・必須の引用は判断 33。JoWR のデータ公開の例外は問い合わせで聞く。

## すること

1. JoWR の規程を取り直し、様式（参照の書式 APA 7・図表・匿名化・投稿の仕組み）を一次で確かめる。最近の論文 J1〜J5（venue-fit-v3 第 8.1 節）の節の並びを手本にする。
2. 外枠（paper-write Step 1〜3）: 持ち帰り 1 文は変えず、序論の問いを「打鍵の記録で書き手ごとの振る舞いやモデルを主張するとき、比べ方で何が変わるか」に置く。J1（Dux Speltz ら 2026・Writing traits・10.17239/jowr-2026.18.02.02）・R3（Hall, Baaijen & Galbraith 2024・10.1007/s11145-022-10284-4。12-23 夜に本文の表紙で訂正: 旧記は「Torrance 2022」）・J2（Conijn ら 2025・10.17239/jowr-2025.17.02.06）を関連研究に。引く前に citation-ssot で docs/references.md に登録（本文を読んでから・主張は一次で）。
3. `to_jowr.py`（to_mbr.py と同じく置き換えで作る・main.tex は変えない）。英語は Edit で書く。キーワード 5。
4. 測る（texcount・length-log.md）→ attack-me（revision・E は JoWR の一次で接地）→ 直す → 投稿の材料 → 投稿は研究者（同意と Submit は明示の許可）。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない・公開物に投稿先や状態を書かない。
- 凍結した結果と主張を変えない（書き直しは見せ方だけ）。
- 打鍵の中身・NDJSON・書き手ごとの値を外部の LLM（Codex を含む）に送らない。有料の DB を使わない。
- `git add -A`・`git add <dir>` を使わない。`.steering` だけの変更は push だけ。`.codex/budget.json` をコミットしない。
- 応答は日本語。★・⚠️ を多用しない。

## 残っていること（前の引き継ぎから）

- `/cross-review`（判断 27・28 の差分・tex 本文は送ってよい・未公開の値を含む記録は送らない）。
- `round-*/tmp/` の掃除。
