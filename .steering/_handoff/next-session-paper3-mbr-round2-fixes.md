# 次のセッション: 論文 3（MBR 版）— 比の計算 → round 2 の直し（1 回で）→ 測る → round 3 を回すか

> 作成: 2026-12-17（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。前の引き継ぎ `next-session-paper3-mbr-revise-round2.md` の (c)(d) は済んだ。

## 入口の文

```
.steering/_handoff/next-session-paper3-mbr-round2-fixes.md を読んで、論文 3 の MBR 版の比の計算から進めて。
```

## 済んだこと（一次はリンク先）

- (c) round 1 の直し: 878b9a96（to_mbr.py の置き換え・判断 18）。抄録のタブ化けの修正 1209f6f7。
- (d) attack-me round 2: 9df289b4。`.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-2/verdict.md`（判定 major・第 3 節が直す一覧 1〜10・第 7 節が研究者の選択）。判断 19。
- 測った値（878b9a96）: 本文 PDF 36 頁＋図 4 頁＝40 頁（余り約 110 語分）・抄録 199 語（PDF）・本文 7,485 語。組みは scratchpad（to_mbr.py → pdflatex → biber → pdflatex ×2、補足は bibtex）。

## (a) 比の計算（事後・条件を先に凍結）

研究者の選択（判断 19 の (2)）: α=0.03 での hmm3 の得を出し、対称の当て直しの残り（ar3・α=0.03）と同じ平滑どうしの比にし、書き手の復元抽出で比の区間を付ける。

- 先に読む: 補足 S9 の対称の当て直しの記述と、そのコードの実験の dir（`experiments/20261112-selection-split-and-smoothing/` か、そこから派生した対称の当て直しの dir。`grep -rl "symmetric" experiments/*/conditions.md` で探す）。EB の比べの dir `experiments/20261217-paper3-empirical-bayes-shrinkage/`（当て直しの門 P-REPRO の作りを流用できる）。
- 条件（`experiments/2026121x-paper3-ratio-same-smoothing/conditions.md`）に決めること: 共有 hmm3 と本人 hmm3 を α=0.03 で当て直す範囲（15-session パネル・k=5 と 15）・τ の選び方（主と同じ他の人の目的）・比の定義（得の中央値 ÷ 残りの中央値。違う共有モデルに対する差の中央値どうしの比であることは変わらない）・区間（書き手の同時の復元抽出で、値を固定した条件つきの区間・2,000 回・種）・読みの規則（下端が 30 を割るか、一桁を割るか）・本文に入れる文の形・当て直しの門（α=1 の値の再現）。コードと計算より前にコミットする。
- 書き手ごとの値は repo の外（`$DATA_DIR`）。集計値だけを repo に置く。
- reproducibility-discipline を参照。

## (b) 直し（to_mbr.py の置き換えとして 1 回で）

verdict 第 3 節の 1〜10 と (a) の結果。要点:
1. 「仕組み」を示した知見とせず言い換える（序論 52 行・貢献 (1)(2)・考察）。"synthetic writers serve only to state what the protocol can detect" を直す。0 次の得（S16: 0.217・0.223）を 4.7 に 1 句。
2. 30 倍の比を (a) の結果で書き直す（見出しの語は結果しだいで「一桁以上」など）。抄録の合成の句に "planted at 3e-2"、検出の限界の句に null の限定。
3. EB: 方法の "with everything else unchanged" を正確に（構造も下界で選ぶ・格子 10〜10^7・標的を含む・中心は各人で違う条件つきの目的・α=1）。S17 の Dirichlet の母数を「基 + τS̄ + 1」に（条件 D2 のとおり。実装は MAP と同じ事前）。"a multilevel model" の言い切りを外す。考察・結論で補強に使わない。
4. 4.6・4.7 の要約に落ちた留保を 1 句ずつ（4.7: seed の不安定・傾けの比の区間が 0 をまたぐ。4.6: k=15 の区間・"It did not" を中央値の言い方に・10 秒は片方だけ勝った）。
5. 貢献 (1) を発見と範囲の 1 文に。6. 3.4 の地位の段落を 2〜3 文に、帳簿は S8 へ。7. 考察 "before investing in per-person data" → "models"・書き手の分割は固定の平滑だけ・結論の "it"。8. 用語表の "Word / type" の行を外す・補足の "Table~2/3 of the paper" の番号・S16 の太字・S15 の記録の段の重複見出しと判断 18 で足した文。9. 抄録の書き出しの範囲と本人の連鎖が効く条件・outline の「同じ語」。10. 本文に再現のコードの所在の 1 文（盲検を保つ）・S15 に type の判定表。
- 頁は 40 ちょうど。足す分は移す・まとめるで埋める（E の案: 3.4 の帳簿・考察の順位の検査・4.2 の shrinkage-only の段落）。
- context-B の持ち帰り 6 を直す（判断 19 の意図の訂正）。

## 注意（このセッションで踏んだもの）

- 抄録などの英文を python の heredoc で書き換えない。`\t`（`\times`）・`\b`・`\f` が制御文字に化ける。Edit で直す（to_mbr.py には抄録の制御文字の検査を足した。全出力の検査も足すとよい）。
- attack-me の依頼文を前の round から機械で写すとき、「とくに見てほしいこと」の語が古いまま残った（make_briefs.py）。round 3 では依頼文の全文を目で見る。
- 査読者役が走っている間に対象物を書き換えない（今回は抄録だけ書き換え、逸脱として記録した）。
- Codex の台帳: 本日 80,289 tokens（C:\GSE-prototype の `.codex/budget.json`・別の枝の作業ツリーで未コミット）。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない。投稿先と状態を公開物に書かない。
- 12-03 の版の数は変えない（新しい計算は事後の分析として足す）。補足へ移したものを消さない。
- 打鍵の中身・NDJSON・書き手ごとの値・未公開の結果の数を外部の LLM（Codex を含む）に送らない。
- 有料の DB・本文は使わない。OpenAlex の鍵（`C:/openalex/key.txt.txt`）は表示しない。
- `git add -A`・`git add <dir>` を使わない。`.steering` と原稿の変更は push だけ（この枝は PR を出していない）。応答は日本語。★ や ⚠️ を多用しない。

## 2026-12-17 追記: (a) は済んだ（G-GEAR）

- 条件 4d14021e・コード fc662ad7・結果 66e7ea52（`experiments/20261217-paper3-ratio-same-smoothing/notes.md`）。P-REPRO の 2 つの門は差 0.0。
- 両側 α=0.03 の hmm3 の得 +0.181・+0.171、対称版の残りとの比 53.7 [30.9, 74.0]（k=5）・33.0 [12.2, 50.0]（k=15）。読みの規則で見出しの語は「一桁を超える」（"over thirtyfold" は使えない）。本文に入れる文と補足 S9 に並べる副の比は notes.md にある。
- 次は (b)。入口の文: 「.steering/_handoff/next-session-paper3-mbr-round2-fixes.md を読んで、論文 3 の MBR 版の round 2 の直し (b) から進めて。」
