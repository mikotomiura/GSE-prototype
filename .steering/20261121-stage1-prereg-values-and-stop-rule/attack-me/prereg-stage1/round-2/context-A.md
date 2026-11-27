# context A —— 査読者役と監査役に渡すもの（stage: prereg・round 2）

対象物: 段 1 の事前登録の下書き（凍結の前）。研究者本人を除く確認の参加者 3 名が、56 日間、PC の打鍵・ポインタ・フォーカスの記録と、無作為の時刻の短い問い（詰まりの申告 C4）を出す。凍結の後に記録を 3 段に分けて開ける。

## 読んでよいファイルの一覧（これだけ・絶対パス）

| ファイル | 印 | 中身 |
|---|---|---|
| /Users/johnd/GSE-prototype-prereg-values/docs/preregistration-stage1.md | 本文 | 事前登録の下書き（対象物） |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261127-stage1-analysis/README.md | 補足 | 解析の script の説明 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261127-stage1-analysis/conditions.md | 補足 | 本文が一意に決めていなかった点を script に写した条件・まだ実装していない点 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261127-stage1-analysis/SEED | 補足 | 乱数の種 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261127-stage1-analysis/scripts/judge.py | 補足 | 判定の関数（H1〜H3・S1-A3・S1-A7・H4b） |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261127-stage1-analysis/scripts/episodes.py | 補足 | 停滞の検出・カードの区間の除外・E1 連結 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261127-stage1-analysis/scripts/records.py | 補足 | 記録の読み取りと申告の表 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261127-stage1-analysis/scripts/mhd.py | 補足 | MhD の当てはめと較正 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261127-stage1-analysis/scripts/late.py | 補足 | 手跡の後期の記述 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261127-stage1-analysis/scripts/analyze.py | 補足 | 解析の入口・3 段の開け方 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261121-stage1-stop-rule/conditions.md | 補足 | 終了判定（S1-G2）の条件 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261121-stage1-stop-rule/scripts/stoprule.py | 補足 | 終了判定の script |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261103-stall-candidates-c1c2c6/candidates.py | 補足 | C0・C1・C2 の検出器（解析が読み込む部品） |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261128-stage1-interval-coverage/conditions.md | 補足 | 区間の被覆の模擬の条件（回す前にコミット） |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261128-stage1-interval-coverage/notes.md | 補足 | 被覆の模擬の結果の読み方と限り |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261128-stage1-interval-coverage/results/coverage.md | 補足 | 被覆の模擬の結果の表 |
| /Users/johnd/GSE-prototype-prereg-values/experiments/20261128-stage1-interval-coverage/scripts/coverage.py | 補足 | 被覆の模擬の script |

印の根拠: 事前登録には頁や語数の上限が無い。凍結でハッシュを取る固定の根拠（本文 S1-G1 の (2) の解析の script・S1-G2 の終了判定）を補足とした。

⚠️ 一覧の外（本文が名指す ADR・`.steering/` の作業記録・他の実験の notes）は読まない。本文がそれらを出典として引くのは、査読者には見えない内部の文書である（見えないこと自体は指摘してよい）。

## 測った値

- 本文: 593 行・約 69,000 字（日本語）。round 1 は 549 行・約 60,000 字。項目 47（S1- で始まる）、うち種別「判定」28（round 1 は 30。S1-B6 を記述に、S1-F8 を手順に改めた）。round 1 の後の直しは本文の冒頭の 2026-11-28 の改訂の行にまとめてある。
- 本文には、研究者本人の探索の記録の集計（件数・率・分位）が「値の材料」として書かれている（探索であって確認には使わないと本文 S1-G1 にある）。

## 投稿規程

- 置き場は事前登録の公開サービス（凍結の後に公開する予定）。分量・書式の規程は「規定なし（該当の文を取得していない）」。e（規程への適合）は、事前登録として欠けている要素（例: 解析の分岐の固定）の観点で見る。
