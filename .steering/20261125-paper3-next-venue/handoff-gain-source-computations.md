# 次のセッション: 得 0.19 の出どころを確かめる 2 つの計算（論文 3 の判断 8 の 2）

> 作成: 2026-11-30（Mac のセッション）。研究者の選択（判断 8）: attack-me revision-integrated round 2 の深さへの答えとして、査読者の案 2 つを両方足す。どちらも条件を先にコミットし、事後（post hoc）の印を付けて論文 3 に入れる。

## 入口の文

```
~/GSE-prototype-paper3 の .steering/20261125-paper3-next-venue/handoff-gain-source-computations.md を読んで、その手順を行って。
```

## ここまで

- 論文 3（枝 `docs/gse-paper3-per-person-learning`・worktree `~/GSE-prototype-paper3`）は commit 9fd7d9ad。窓の歩みの比べ（節 4.6・S15）を入れ、attack-me round 2（major・E は「直してから回す」）の直しを入れた。記録は `attack-me/revision-integrated/round-2/verdict.md` と判断 8。
- 窓の歩みの比べ（枝 `exp/gse-per-person-window-overlap`・worktree `~/GSE-prototype-window-overlap`・`experiments/20261127-window-overlap-dose/`）は型 2（記号の数をそろえると同じ程度に縮み、差が残るという予測を支えない形）。条件は第 8 版（置き場だけ・判断 15）。比べの作り（独立な情報がそろわない）のため決着は弱く、査読者は「得 0.19 が何を測っているか」は特定されていないと見た。
- 査読者の 2 つの案（round 2 の review-R1.md の M1 と review-R3.md の M4）:
  - **(R1) 0 次の差**: 本人の 0 次（記号の頻度だけ）のモデルと、共有の 0 次のモデルの差を、HMM3 の得（本人 hmm3 − 共有 hmm3）の横に並べる。同じ平滑と同じ τ の選び方。得のうち書き手ごとの記号の頻度（周辺分布）の差で説明できる分を見る。S12 で並べ替えても得の 3〜5 割が残ったこと、S14 で頻度だけの基準線が遷移の表と同じ T だったことが、この方向を示す。
  - **(R3) 差を植えない合成での HMM3 の得**: 第 2 の null（書き手の差を植えず、全員の訓練の単位に当てた共有 ar3 から生成・`experiments/20261113-null-from-shared/`）の合成の書き手で、本人 hmm3 − 共有 hmm3 を測る。書き手の差が無くても 0.19 規模の得が出るなら、得は比べの弱さ（構造の誤り）の産物と読める。出なければ、得は訓練と評価の近さ（人・時間・話題）を構造の誤りが増幅したものとして読み直す。

## 手順

1. `reproducibility-discipline`・`verify-before-claiming`・`subagent-delegation`・`paper-write` を読む。CLAUDE.md のモデル選択では実装は Sonnet（研究者が決める）。条件の設計は Opus。
2. 枝を切る（例 `exp/gse-per-person-gain-source`。`exp/gse-per-person-window-overlap` から切ってよい）。実験の dir は `experiments/20261130-gain-source/` など。論文の枝には要約だけを持ち込む。
3. 既存のコードの出どころを確かめる。
   - 主の当てはめ: `experiments/20261104-timeseries-tau-extend/scripts/`（`ml.py`・`hmm2.py`・`data.py`）。
   - 第 2 の null: `experiments/20261113-null-from-shared/`。第 1 の null: `experiments/20261110-per-person-sensitivity/`。
   - 窓の歩みの比べのコードの組み方（S13 のコードを写さず SHA-256 で照らして読み込む・`sys.modules` の差し替え・合成の門）: `experiments/20261127-window-overlap-dose/scripts/`。
4. 条件を `conditions.md` に書き、コードと実データより前にコミットする。決めること:
   - (R1) 0 次のモデルの定義（26 記号の頻度・基の平滑・τ の格子と選び方は主の解析に合わせる）、比べる量（本人 0 次 − 共有 0 次、HMM3 の得との比や差）、パネルと k（CoAuthor 15-session・k = 5・15）、読みの文の型（頻度の差で得の大半が説明される／されない、の区切りは結果の前に）。
   - (R3) 第 2 の null の書き手の数・記録の長さ・種の数（S10 と同じ）、測る量（本人 hmm3 − 共有 hmm3 の中央値と、実データの 0.188・0.165 との比べ）、読みの文の型。
   - どちらも本文に入れる英文の雛形と置き場を、窓の歩みの比べの D5 のように先に決める（置き場は今回の attack-me の教訓どおり、本文の 1 か所にまとめ、留保は定義の後に置く）。
5. 条件は凍結の前に attack-me（stage prereg・Codex を加え、既知の未決を渡す）にかける。minor が 2 回続いたら閉じる。
6. コード・陽性対照・変異（合成のデータだけ）→ 時間の見積もり → 本計算。計算の場所は Mac か HP Z2（窓の歩みの比べでは Mac の BLAS で端の再現が外れた。再現の門を S13 などの既知の値で置くなら、HP Z2 で回す前提にする）。
7. notes を書き（読みは機械で組み立てた文を逐語で）、/cross-review（Codex を加える）。
8. 論文 3 に要約を入れる（paper-write Step 4・length-log。足す分は移す・まとめるで埋め合わせる）。そのあと attack-me round 3（同じ立場・同じ文献・carryover）。閉じたら venue-fit の当て直し（判断 4・手順 7）。

## 並行してよいこと

- S14・S15 のコードと集計の値を公開 repo（per-person-keystroke-models）に入れる。書き手ごとの値は出さない。本文の Code availability は「投稿前に入れる」と書いてある（判断 8）。

## してはいけないこと

- 窓の歩みの比べ（第 8 版）と S14 の英文・数を変えない。
- 実データの書き手ごとの値・打鍵の中身を外部の LLM（Codex を含む）に送らない。送るのは条件・コードの diff・集計値・原稿の tex だけ。
- 結果を見てから読みの文や区切りを変えない（変えるなら新しい版として凍結し直し、逸脱として記録する）。
