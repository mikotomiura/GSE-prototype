# 次のセッション: IME の論文（BR-Org-26-1306）の縮めた版を完了時に点検し、PR にする

> 作成: 2026-12-23（G-GEAR）。枝 `docs/ime-brm-shorten`（worktree `C:/wt/ime-brm-shorten`・push 済み）。記録は `.steering/20260927-ime-observation-paper-eval-design/decisions.md`（最後は判断 252・次は 253）。前の引き継ぎ `next-session-ime-paper-round4-fixes.md` の手順 1〜5 は終わった（判断 248〜252）。

## 入口の文

```
.steering/_handoff/next-session-ime-paper-round4-review-pr.md を読んで、IME の論文の縮めた版の完了時の点検と PR を進めて。
```

## 今の状態（12-23）

- round 4 の直し Y1〜Y23: commit `16113565`（判断 251）。
- 探索の分析 3（持続時間の差と平均の関係）: スクリプト `04d55996`・照合の直し `d7f62e60`（1 回目は Python の版の違いで照合の出力の SHA-256 が合わずに止まった・判断 249）・結果と実行の記録 `3964e6ea`・値と本文 `3b0bcbfd`。結果は判断 250。
- 本文 12,498 語（目標 12,500 語以下）・抄録 249 語・雑誌の体裁 42 頁・補遺 246 頁・本文の表 8・図 4（`length-log.md`）。build のエラー・未定義・`\rv` の未生成・頁のはみ出しは 0。
- まだ PR を出していない。原稿の変更は `fdaa6419`・`f2abb0bf`・`71d0d8f1`・`9adb89c3`・`8e0e5373`・`c0a60606`（前の回）と `16113565`・`04d55996`・`d7f62e60`・`3964e6ea`・`3b0bcbfd`（今回）。
- round 5 は、研究者が全文を読んで直しを入れた後に回す（判断 252）。AI の宣言の "the author checked and approved it" は、研究者が読むまで事実ではない。

## 手順

1. **始める前に**: `git fetch` して枝の状態を測り直す。Skill `subagent-delegation`・`verify-before-claiming`・`git-workflow` を読む。判断 248〜252 を読む。
2. **完了時の点検**（`/finish-task` の Step 3 の形・1 メッセージで並列）:
   - `code-reviewer` と `security-checker`（model を明示・範囲は `git merge-base origin/main HEAD`..HEAD のコミット済みのうち `papers/ime-observation/` と `.steering/20260927-…/`・禁止〔`kit/check.sh` を回さない・ファイルを書かない〕・締切 15 分）。とくに見てほしい所: `kit/analysis/explore_dwell_proportional.py`（再現の照合の許容・`same_result` が無視する鍵が `inputs_sha256/match` だけか・bootstrap の種）、`manuscript/tools/results_tables.py` の `read_dwellprop`（拒むべきものを拒むか）と `abandonkappa` のキー、本文の値の読み（`\rv` と手書きの文の食い違い）。
   - `/cross-review`（Codex）: `scripts/run-codex-review.sh <base>..<head> -- papers/ime-observation` をパスを限って 2 巡（1 巡目は自文書と他文書の矛盾・2 巡目は足した規則の境界条件）。出力は scratchpad。回す前に `C:\GSE-prototype\.codex\budget.json` と origin/main の台帳の当日分を見る。⚠️ 生ログ（NDJSON・`obs.jsonl`・`plan.jsonl`）と `experiment/results/exploratory/dwell_proportional_*.json` の `pairs`（組ごとの値）を Codex の入力に含めない。差分が大きければ `results_tables.py`・`generated/` を除いて回す。
   - 指摘は一次で確かめてから直す（判断 253 以降に採否）。直したら selftest（`kit/analysis/explore_dwell_proportional.py --selftest`・`manuscript/tools/results_tables.py --selftest`）・`--check`・build・語数を測り直す。
3. **PR**: origin/main を取り込む（`git merge origin/main`・force しない）→ push → PR（本文は日本語・末尾に指定の 1 行）→ CI 緑なら merge → main の CI を確かめる（git-workflow ルール 6）。⚠️ feature/* でなく docs/* の枝。CI の重複起動に気をつける（memory）。
4. **研究者に渡すもの**: 縮めた版の PDF（`bash build.sh C:/ppm-submission/tpl <out> --submission`）。研究者が全文を読む段。読んだ後に round 5（判断 252）。release 1.0.3 は次に誌に出す時（判断 247）。

## その後の順序（2026-12-23 に研究者と確かめた）

1. 上の手順 2・3（完了時の点検と PR）。
2. **人のデータを入れるかの確かめ**（研究者の言: 数名の打鍵データについて、二次利用の同意は得た）。データは Drive の `ユーザー検証_All`（`1PUVrwESc5DG0blv6Bfo4k14XEzL-oT9K`・Phase別・Observation・Stage・Gate、age で暗号化した GSE の記録）。中身は開いていない。公開はしない（段 1 の同意文「記録そのもの（加工したものを含む）は公開しません」・G1 の同意文「打鍵の生ログは公開しません」）。
   - (a) **BRM の倫理の規程を一次で取る**（Springer の Ethical Responsibilities of Authors と BRM の Submission guidelines の倫理・同意の節。`curl` で cookie を持たせる、止まれば Chrome）。人を対象にしたデータに倫理審査の承認か免除の理由を求めるか。研究者は所属大学で審査を通せない（ADR-039 の 10-11 の注）。求めるなら、人のデータはこの論文に入れられない。
   - (b) **何が成り立つか**（12-23 にメインがスキーマで確かめた・実データは見ていない）:
     - 参照の入力欄のログが無いので、主の一致（recall・precision・持続時間の差）は人の打鍵では測れない。
     - G1 の書き写しのブロック（打つ文章が分かっている）で、問 4 の照合の攻撃を人の打鍵に当てられる見込み。研究者本人の試し（`experiments/20261011-g1-copy-self-trial/notes.md`）がある。制約: G1 のアプリ v0.1.29 以前は句読点と記号を `other` にまとめる・1 人 2 ブロック・数名。
     - 自然な作業での不一致の場面の頻度: GSE の `KeyCategory`（`src-tauri/src/analysis/anonymize.rs`）は Tab・Space・Backspace・Enter・Escape・SentencePunctuation（ピリオドとコンマ）を区別する。→ 変換中の Tab（S10 の型）と読みの中のピリオド・コンマは数えられる。マイナス（長音）は Punctuation に 17 キーと畳まれて区別できない。読みを Backspace で消し切ったか（S6 の型）は文字のキーの中身が無いので近似しかできない。ライブ変換の設定は記録が無い。記録に `ImeShadow` の行が実際にあるか・版ごとの違いは未確認。
   - 入れるなら探索（結果を見た後）として手順を走らせる前に記録し、開示する。本文は 12,500 語の上限に張りついているので、入れる分は移すかまとめる。入れるかは研究者が決める。
3. 研究者が、round 4 の直しを入れた版を全文読む（Drive の `ime-observe_revision`〔`1S_6eCGt0MpPqjSLMc6uzdffvTNy3dKng`〕に 12-23 の版の PDF 3 つを置いた。人のデータを入れるなら、入れてから置き直す）。
4. round 5（判断 252）。

## 研究者に伝えること（判断 251 の最後）

- 分析 3 の散布図で、macOS の差は組の長さとともに正と負の両方へ広がる（扇形）。速度をまとめた傾きが 0 に近いのは、両方向の広がりが打ち消し合う結果でもある。走らせる前の読み方は傾きだけを決めたので、この読みを本文に書くなら探索の中の事後として開示が要る。書くかは研究者が決める。

## してはいけないこと（CLAUDE.md・memory から）

- 事前登録の記述・逸脱の記録・データ・生成済みの値（`generated/values.tex` の既存のキーと既存の `generated/*.tex`）を書き換えない。新しい値は新しいキーで足す。
- 探索の結果を見てから比べる量や規則を足さない（足すなら開示する）。
- 打鍵の中身・生ログを外部の LLM（Codex を含む）に送らない。
- 論文の成果物は学術的な英語で、GSE に触れない。評価の語（good・closely など）を推定に使わない。
- LaTeX のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない。Edit か Write で作った .py で行う。
- 開発の repo で `git add -A`・`git add <dir>` を使わない。.steering だけの commit は push だけ。応答は日本語で、★ や ⚠️ を多用しない。
- BRM・編集部への連絡と Zenodo の publish は研究者の承認なしにしない。
- サブエージェントには model を明示し、入れ子にしない。範囲・禁止・締切を書く。
