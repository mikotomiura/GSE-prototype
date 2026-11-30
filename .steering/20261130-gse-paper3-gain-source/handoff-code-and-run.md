# 次のセッション: 凍結した条件（第 6 版）のコード・門・HP Z2 の本計算・論文への持ち込み

> 作成: 2026-11-30（Mac のセッション）。枝 `exp/gse-per-person-gain-source`・worktree `~/GSE-prototype-gain-source`。

## 入口の文

```
~/GSE-prototype-gain-source の .steering/20261130-gse-paper3-gain-source/handoff-code-and-run.md を読んで、その手順を行って。
```

## ここまで

- 条件 `experiments/20261130-gain-source/conditions.md` を第 6 版で凍結した（commit df786b59・判断 6）。attack-me prereg を 5 round 回した（推移 major → major → major → minor → minor・Codex は毎回別枠で major）。記録は `attack-me/prereg-gain-source/round-1`〜`round-5/verdict.md`、判断は `decisions.md` の判断 1〜6。
- 計算の中身（第 6 版）:
  - F: 共有 hmm3（HP Z2 で当て直し、tau-extend の書き手ごとの値と照らす）の放出を、周辺が本人の頻度（共有の周辺へ τ で寄せたもの）に一致するように共通の記号の重みで傾け（EM なし）、同じ共有に対する本人 hmm3 の得と比べる。φ = 中央値の比。
  - S: 第 2 の null の生成で、書き手の安定な違い W（保存済み）・約 10 セッション持ち越すセッションの違い P・持ち越さないセッションの違い I（対照）を植え（3e-2）、同じ種で対にした差 U = (m_c − m_I)/g* の 10 種の中央値で読む。N（違いなし・保存済み）は補足。
  - 本文: 結果に依らず貢献 (1)・考察の第 1 文を弱める・節 3.5・補足 S8・限界・Code availability・補足の節の一覧・要旨に 1 文。新しい小節（節 4.6 の後）に固定の第 2 段落と結果の第 3 段落。
- コード: `scripts/drift.py`（P・I の生成・ρ = 1 で sens の build と母数・系列が一致することを Mac で確かめた）はコミット済み。`scripts/gs.py`・`text.py`・`selftest.py` は第 1 版の下書き（未コミット・作り直す。0 次の当てはめ・保存済みの複製の読み・英文の書式の部品は流用できる）。

## 手順

1. `reproducibility-discipline`・`verify-before-claiming`・`subagent-delegation` を読む。実装は Sonnet でもよい（CLAUDE.md のモデル選択・研究者が決める）。
2. 条件の D1〜D7 のとおりにコードを書く（読み込む tau-extend・sens・第 2 の null のコードは写さず SHA-256 で照らして読み込む・窓の歩みの比べの `pins.py`・`swap.py` の組み方を参考に）。
   - F の駆動・S の駆動（`run_synth` の `fit_full`・`fit_excl`・`writer_job` に W の番号を渡す）・集計・読み（D4）・英文の組み立て（D5・語数の規則と凍結の時の語数を P-TEXT で確かめる）・`run.sh`（D7 の順と門の表）。
3. Mac で門（偽の m0）と変異 n1〜n12 を通す。名指しの門が赤になり、ほかに赤になる門が確かめた一覧と一致すること。時間を測る。
4. /cross-review（Codex を加える・コードと条件の diff だけを送る）。
5. HP Z2 の引き継ぎを書く（窓の歩みの比べの `handoff-hpz2-run.md` の形・Python 3.11.9・numpy 2.4.4・`DATA_DIR`・m0 の npz・tau-extend の書き手ごとの値の置き場・INPUT_MANIFEST）。HP Z2 での実行は研究者が行う（約 6 時間＋F）。
6. 結果が来たら notes（読みは機械で組み立てた文を逐語で）→ /cross-review → 論文 3 の枝へ要約（paper-write Step 4・length-log）→ attack-me round 3（論文の revision-integrated）→ venue-fit の当て直し。論文の枝の判断 8 の 2 を閉じる。

## してはいけないこと

- 凍結した条件の読み・区切り・英文を変えない（D7 の表の門・コード・環境の直しだけ）。
- 窓の歩みの比べ（第 8 版）と S14 の英文・数を変えない。
- 実データの書き手ごとの値・打鍵の中身を外部の LLM（Codex を含む）に送らない。
- S が終わるまで F の値を書かない・表示しない。削りの判断まで `replicates/` を開かない。
