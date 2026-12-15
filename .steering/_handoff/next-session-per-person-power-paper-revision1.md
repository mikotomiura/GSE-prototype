# 次のセッション: 段 1 の論文の attack-me round 1 の直し（paper-write の改訂）

> 作成: 2026-12-15（G-GEAR）。枝 `docs/per-person-power-paper`（worktree `C:/wt/per-person-power-paper`）。前のセッションの引き継ぎは `next-session-per-person-power-paper-step2.md`（文献のラウンド・BRM の規程・本文と補足の初稿・attack-me round 1 まで済んだ）。コンテキストの都合で、具体的な直しをこのセッションに回した（研究者の指示 2026-12-15）。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-paper-revision1.md を読んで、段 1 の論文の attack-me round 1 の直しを、研究者が承認した一覧どおりに本文と補足に入れて。
```

機械はどれでもよい（実データを読まない。凍結した集計だけを読む）。LaTeX の雛形は G-GEAR では `C:/Users/johnd/tools/sn-template/sn-article-template`（repo の外）。

## ここまでの状態（一次は下のファイル）

- 原稿の初稿: commit 5aae56be（`papers/per-person-power-map/manuscript/main.tex`・`supplement.tex`・`references.bib`・`generated/s-tables.tex`）。本文 5,423 語・要旨 246 語（`paper-write/length-log.md`）。
- attack-me round 1 の記録: `.steering/20261215-per-person-power-paper/attack-me/manuscript-power-map/round-1/`。判定は major（R1・R2・R3 が major・編集者 E が「直してから回す」）。裏取りと直す順と研究者の答えは `verdict.md`（必ず全文を読む）。査読の本文は `review-R1.md`〜`review-R3.md`・`review-E.md`・`audit.md`。
- 事後の読み（研究者の答え・問い 1）は計算済み: `paper-write/posthoc.py` → `generated/s-posthoc.tex`（τ=∞ の割合の表・予測を中央値の条件だけで読んだ表）。結果の数と読みは `verdict.md` の末尾の節。まだ本文にも supplement.tex の `\input` にも入れていない。
- 表の生成: `paper-write/make_tables.py`（summary.json → s-tables.tex）。語数と繰り返し: `paper-write/measure.py`。

## 研究者が決めたこと（聞き直さない・verdict.md の「研究者の答え」）

1. τ=∞ の割合の表と、予測を中央値の条件だけで読んだ地図を、どちらも事後と明記して足す。
2. 持ち帰り 1 文・考察・結論を検出力の主張に狭める（「見分けが検出する記録の長さでは、この規則の予測の検定は得〔在っても〕を検出しない」・地図の中では予測が検出したセルで見分けも検出した、を併記）。題の問いの形を「2 つの検定に要る記録の量」に替える。最も強い主張の文は新しい言い方で要旨・序論・考察の冒頭・結論にそろえる（考察と結論では言い換えて短くする指摘も 4 人から出ている）。
3. 推奨を報告と計画の作法に作り直す: (a) 見分けと予測の得を別の結果として報告する、(b) 自分のデータと規則で地図を作り直す手順（公開のコード）に従って計画する、(c) 予測の閾値の陰性対照は検査する記録と量と構成を揃える（R の量の帰無で差が無いのに 15/15 を検出した）。長さの数は書かない。
4. verdict.md の直す順の 4〜15 と nit をそのまま直す。

## 手順

1. verdict.md を全文読み、直す順の 1〜15 と nit を tasklist.md に写す。
2. 直す（paper-write Step 4 の「足すより移す」）: 先に限定の文を限界の節に集め、方法の細部を補足へ移してから、足すもの（事後の読み・先行の評価との違いの段落・Saeb [V98]・DeMasi [V535] の 2 文・単位の換算〔1 記号 = 1 秒なので 1e-2 nats/遷移 ≈ 36 nats/時間〕・R の量の帰無の見分け 2〜6/15）を入れる。数はすべて notes.md・summary.json・posthoc.py の出力から写す。
3. outline.md を新しい主張に合わせる（持ち帰り 1 文・C1〜C3・最も強い主張の文・"three temporal structures" を four に・C3 の記号化の言い方）。
4. ビルド（エラー・未定義・overfull 0 を確かめる）→ `measure.py` で語数と繰り返しを測り length-log に追記 → commit。
5. attack-me の Step 5: 直しが主張に触れたので round 2 を回すかを研究者に問う（推奨: 回す。費用は Opus 5 本）。回すなら同じ立場・同じ接地の文献（panel.md）で、役ごとの carryover を書く。`tmp/` は round 1 の接地の本文があるので、round 2 を回すなら取り直すか流用する（git が無視する）。
6. push（`.steering` と papers の原稿だけの変更なので、PR は本文の段の後でよい・memory「Ship flow auto」）。

## 注意（前のセッションで踏んだもの）

- bash の heredoc や `python -c` で LaTeX のバックスラッシュを含む置換をしない（`\t` がタブに化けた）。LaTeX の編集は Edit か、Write で作った .py で行う（memory `feedback_backslash_via_bash_heredoc`）。
- sn-jnl は表の環境で tabular を直接受け取るので、adjustbox や resizebox で包むと壊れる。幅は字の大きさ・`\tabcolsep`・列の組み直しで収める。
- pdflatex の標準出力を `<名>.out` に書かない（hyperref の .out を壊す）。
- 応答・報告・AskUserQuestion の引数は日本語。★ や ⚠️ を多用しない。

## してはいけないこと

- 論文の成果物（`papers/` の原稿・補足資料）は学術的な英語で書き、GSE に触れない。記号や口語を使わない。出どころは `.steering` にだけ書く。outline の第 6 節は公開の前に消す。
- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を外部の LLM（Codex を含む）に送らない。summary.json・notes・未公開の結果の数を含む outline と原稿も Codex に送らない（attack-me の Codex 系統は加えない）。検索語に原稿の文・数値・未公開の結果を入れない。
- 書いてよい文は D8 の最後の節まで（地図・L80・分かれる領域）。「実運用で人ごとのモデルに上げる価値が出る長さ」を書かない。合成の結果を実データの個人差の大きさとして読まない。先行の評価の実データの得（約 5×10⁻⁴）を地図の g* と並べない。検出の数の差を機構で言い換えない（漂いの解釈を足す案は採らない）。
- 凍結した条件の本文と CORE、先行の評価・重みを見る目・sens・D・tau-extend・キットを書き換えない。取り置きを開けない。O1 のデータを使わない。事後の読みは判定（分かれの種類）に使わない。
- `git add -A` や `git add <dir>` を使わない。`references.md` の番号を付け替えない（次の番号は V646）。
- サブエージェントには model を明示し、入れ子を禁じ、範囲・禁止事項・締切を書く（Skill `subagent-delegation`）。attack-me の役は `paper-reviewer`（model は定義の opus）。
