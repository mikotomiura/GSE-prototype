# 次のセッション（Mac）: 照合の論文 —— attack-me round 1 の直し（JEDM）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-attack-me-r1-fixes.md を読んで、照合の論文の attack-me round 1 の直しを進めて。
```

## 済んだこと（2026-12-12）
- attack-me round 1（stage manuscript・JEDM 版・commit 227d921d）: R1〜R3 major・E「直してから回す」・Codex major・偽陽性 0。接地の引用は全件在った。
- 研究者の対応の決定は判断 17（4 問とも推奨）。題は残す・寄与は C2→C1→C3・命題 1 は e^{2ε} の上限も書き P を判定し直す・直す一覧は全部承認。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 15〜17、`tasklist.md` の 4。
2. `.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-1/verdict.md`（一致の表 A〜O・1 人だけの指摘・直す順 1〜9）。細部は同じ dir の review-R1〜R3.md・review-E.md・audit.md・review-codex.md。

## やること（verdict の 4 の順）
1. 判断 17 の 1〜3: §7 の主表に 2/N の線を事前登録の外の読みとして当てる（既存の区間で）・抄録に「22 倍は総文字数だけの床」・序論と抄録の寄与を C2→C1→C3・命題 1 の前提と e^{2ε} の上限・P の判定し直し（make_tables.py が表と図を作るので、そこで判定を直し、ε = 0.5 の P が M になることを確かめる）・上下限が外部の固定値でないこと。
2. 一般化と判定の語: 抄録と結論の「aggregate quantities that research uses」を課題ごとの順位相関に限る（回帰 0.94・125 人では ε = 8）・undefined の D は手順では d = ∞ で lost（notes.md 529・561 行）と本文の基準に書く・条件つき順位の "prevented by measurement" を "not detected by the attackers tried" に・"A release that gives each writer's score cannot be kept apart"（withhold.tex 48）に「有用性を保ったまま」・結論の「the score points to it」を本文の "part of the failure" に合わせる・4.4→31.2 倍（分析 9 の攻撃者）と 7.45 倍（分析 12 の攻撃者）の対応・§3.5 の「得点を使わない」の仮定と §8 の攻撃者。
3. 有用性: 抄録・C1・結論の主張を「ε = 1 から全指標 0.05 以内」を前に。指標ごとの符号の保存と課題ごとの誤差を付録の表に（集計の JSON `experiments/20261012-public-keystroke-matching/results/exploratory_defense_tau.json` から（中に指標ごと・課題ごとの値があるかを先に確かめる。無ければ研究者に問う）。値は読む前に数え方をコミット）。0.1 を選んだ理由。
4. DP の報告: 隣接の定義・単位・変種（純粋な ε と zCDP）・感度・配分・並列合成・総額の小さな表。zCDP の 2 文（withhold.tex 203–205）を回帰の文へ。「1 指標なら ε = 0.25」は単独の公開の値と明記。n 対 ε の式（k = 1・10）。
5. 範囲の門: 抄録の第 1〜2 文・序論の第 1 段・キーワードに student・educational data。DP で統計量・相関を出す先行研究 3〜4 本（citation-ssot で references.md に登録・番号は枝をまたぐ採番に注意）。考察に EDM の文献へ戻る段。
6. 出す前の検査の手順 5〜8 行（候補の数・最低限の攻撃者・2/N の線・報告する量・通っても安全の証明ではない）。
7. 噛み砕き: 問い 1〜4 を序論で列挙・初出の語に 1 句・図 2 と表 4 の点の名を言葉に・図 4 の題を主張に。
8. 移す・まとめる: §5.4 の窓の規則・§6.2 のブートストラップ・§6.5・§6.8 の逸脱・§4.1 の確かめ・§7.2 の探索の段・§9.3 の Logs を付録へ。繰り返し（下限の但し書き・探索の地位・22 倍・1,200 人）を各 1 か所に。倫理の節を縮める（競技の主催者への通知は書かない事項のまま）。
9. 小さな直し: related.tex 27 "in this venue"・54 "It it"、references.bib の "Checked against …" の note 10 件、付録 F に事後の分析のコミットの ID と UTC の時刻、匿名の repo の中身の列挙、§7 は周辺区間と明記、31.2 の位置、R0 1.8% と R7(0.5) 2.2% の長さの値の 1 文、保持者の本文のずれは未検討と 1 文。
10. 組んで（誤り 0・未定義 0）、本文の語数（texcount）と readability.py を測り直し、図表を画像にして自分で見る。直しを一覧と照らして verdict.md の末尾に 1 行ずつ。判定の推移を見て round 2 を回すか研究者に問う（major だったので回すのが既定）。その後 /cross-review。

## 組み方・守ること
- 組み方は前の引き継ぎ（`_handoff/_used/next-session-public-keystroke-matching-attack-me.md`）の「組み方」のとおり。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
