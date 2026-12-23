# 次のセッション: 論文 3 を JoWR の様式へ移す（判断 31 の後）

> 作成: 2026-12-23（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。
> 前の引き継ぎ `next-session-paper3-mbr-response.md` は済んだ（MBR は desk reject・判断 30）。

## 入口の文

```
.steering/_handoff/next-session-paper3-jowr-conversion.md を読んで、論文 3 を JoWR の様式へ移して。
```

## いまの状態（一次は下のファイル）

- 投稿先は Journal of Writing Research（JoWR・ダイヤモンド OA・二重盲・棄却率 90% 超）。決め方と根拠は `.steering/20261125-paper3-next-venue/paper-write/venue-fit-v3.md`（35 誌・基準を当てる前に固定）と decisions.md の判断 30・31。
- 規程の原文は scratchpad（`C:/Users/johnd/AppData/Local/Temp/claude/s/030256370266/scratchpad/venue4/b/jowr__*.html`・`venue4/r/P1_*.txt`）にあるが消えうる。使う前に jowr.org の about/submissions を取り直す（paper-write Step 0）。
- 要点（12-23 の原文）: 本文 "8000 words in length, excluding tables, references, and abstract"・抄録 "max. 200 words"・キーワード "max. 5"・"Most papers in JoWR report behavioural data"・手法の論文も受ける・範囲の外の desk reject が多い（"findings fail to make a contribution to understanding that extends beyond the specific context in which data were collected"）・データは採録時に公開・匿名化（"please avoid 'Author, date'"）。
- プレプリント: 規程に文が無い。問い合わせの下書き `paper-write/jowr-preprint-inquiry.md`（送信は研究者）。返事が「不可」なら次点の Reading and Writing（venue-fit-v3 第 8.2 節）へ。返事を待つ間も組みの作業は進めてよい。
- 今の原稿: MBR 版 `papers/per-person-learning/manuscript/mbr*.tex`（`to_mbr.py` の出力・本文 7,656 語）。

## すること

1. JoWR の規程を取り直し、様式（参照の書式 APA 7・図表・匿名化・投稿の仕組み）を一次で確かめる。最近の論文 J1〜J5（venue-fit-v3 第 8.1 節）の節の並びを手本にする。
2. 外枠（paper-write Step 1〜3）: 持ち帰り 1 文は変えず、序論の問いを「打鍵の記録で書き手ごとの振る舞いやモデルを主張するとき、比べ方で何が変わるか」に置く。J1（Dux Speltz ら 2026・Writing traits・10.17239/jowr-2026.18.02.02）・R3（Torrance 2022・10.1007/s11145-022-10284-4）・J2（Conijn ら 2025・10.17239/jowr-2025.17.02.06）を関連研究に。引く前に citation-ssot で docs/references.md に登録（本文を読んでから・主張は一次で）。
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
