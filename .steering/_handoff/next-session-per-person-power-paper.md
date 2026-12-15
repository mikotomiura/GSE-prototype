# 次のセッション: 段 1 の地図を論文にする（paper-write の Step 0〜1）

> 作成: 2026-12-15（G-GEAR・判断 15 の後）。枝 `docs/per-person-power-survey`（段 1 の本体は PR #452 で `exp/gse-per-person-weight-eye` へ merge 済み）。
> 研究者の決定（2026-12-15・AskUserQuestion）: 段 1 は **(a) 論文にする**。材料は `.steering/20261130-per-person-power-stage1/next-step-options.md`。
> 一次: `experiments/20261130-per-person-power-stage1/conditions.md`（凍結 0ed30750・条件の追記 1）・`notes.md`・`results/summary.json`・`.steering/20261130-per-person-power-stage1/decisions.md`（判断 1〜25・15）。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-paper.md を読んで、段 1 の論文の paper-write の Step 0〜1（投稿先の適合と主張の確定）を行って。
```

機械はどれでもよい（実データを読まない。summary と notes と repo の文書だけ）。

## 始める前に

1. `git fetch` し、`docs/per-person-power-survey` の先端（判断 15 のコミット）を取る。新しい作業の枝は `exp/gse-per-person-weight-eye` の先端から切る（段 1 の本体がそこにある・判断 3）。`git worktree` で切る（memory `feedback_explicit_git_staging`）。
2. `/start-task` で `.steering/<日付>-per-person-power-paper/` を作る。
3. Skill `paper-write` と `citation-ssot` を読む。投稿の前に `attack-me` を使う。

## 先に決めること（Step 0 の前）

- **論文 3 と重みを見る目との関係。** 予測の物差しは論文 3（`papers/per-person-learning/`・TMLR に投稿中）の量、見分けの物差しは重みを見る目 v2 の E1。同じ研究者の近い論文として、重複に見えないか・どちらを先行として引くか・論文 3 が投稿中のときにどう引くか（プレプリントか）を先に一次で確かめる（論文 3 の `.steering` の最新の判断と、重みを見る目 v2 が論文やプレプリントになっているか）。
- 論文 3 の改訂に入れることは選ばない（要件の「論文 3 の改訂には入れない」・研究者の決定 2026-11-30）。

## 手順

1. **Step 0（投稿先の適合）**: 置き場は `.steering/<task>/paper-write/venue-fit.md`。
   - 目的を先に書く: 誰に読ませ、何を変えたいか（例: 打鍵や行動の記録で人ごとのモデルを考える研究者に、「識別できる」から「人ごとのモデルが予測で得をする」を読まないための用量の数字を渡す）。
   - 条件は memory `feedback_venue_no_talk_zero_cost`（登壇なし・費用ゼロ・購読型の学術誌・OA は選ばない）。ただし TMLR と JEDM（照合の論文は PoPETs で不採択→直して JEDM に投稿・2026-12-15 研究者の言）は費用ゼロの OA なので、「費用ゼロの OA を候補に入れてよいか」を Step 0 の最初に研究者に確かめる（12-15 に聞いたが答えはまだ）。
   - **投稿先は広く調べてから厳密に判定する（2026-12-15 研究者の指示）。** 12-15 の会話で Claude が記憶から挙げた候補（BRM・UMUAI・Journal of Writing Research）は原文を読まずに出した見立てで、出発点にしない。手順:
     1. 母集団を先に作る: この論文の読者がいる分野（行動の記録の方法論・個人化とユーザーモデル・打鍵や書く過程の記録・機械学習の評価の方法論・HCI・統計のシミュレーションの方法論など）ごとに、雑誌を広く列挙する。列挙の出どころ（OpenAlex の source の検索・先行 [V559][V560][V582][V583] と論文 3・重みを見る目が引いた文献の掲載誌・同じ種類の論文〔検出力のシミュレーション・識別と個人化〕の掲載誌）を記録する。目安 20 誌以上。
     2. 1 次の篩い: 費用（APC の有無と購読型の枠の有無）・登壇の要否・記事種別（合成だけの方法論の論文を受けるか）を原文で確かめ、外した理由を 1 誌ずつ書く。
     3. 2 次の判定: 残った雑誌ごとに Aims & Scope の全文と、最近の論文 5〜10 本（無料で読める版だけ）を読み、同じ種類の貢献（合成の検出力の地図・事前登録・識別と予測の比べ）が載っているかを確かめる。判定の基準（範囲の合い方・読者・同じ種類の論文の有無・分量と補足資料の扱い・事前登録や再現の扱い・査読の期間・同じ研究者の別の論文〔論文 3・照合の論文〕との重なり）を先に書いてから当てる。
     4. 表にまとめ、推奨の 1 誌と次点を理由つきで出す。1 節や 1 ページだけで雑誌を代表させない（memory `feedback_no_partial_primary_source`）。
   - 規程（Aims & Scope・記事種別・語数・補足資料の扱い・事前登録や再現の扱い）は原文から逐語で取る。EMSE は 11-21 に別の論文を査読せず不採択にした（memory）。BRM は ScholarOne（memory `reference_brm_scholarone`）。
   - 規程の取得は `curl -sL`（Springer は cookie）。止められたら Chrome（`browser-verification` を先に読む・memory `feedback_chrome_for_unfetchable_papers`）。調べものは subagent に投げてよいが、`references.md` への append はメインが直列で行う（memory `feedback_survey_via_subagent`）。
   - 推奨の 1 誌を、研究として強い方を Claude が選び、理由を書いたうえで AskUserQuestion で研究者に確かめる（推奨を 1 番目に）。
2. **Step 1（主張と新規性）**: 原稿の外枠 `papers/<slug>/manuscript/outline.md`（slug は投稿先が決まってから。仮は `per-person-power-map`）の先頭に書く。
   - 持ち帰り 1 文・貢献 2〜4 個（種類・何に比べて新しいか・根拠の位置・強さ）。
   - 新しさは判断 4・5 の範囲に絞る: 「分かれる」こと自体は先行（[V559][V560][V582][V583]）が持つ。足すのは、打鍵のキー押下のレベルで差を入れた用量の地図（記録の長さ × 差の大きさ × 種類）と、名札を混ぜた実際のセッション（R）への持ち込み。「初めて」は調べた範囲と方法を添えるか書かない。
   - 書いてよい文は D8 の最後の節まで（地図・L80・分かれる領域）。「GSE で人ごとのモデルに上げる価値が出る長さ」を書かない。合成の結果を実データの個人差の大きさとして読まない（条件の「読まないこと」）。論文 3 の実データの得（約 5×10⁻⁴）を地図の g* と並べない（物差しが違う）。
   - 弱点（`next-step-options.md` の 2 節）は凍結の前に書いてあることを生かし、限界の節 1 か所にまとめる。名目の偽陽性の水準の違いは、主張の言い方（「見分けの方が小さい差を拾う」ではなく「この検出の規則の組で、予測だけで拾うセルは無かった」など）で先に吸収する。
3. 記録した検索のやり残し（`docs/literature/20261130-identifiability-vs-personalization-recorded-search.md` の「やり残し」1〜4）のうち、新しさの主張に効くものを Step 1 の前に片付けるかを決める（例: [V583] の再現の zip・検索していない DB）。投稿の前には、2026-11-30 以降の新しい先行を同じ検索式で引き直す。
4. tasklist と判断に書き、push（`.steering` だけなら PR は不要）。Step 2 以降（本文と補足資料・公開の再現の写し・attack-me）は次の引き継ぎに書く。

## してはいけないこと

- 論文の成果物（`papers/` の原稿・補足資料・公開の写し）は学術的な英語で書き、GSE に触れない。記号や口語を使わない。出どころは公開しない所（`.steering`）にだけ書く（memory `feedback_public_artifacts_academic_no_gse`）。
- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を、外部の LLM（Codex を含む）に送らない。summary.json と notes も Codex に送らない。投稿先の検索語に原稿の文・数値・未公開の結果を入れない。
- 書き手の名や ID を原稿・notes・コミット・報告に出さない。取り置きを開けない（判断 8）。O1 のデータを使わない（判断 1）。
- 凍結した条件の本文と凍結したコード（CORE）を書き換えない。論文 3・重みを見る目・sens・D・tau-extend・キットを書き換えない。
- 結果を GSE の SSOT（`docs/research-positioning.md`・ADR）の主張の根拠にしない。
- `git add -A` や `git add <dir>` を使わない。`references.md` の番号を付け替えない。
- 応答・報告・AskUserQuestion の引数は日本語で書く。★ や ⚠️ を多用しない。
- サブエージェントには model を明示し（定義済み agent は既定でよい）、入れ子を禁じ、範囲・禁止事項・締切を書く（Skill `subagent-delegation`）。
