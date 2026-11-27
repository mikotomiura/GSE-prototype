# 次のセッション: 段 1 の事前登録の attack-me round 1 の直しを入れ、被覆を模擬し、round 2 を回す（A-1 の残り）

作成: 2026-11-27。worktree `/Users/johnd/GSE-prototype-prereg-values`・枝 `docs/stage1-prereg-values-and-stop-rule`（push していない・PR 未作成）。前の引き継ぎ `next-session-gse-stage1-analysis-script-and-freeze.md` の 1〜3 は済み、4 は round 1 まで済んだ。

## ここまで（このセッション）

- §2 の（未定）を埋めた。S1-F3・F9・F10 は記述に下げた（判断 67）。
- E1 連結の形を決め（持続した再開か観測区間の終わりで閉じる・判断 68）、解析の script `experiments/20261127-stage1-analysis/` を書いた。判定の関数は `scripts/judge.py` の 1 か所にあり、本文が決めていなかった点は `conditions.md` に書いた。`bash run.sh selftest` は緑で、18 の変異はどれも赤になる。
- 終了判定の script を第 5 版にし、詰まりを S1-A3 の (i)〜(iii) で数えるようにした。
- 本人の記録では件数だけを確かめた（`scripts/count_check.py`・33 本・C0 の不一致 0）。gse-replay は `~/GSE-prototype-probe-wording/src-tauri/target/debug/gse-replay`（#441 の枝のビルド）を使った。この worktree には gse-replay のビルドが無く、空きは約 10 GiB（自前ランナーの下限は 8 GiB）。
- attack-me round 1 の判定は major。記録は `.steering/20261121-stage1-prereg-values-and-stop-rule/attack-me/prereg-stage1/round-1/verdict.md`。
- 研究者が直しを選んだ（判断 69）。

## やること（順に）

1. **判断 69 の直し**（`decisions.md` 判断 69 を読む）
   - (1) H1 に下限を置く（C0 の中の使える回答 30 件未満は判定不能）。支持の文に添える一文を固定する。
   - (2) H2・H3 を人の中の量にする。H3 は人ごとの AUC を件数で重みづけ、H2 は人ごとの差を件数で重みづける。区間は今の `day_weights` で、人を固定して日を引く。H1 と H3 の読みの規則を本文と `judge.py` に入れる。
   - (3) S1-B6 の件数の内訳を記述に下げる。
   - (4) カードの区間を [閉じた − 5 秒, 閉じた + 2 秒] にする（`episodes.card_spans`・本文 S1-B3）。終了判定の `stoprule.episodes_from_records` も同じ区間で落とす。C0 の不一致の記録の扱いは解析と同じく止める（監査役の指摘）。終了判定は第 6 版になる。
   - (5) 機械の直し 8 つ（verdict.md の「6 研究者に問うこと」と判断 69 の 5）。
   - 直したら、`selftest.py` に陽性対照、`check_mutations.py` に変異を足す。テストは守っている処理そのものを差し替えて確かめる（memory の guard-test-must-stub-guarded-action）。
2. **被覆と誤判定の率の模擬**（判断 69 の 3）。
   - 部品は `experiments/20261127-stage1-required-stuck-rate/scripts/pooled.py` の生成。ただし判定は `judge.py` から読み込む（模擬と解析で同じ関数を使う）。
   - 条件（帯 [0.90, 0.98]・格子・回数）は、回す前に新しい実験の dir の `conditions.md` に書いてコミットする。
3. **attack-me round 2**: 同じ立場・同じ文献で回す。
   - `panel.md` の URL と SHA-256 から `tmp/sources/` を取り直す（tmp は消していない。残っていればそのまま使う）。
   - 役ごとの `carryover-*.md` を書く（他の役の指摘は渡さない）。
   - Codex には、集計を伏せた写しと既知の未決の一覧を渡す。伏せる処理は、このセッションでは会話の中で書いた。手順を script にして残すとよい。
   - 判定の推移（round 1 は major）を見て、Step 5 で止める。
4. **凍結**: 3 名の C4 を開く前に、凍結のコミットを記す。
   - 同時に、解析の script の `conditions.md` に固定の印を付ける。
   - S1-F1 の種は凍結のコミットのハッシュから作る。
   - push と PR は研究者に確かめる。

## 守ること

- 本人の記録の中身・判定・推定・日ごとの値を出力しない（`count_check.py` は件数だけを出す）。記録の集計を Codex に送らない。
- gse-next（`~/Desktop/S1_実施用_macOS/`）を止めない。段 1 の途中で HMM を手で動かさない。
- 決めることは AskUserQuestion で、日本語で、推奨と理由を添えて聞く。
