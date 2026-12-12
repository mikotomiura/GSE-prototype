# 次のセッション（Mac）: 照合の論文 —— attack-me round 1 の直しの続き（5〜10・JEDM）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-attack-me-r1-fixes-2.md を読んで、照合の論文の attack-me round 1 の直しの続きを進めて。
```

## 済んだこと（2026-12-12）
- 直し 1〜4 は 1e37be29（数え方は d0eb82f1 で先にコミット）。私が決めたことは判断 18（寄与の番号を節の順に振り直し・課題ごとの誤差で主張に「4 課題の平均で」を添えた ほか）。研究者への報告がまだ。
- 7 の「問い 1〜4 を序論で列挙」、9 の「§7 は周辺区間と明記」「R0 1.8% と R7(0.5) 2.2% の 1 文」は済み。
- 組版は誤り 0・未定義 0・はみ出し 12。抄録は texcount で 300 語。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 17・18、`tasklist.md` の 4。
2. 同じ dir の `attack-me/manuscript-jedm/round-1/verdict.md`（表 A〜O・1 人だけの指摘・直す順）。
3. 前の引き継ぎ `_handoff/_used/next-session-public-keystroke-matching-attack-me-r1-fixes.md`（やることの全文）。

## やること（残り）
5. 範囲の門: DP で統計量・相関を出す先行研究 3〜4 本を関連研究に（citation-ssot で references.md に登録。番号は枝をまたぐ採番に注意。memory の citation-numbering-across-branches を見る）。考察に EDM の文献へ戻る段。（抄録・序論の第 1 段・キーワードの student・educational は済み）
6. 出す前の検査の手順 5〜8 行（discussion.tex の手引きの近く。候補の数・最低限の攻撃者（長さだけの攻撃者を含む）・2/N の線・報告する量・通っても安全の証明ではない）。
7. 噛み砕きの残り: 初出の語に 1 句（DP・ε・Kerckhoffs・Wagner の分類・同時区間・離散 Laplace・F̂）・図 2 と表 4 の点の名を言葉に・図 4 の題を主張に。
8. 移す・まとめる: §5.4 の窓の規則・§6.2 のブートストラップ・§6.5・§6.8 の逸脱・§4.1 の確かめ・§7.2 の探索の段・§9.3 の Logs を付録へ。繰り返し（下限の但し書き・探索の地位・22 倍・1,200 人）を各 1 か所に。倫理の節を縮める（競技の主催者への通知は書かない事項のまま）。付録の表 24（課題ごとの誤差）が「analysis 11」の小見出しの前に浮いているので位置を直す。
9. 小さな直しの残り: related.tex 27 "in this venue"・54 "It it"、references.bib の "Checked against …" の note 10 件、付録 F に事後の分析のコミットの ID と UTC の時刻（notes.md の実行の記録にある）、匿名の repo の中身の列挙、31.2 の位置（§8.2 の本文）、保持者の本文が最終稿とずれる場合は未検討と 1 文。
10. 組んで（誤り 0・未定義 0）、texcount と readability.py を測り直し、図表を画像にして自分で見る。直しを一覧と照らして verdict.md の末尾に 1 行ずつ（1〜4 の分も）。判定の推移を見て round 2 を回すか研究者に問う（major だったので回すのが既定）。その後 /cross-review（範囲は 4ac2b9af..HEAD の原稿と steering）。研究者に判断 18 を報告する。

## 組み方・守ること
- 組み方は `_handoff/_used/next-session-public-keystroke-matching-attack-me.md` の「組み方」のとおり（`bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`・表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`）。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
