# 次のセッション: 段 1 の論文の文献のラウンドと本文（paper-write の Step 2 以降）

> 作成: 2026-12-15（G-GEAR）。枝 `docs/per-person-power-paper`（worktree `C:/wt/per-person-power-paper`。`exp/gse-per-person-weight-eye` の先端から切り、`docs/per-person-power-survey` を merge した）。
> 前のセッションの記録: `.steering/20261215-per-person-power-paper/`（判断 1〜5・`paper-write/venue-fit.md`）。外枠: `papers/per-person-power-map/manuscript/outline.md`（持ち帰り 1 文・貢献 C1〜C3・主張しないこと）。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-paper-step2.md を読んで、段 1 の論文の文献のラウンド（判断 4）を回し、そのあと paper-write の Step 2〜5（本文と補足資料）に進んで。
```

機械はどれでもよい（実データを読まない）。

## 研究者が決めたこと（聞き直さない）

- 投稿先は Behavior Research Methods（original research article）。次点は Multivariate Behavioral Research（判断 3）。
- IME の論文（BR-Org-26-1306）が BRM で査読中。投稿の前にその状態を見て最終に決め、範囲の理由で不採択なら MBR に替える。カバーレターに査読中の 1 本と、問いとデータが別であることを書く（判断 3 の追記）。
- 費用ゼロの OA も候補にしてよい（判断 1）。
- 2 つの物差しの出どころは論文 3 として引き、投稿は論文 3 のプレプリントの新しい版（年明け・S14 を含む）が出た後（判断 2）。

## 手順

1. **文献のラウンド（判断 4・判断 5）**: `/literature-review` を 1 ラウンド。下位問いは「人ごとのモデルについて、検出力と予測の得（または予測の精度）で必要な記録の長さを比べた研究」と「打鍵や行動の記録での個人差の検出力」。判断 4 の Q15〜Q19 を出発点に、Google Scholar（無料の版だけ）を足す。[V636]〜[V638] と [V105] をカードにし、[V583] の再現の zip（やり残し 2）を確かめる。`references.md` への append はメインが直列で行い、番号は V639 から（V585〜V635 は他の枝が使用中の欠番・判断 4）。結果で outline の C1 の比べの文を直すかを決める。
2. **BRM の規程の残り**（venue-fit の第 6 節の弱い所）: Submission guidelines の全文で、本文の上限・査読の形（単盲か二重盲か）・Open Practices の要求の文面・補足資料の扱いを逐語で取る（curl に cookie・memory `reference_brm_scholarone`）。IME の論文の記録（枝 `docs/ime-release-1.0.2-published` の `.steering/20260927-ime-observation-paper-eval-design/`）に、10 月に取った BRM の規程がある。それと今の頁を照らす。
3. **Step 2〜5**: outline に節の構成と節ごとの語数の予算を足す（本文 7,000〜9,000 語が目安・venue-fit の結論）。主の地図の表と図、L80、分かれる領域を本文に置く。全セルの表・面と時間の構造の全部・量の帰無・頑健性・較正・逸脱の詳細・完了時のレビューの点は補足資料に置く。分析の地位（事前登録・逸脱 1 件〔版 2〕・副の読み）は方法の節で 1 度だけ定義する。限界は 1 か所にまとめる（`next-step-options.md` の 2 節の弱点 1〜6）。
4. 書いたら length-log に語数を測り、版を commit して attack-me（stage `outline` か `manuscript`）に渡す。

## してはいけないこと

- 論文の成果物（`papers/` の原稿・補足資料・公開の写し）は学術的な英語で書き、GSE に触れない。記号や口語を使わない。出どころは `.steering` にだけ書く（memory `feedback_public_artifacts_academic_no_gse`）。outline の第 5 節（内部の番号との対応）は公開の前に消す。
- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を外部の LLM（Codex を含む）に送らない。summary.json・notes・未公開の結果の数を含む outline と原稿も Codex に送らない。検索語に原稿の文・数値・未公開の結果を入れない。
- 書いてよい文は D8 の最後の節まで。「GSE で人ごとのモデルに上げる価値が出る長さ」を書かない。合成の結果を実データの個人差の大きさとして読まない。論文 3 の実データの得（約 5×10⁻⁴）を地図の g* と並べない。名目の偽陽性の水準の違いを主張の言い方で吸収する（outline の C1 の強さの欄）。
- 凍結した条件の本文と CORE、論文 3・重みを見る目・sens・D・tau-extend・キットを書き換えない。取り置きを開けない。O1 のデータを使わない。
- `git add -A` や `git add <dir>` を使わない。`references.md` の番号を付け替えない。
- 応答・報告・AskUserQuestion の引数は日本語で書く。★ や ⚠️ を多用しない。
- サブエージェントには model を明示し、入れ子を禁じ、範囲・禁止事項・締切を書く（Skill `subagent-delegation`）。
