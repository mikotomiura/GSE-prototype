# 次のセッション: 段 1 の論文（per-person-power-map）を投稿の準備へ

> 作成: 2026-12-15（G-GEAR）。枝 `docs/per-person-power-paper`（worktree `C:/wt/per-person-power-paper`）。前の引き継ぎは `next-session-per-person-power-paper-attainable-gain.md`（得られる得の計算と round 3 まで済んだ）。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-paper-submission.md を読んで、段 1 の論文の投稿の準備を始めて。
```

## ここまでの状態（一次は下のファイル）

- 原稿: `papers/per-person-power-map/manuscript/`（main.tex・supplement.tex・generated/）。本文 6,590 語・要旨 245 語（texcount）・ビルドはエラー・未定義・overfull 0（main 19 頁・supplement 19 頁）。
- attack-me: round 1 major → round 2 major → round 3 minor（R1・R2・R3 minor・編集者 E「査読に回す」）。研究者の答えで round 4 は回さない。直しの確かめは `.steering/20261215-per-person-power-paper/attack-me/manuscript-power-map/round-3/verdict.md` の末尾。
- 得られる得の事後の計算: `.steering/20261215-per-person-power-paper/attainable-gain/`（plan.md は計算の前にコミット・attain.py・classify.py・out_P.json・out_R.json〔集計だけ〕・classify-out.txt）。判断 8・11・12。
- 投稿先: Behavior Research Methods（判断 3・venue-fit.md）。

## 残っていること（研究者の判断が要るものに ◆）

1. ◆ 原稿の `\tbd{...}` の空欄: 資金・公開の置き場の URL と DOI・事前登録の URL とコミット時刻・コードの置き場。公開の置き場（Zenodo・GitHub など）は研究者が決める。Zenodo の下書きと DOI の予約は自動で可、公開は都度確かめる（memory の Zenodo の注）。
2. 公開物の範囲の確かめ: 事前登録・凍結したコード・複製の集計・得られる得のコード（attain.py・classify.py は `.steering/` の下にあるので、公開物の置き場へ写すかを決める ◆）。R の書き手ごとの値・袋・取り置きの一覧は公開しない。
3. 投稿用の版面（APA 7・二重行送り）の版を作る。BRM は ScholarOne（memory の BRM の注）。
4. outline の第 6 節は公開の前に消す。
5. Open Practices Statement の文と公開物の中身を照らす。

## してはいけないこと

- 論文の成果物は学術的な英語で書き、GSE に触れない。記号や口語を使わない。
- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を外部の LLM（Codex を含む）に送らない。未公開の結果の数を含む原稿と outline も Codex に送らない。
- 書いてよい文は D8 の範囲と研究者の答え（判断 10〜12）まで。長さの数を推奨にしない。得られる得の有無を検出の差の原因として書かない。
- 凍結した条件の本文とコードを書き換えない。取り置きを開けない。O1 のデータを使わない。
- LaTeX のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない（12-15 にも `\tbd` がタブに化けた）。Edit か Write で作った .py で。
- `git add -A` や `git add <dir>` を使わない。応答は日本語。★ や ⚠️ を多用しない。
