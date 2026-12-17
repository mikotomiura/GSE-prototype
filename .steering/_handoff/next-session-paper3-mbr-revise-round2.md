# 次のセッション: 論文 3（MBR 版）— 原稿の直し（1 回で）→ 測る → attack-me round 2

> 作成: 2026-12-17（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。前の引き継ぎ `next-session-paper3-mbr-multilevel.md` の (a)(b) は済んだ。残りは (c)(d)。

## 入口の文

```
.steering/_handoff/next-session-paper3-mbr-revise-round2.md を読んで、論文 3 の MBR 版の原稿の直しから進めて。
```

## 済んだこと（一次はリンク先）

- (a) マルチレベルの比べ: τ を周辺尤度（変分の下界）で推す経験ベイズ。条件 ce876342・コード 5cc36115・結果 e6b60e29。`experiments/20261217-paper3-empirical-bayes-shrinkage/notes.md`（本文に入れる文の形と数）・`results/tables.md`。判断 16（方法を選んだ理由）・判断 17（結果と本文での扱い）。
  - 要点: 門はすべて通った（P-REPRO 15,365 項目一致）。τ̂ は hmm3 で 18・56、AR-HMM はすべて格子の上の端 10^7。事前に決めた読みは両セルで L1 勝つ（得 +0.186・+0.165）・L2 全員で r1 に負ける・L3 残り（+7.0e-4・+7.2e-4）は得の 1/30 未満（R_EB 267・229）。推した τ の残りは平滑の効き方（+7.4e-4）とほぼ同じ大きさ。
- (b) 系譜の文献: `docs/references.md` に V648〜V653（bc547e0f）。Gelman 2006（no/complete/partial pooling を交差検証の予測で比べる）・de Haan-Rietdijk ら 2017（MBR・混合マルコフ模型）・Bringmann ら 2013（multilevel VAR）・Asparouhov ら 2018（DSEM）・Beal 2003（変分ベイズの HMM）・Minka 2000（Dirichlet–多項）。群から個人への一般化は Fisher ら 2018 = 既存の [V108]、Molenaar 2004 = [V107]。逐語はどれもメインが無料の版の本文で照らした（各行の備考）。
  - 足りないもの: GIMME（Gates & Molenaar 2012）は無料の版が無く引かない。筋 4（基準線の選び方）は本文にある DeMasi2017・Aalbers2023・Leenaerts2024・Saeb2017 で足りる。references.bib への項目の追加は (c) で行う（キーは Gelman2006・deHaanRietdijk2017・Bringmann2013・Asparouhov2018・Beal2003・Minka2000 の形）。

## (c) 原稿の直し（1 回で）

先に読む: `.steering/20261125-paper3-next-venue/decisions.md` 判断 14〜17、`attack-me/revision-mbr/round-1/verdict.md` 第 3 節（直す一覧 1〜9）と第 7 節。Skill は `paper-write`・`citation-ssot`。

- 直しは `paper-write/to_mbr.py` の置き換えとして書く（`main.tex` と `supplement.tex` は変えない）。置き換えは 1 回だけ当たることを確かめる作り（既存の `once`・`between`）。
- 入れるもの:
  1. verdict 第 3 節の 1〜9（序論の第 3 段落の組み直し・関連研究の系譜の段落・抄録・4.6/4.7 の要約と逐語の S15/S16 への移し・"Data and code" を title page へ・"in the second null"・$\bar{\mathbf{S}}$・"before deciding to collect" と "usually"・方法の MAP とマルチレベルの違い）。
  2. (a) の結果: 方法に 3〜4 文、結果 4.3 の末尾に notes.md の文、表は補足の新しい節 S17、限界の "Multilevel HMMs ... were not fitted" を直し AR の τ̂ が格子の端であることを書く（判断 17）。抄録に 1 句入れるかは 200 語の余裕で決める。
  3. 米国式の綴り（MBR 版だけ。behaviour→behavior・modelling→modeling・favour→favor など。置き換えの一覧を to_mbr.py に置き、引用の題や固有名を壊さない）。
  4. 抄録に戻すもの: 重なる 30 秒の窓・格子を後から広げたこと・「否定もされない」（3e-2 の句）・比は違う共有モデルに対する差の中央値どうしの比。"a ratio of this size" は抄録と結論の両方を「安定な差を植えた合成でも、得が残りの 30 倍を超えた」の向きに直す。
  5. 記録の訂正: outline.md の "MBR version" の "unchanged from Rewrite v2"（監査役 C1）。4.6/4.7 の逐語の移しは逸脱として decisions.md に書く（判断 18 の候補）。
- 組み: scratchpad で to_mbr.py → pdflatex → biber → pdflatex ×2、補足は bibtex（前のセッションの build_mbr.sh の手順。scratchpad は消えている可能性があるので to_mbr.py の頭の説明から組み直す）。
- 測る: 頁（図 4 頁を数えても 40 頁以内か）・抄録 200 語・本文の語数（`paper-write/length-log.md` に追記・texcount -inc -sub=section）。`check_citations` は「違反なし」まで繰り返す（memory）。この枝の V539〜V645 の欠番は既知。

## (d) attack-me round 2

- `attack-me/revision-mbr/round-2/`。同じ立場・同じ接地（round-1 の panel.md）。原本は round-1/tmp/sources から写す（tmp は閉じるまで消さない）。
- Codex を加える（round 1 では加えなかった）。Codex に送るのは原稿の tex だけ。書き手ごとの値・未公開の結果の数・NDJSON は送らない。予算の台帳は origin/main と C:\GSE-prototype の両方を見る（memory）。
- 依頼文の「読んでよいファイル」に Grep の範囲もファイル名で書く（round 1 で R2 が glob の Grep から title page の行を見た）。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない。投稿先と状態を公開物に書かない。
- 12-03 の版の数は変えない（新しい計算は事後の分析として足す）。補足へ移したものを消さない。
- 打鍵の中身・NDJSON・書き手ごとの値・未公開の結果の数を外部の LLM（Codex を含む）に送らない。
- 有料の DB・本文は使わない。OpenAlex の鍵（`C:/openalex/key.txt.txt`）は表示しない（12-17 は匿名の枠が枯渇していた）。
- `git add -A`・`git add <dir>` を使わない。`.steering` と原稿の変更は push だけ（この枝は PR を出していない）。応答は日本語。★ や ⚠️ を多用しない。
