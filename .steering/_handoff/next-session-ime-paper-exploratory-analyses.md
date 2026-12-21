# 次のセッション: IME の論文（BR-Org-26-1306）の縮めた版に、探索の分析 2 つを足す

> 作成: 2026-12-22（G-GEAR）。枝 `docs/ime-brm-shorten`（worktree `C:/wt/ime-brm-shorten`）。記録は `.steering/20260927-ime-observation-paper-eval-design/decisions.md`（最後は判断 243・次は 244）。前の引き継ぎ `next-session-ime-paper-brm-shorten.md` の続き。

## 入口の文

```
.steering/_handoff/next-session-ime-paper-exploratory-analyses.md を読んで、IME の論文の縮めた版に探索の分析 2 つを足す作業を始めて。
```

## いきさつ（判断 238〜242）

- 提出した版（2026-10-10・本文 90 頁）が長すぎるとして、BRM に差し替えを申し出た（判断 238）。本文を縮めて組み直した版を作った（判断 239・240・原稿の commit `f2abb0bf`）。論の軸は「本文を省いても記録の妥当性もプライバシーも決まらない」。
- attack-me round 3（stage `manuscript`）の判定は major（判断 241・`attack-me/manuscript-ime-observation/round-3/verdict.md`）。直しを全部入れた（原稿の commit `71d0d8f1`・本文 11,854 語・40 頁・抄録 248 語）。
- **Sam さんの返事（12-22）: 差し替えは勧めない。査読の後に修正を求められたら、そこで直してほしい。** → 差し替えのファイルは送らない。提出した版のまま判断を待つ（列の 9 番目・299 本中）。縮めた版は、査読後の改訂か、不採択のときの次の誌への版の土台にする。
- 差し替えをしないので、編集部への「研究・データ・結論を変えない」約束は改訂の版を縛らない。研究者が探索の分析を足すことを選んだ（判断 242）:
  1. **別の規則の評価**: macOS のセッションを推す別の規則を、同じ参照（ground truth）と押下の記録で評価する。「一致は規則の性質で、規則を替えれば変わる」を直接確かめる（round 3 で全員が突いた "bounds" の弱さへの答え）。
  2. **長さをそろえた閉じた集合の攻撃**: 候補の読みの長さ（文字のキーの数など）をそろえて攻撃を回し、「キーの種類だけで句が当たる」が長さの手がかりなしでも残るかを確かめる（R2 の「条件つきの結果の一般化」への答え）。
- 保留: 比例誤差の差対平均の図（R1・研究者「一旦保留」）。始まりと終わりの差を分ける分析も今回は選ばれていない。

## 手順

1. **始める前に**
   - Skill `paper-write`・`reproducibility-discipline`（`experiments/` の規約と、論文の repo の `papers/ime-observation/` の作法のどちらに置くかを先に決める。論文の公開 repo に入れるなら `kit/` の下で、既存の探索のスクリプト `kit/analysis/explore_dwell_quantiles.py`・`kit/e2/explore_run_lengths.py` と同じ作法）・`verify-before-claiming` を読む。
   - 読むコード: `kit/analysis/spec_predict.py`（今のロガーの規則の予測。別の規則はこれを元に作る）・`kit/analysis/match.py`・`gt_sessions.py`・`l1.py`・`pipeline.py`、`kit/e2/closed_set.py`・`explore_run_lengths.py`（D13 の探索の作法。凍結のコードを変えずに読み込む形）。
   - データ: macOS の run（`macos-standard-live-on-1`・`macos-standard-live-off-1`）はこの機械には無いはず（`papers/ime-observation/experiment/runs/` は Windows だけ）。公開のデータセット（Zenodo・DOI 10.5281/zenodo.23183438・CC BY 4.0）から取る。各 run の SHA-256 は `experiment/data.md` 24〜29 行。取ったら SHA-256 を照らす。⚠️ 生ログを外部の LLM（Codex を含む）に送らない。Mac に run があるなら Mac で回してもよい（memory の機械ごとの引き継ぎ）。
2. **走らせる前に手順と判定を固めて記録する**（結果を見た後の探索なので、何を見るかを後から選ばないため）。判断 244 として decisions.md に書き、commit してから走らせる。
   - 分析 1: 別の規則の候補（例: 句読点の鍵で閉じない／Backspace で読みを消し切ったら閉じる／Tab で予測の候補を選んだらセッションを続ける）。各規則を 1 つずつ足す形か、まとめた形か。比べる量（主の範囲の層ごとの recall・precision と pooled、参照と規則の行の比べ＝今の「reference vs specified rows」と同じ照合と指標）。判定の言い方（閾値は置かない。今の規則との差を区間つきで示す）。ロガーの実装ではなく規則の予測で評価すること（実装は変えない）を明記。
   - 分析 2: 長さのそろえ方（同じ場面の句から、読みの文字のキーの数が等しい（または ±k の）候補だけを囮にする）。K の値（候補が足りない試行の扱い）。特徴集合（`no_time`・`counts_only` と D13 の 2 つ）。判定は登録の近似の偶然の規則を探索として当てる。
3. **走らせる**: 凍結のコードを変えず、読み込んで使う探索のスクリプトにする（D13 の作法）。結果の JSON と、値を表に写す道具（`manuscript/tools/results_tables.py`）への追加。selftest と変異で道具を確かめる（memory「Acceptance self-test」）。
4. **原稿に入れる**: 本文は各 1 段落と表か図 1 つまで（paper-write「足すより移す」・本文 11,854 語から大きく増やさない）。詳細は補遺の新しい節。分析の地位は方法の §Status の 1 文と、Open Practices の「結果を見た後に足したもの」に開示する。考察の軸の言い方を、結果に合わせて直す（例: 別の規則で一致が上がれば「規則が一致を決める」を実証として書ける。上がらなければそう書く）。AI の宣言に 12 月の追加の分析を書く。
5. **build と測定**: `bash build.sh C:/ppm-submission/tpl <out> --submission`（エラー・未定義・`\rv` の未生成 0）。本文の語数（BRM の 6 本と同じ測り方: scratchpad にあった `brm-tools/scripts/measure.py`。無ければ `paper-write/brm-shorten/length-log.md` の定義で書き直す）・抄録（`paper-write/brm-shorten/abstract_words.py`）を `length-log.md` に追記。
6. **attack-me round 4**（stage `manuscript`・同じ立場と接地の文献・`round-3/panel.md`）: 役ごとの引き継ぎは `round-3/verdict.md` の Z 番号から作る。Codex も加える（研究者の OK 済みの扱いだが、round ごとに問う規則なので問う）。接地の本文は round 3 の `tmp/sources/`（gitignore・残っていればそのまま使い、SHA-256 を照らす）。
7. **記録と出荷**: 判断 244 以降。原稿の変更は PR にする（git-workflow ルール 6）。完了時は `/finish-task` の手順（code-reviewer ∥ security-checker ∥ `/cross-review`）。

## 今の状態（12-22）

- 枝 `docs/ime-brm-shorten` は origin に push 済み（最後は判断 242 の commit）。PR はまだ作っていない（原稿の変更 3 commit: `fdaa6419` 補遺の仕組み・`f2abb0bf` 縮めた版・`71d0d8f1` round 3 の直し）。
- `C:/ime-submission/` は提出した版のまま（作り直していない・送っていない）。
- 公開 repo（v1.0.2）と Zenodo のプレプリントは 10-10 の原稿のまま。新しい版を出すかは研究者が決める（急がない）。
- 研究者がまだ読んでいないもの: 縮めた版の全文。AI の宣言の "the author checked and approved it" は、研究者が読んで承認するまで事実ではない。
- 比例誤差の図: 保留（限界にも書いていない）。

## してはいけないこと（CLAUDE.md・memory から）

- 事前登録の記述・逸脱の記録・データ・生成済みの値（`generated/values.tex` と既存の `generated/*.tex`）を書き換えない。新しい分析の値は新しいキーで足す。事前登録の主の推定は主のまま。
- 探索の分析は、走らせる前に手順と判定を記録する。結果を見てから比べる量や規則の候補を足さない（足すなら、そう開示する）。
- 打鍵の中身・生ログ（NDJSON・セッションの jsonl。合成入力も含む）を外部の LLM（Codex を含む）に送らない。
- 論文の成果物は学術的な英語で、GSE に触れない。評価の語（good など）を推定に使わない。
- LaTeX のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない。Edit か Write で作った .py で行う（12-22 にも heredoc の置換で 2 回壊れた）。
- 開発の repo で `git add -A`・`git add <dir>` を使わない。.steering だけの commit は push だけ。応答は日本語で、★ や ⚠️ を多用しない。
- BRM・編集部への連絡は研究者の承認なしにしない（今は送るものは無い）。
