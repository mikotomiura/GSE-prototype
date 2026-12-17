# 次のセッション: 論文 3（MBR 版）— マルチレベルの比べの計算 → 系譜の文献 → 原稿の直し → attack-me round 2

> 作成: 2026-12-17（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。
> 前のセッションで MBR の様式へ移し（判断 14・to_mbr.py・mbr.pdf 37 頁）、attack-me round 1 が major（判断 15）。研究者は直す一覧を全部入れる・4.6/4.7 の逐語を補足へ・米国式の綴り・マルチレベルは「計算の方が強いなら計算」と選び、メインは計算すると判断した。

## 入口の文

```
.steering/_handoff/next-session-paper3-mbr-multilevel.md を読んで、論文 3 の MBR 版のマルチレベルの比べの計算から進めて。
```

## 先に読むもの（一次）

- `.steering/20261125-paper3-next-venue/decisions.md` の判断 13〜15。
- `.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-1/verdict.md`（直す一覧は第 3 節。研究者の選択は第 7 節）と review-R1.md の指摘 3（マルチレベル HMM）。
- 原稿: `papers/per-person-learning/manuscript/main.tex`（語の元・変えない）・`mbr.tex` などは `.steering/20261125-paper3-next-venue/paper-write/to_mbr.py` が作る。組みは scratchpad で（前のセッションの build_mbr.sh の手順: to_mbr.py → pdflatex → biber → pdflatex ×2、補足は bibtex）。
- 既存の解析: `experiments/20261103-coauthor-per-person/`・`experiments/20261110-per-person-sensitivity/`（どれが本文の値を出したかは experiments の README と補足 S8 で確かめる）。
- Skill: `reproducibility-discipline`（experiments/ の規約・条件の凍結）・`paper-write`・`citation-ssot`・`attack-me`（round 2・同じ dir の round-2/）。

## (a) マルチレベルの比べ（いちばん先）

- 目的: MBR の読者の標準の中間（個人の乱数の効果つきの模型）を、同じ評価（各書き手の後の 5 セッションを 1 歩先で予測・nats/記号・中央値と書き手の割合）で並べる。範囲は 15 セッションのパネル（17 人）の k=5 と 15。
- 計算の前に、条件（模型・事前・推定法・収束・比べる行・読みの規則・文）を experiments の新しい dir に書いて commit する（事後の分析。前の凍結と同じ作法）。
- 方法の候補（設計の段で一次を確かめて選ぶ・研究として強い方を選んで decisions.md に理由を書く）:
  1. 3 状態 HMM のベイズのマルチレベル HMM（Aarts & Haslbeck 2025 の tutorial・R の mHMMbayes。カテゴリの放出と遷移に個人の乱数の効果）。G-GEAR に R は入っていない（2026-12-17 に確かめた）。R を入れるのは download なので研究者に聞く。
  2. Python で、ディリクレの階層（各行の個人の確率 ~ Dirichlet(κ·共有の平均)）の κ を、他の人の訓練の単位の周辺尤度で推す（経験ベイズ）。今の τ（他の人の held-out の予測で選ぶ）と並べると「束ねの強さを推すか選ぶか」の比べになる。AR-HMM にも当てられる。
  - 標的の書き手の held-out はどの当てはめにも入れない（今の規約と同じ）。
- 予想を先に書かない（結果を見てから読みを決めない）。

## (b) 系譜の文献

- 4 人一致の指摘 A: 個人ごとか束ねるかを予測で決める研究・部分的な束ね/経験ベイズ/マルチレベル（VAR・DSEM・GIMME）・群から個人への一般化（Molenaar 2004 は V107 で登録済み）。
- 探索はサブエージェント（無料の版だけ・memory「Survey via subagent」）、references.md への append はメインが直列で。番号は全枝の最大を確かめてから（12-17 時点で V647 まで使った。docs/per-person-power-paper は V645 まで）。

## (c) 原稿の直し（1 回で）

- verdict 第 3 節の 1〜9 と、(a) の結果と、米国式の綴り。直しは to_mbr.py の置き換えとして書く（main.tex を変えないなら）。4.6/4.7 の逐語を S15・S16 へ移すのは逸脱として decisions.md に書く。
- 抄録に戻すもの: 重なる 30 秒の窓・格子を後から広げたこと・「否定もされない」・比は違う共有モデルに対する差の比（判断 15 の記録の訂正）。"a ratio of this size" は結論の文も直す。
- 測る: 頁（図を数えても 40 頁に収まるか）・抄録 200 語・本文の語数（length-log）。

## (d) attack-me round 2

- 同じ立場・同じ接地の文献（panel.md）。原本は round-1/tmp/raw から写す（tmp は閉じるまで消さない）。Codex を加える（round 1 は加えなかった・verdict 第 5 節）。
- R2 は round 1 で glob の Grep から title page の行を見た。依頼文の「読んでよいファイル」に Grep の範囲もファイル名で書く。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない。投稿先と状態を公開物に書かない。
- 数値は 12-03 の版から変えない（新しい計算は事後の分析として足す）。補足へ移したものを消さない。
- 打鍵の中身・NDJSON・書き手ごとの値・未公開の結果の数を外部の LLM（Codex を含む）に送らない。
- 有料の DB・本文は使わない。CAPTCHA は研究者に通してもらう。OpenAlex の鍵（`C:/openalex/key.txt.txt`）は表示しない。
- `git add -A`・`git add <dir>` を使わない。`.steering` と原稿の変更は push だけ（この枝は PR を出していない）。応答は日本語。★ や ⚠️ を多用しない。
