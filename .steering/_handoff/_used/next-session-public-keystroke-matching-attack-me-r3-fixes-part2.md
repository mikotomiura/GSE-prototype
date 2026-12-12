# 次のセッション（Mac）: 照合の論文 —— attack-me round 3 の直し その 2（JEDM 版）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。前の引き継ぎ `next-session-public-keystroke-matching-attack-me-r3-fixes.md`（`_used/` へ移した）の続き。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-attack-me-r3-fixes-part2.md を読んで、照合の論文（JEDM 版）の round 3 の直しの続きを進めて。
```

## 済んだこと（2026-12-12）
- 分析 14: 手順と基準 031813fa → 台本と自己検査 9e7accc0 → /cross-review の直し（このコミットの次・notes の「実装で決めたこと（分析 14）」の末尾。判定は割合の側〔D_β ≤ 0.1 の引き直しが 95% 以上〕・文案は「係数の誤差の中央値が 0.1 以内」）。G-GEAR への引き継ぎは `.steering/_handoff/next-session-ggear-matching-analysis14-regression.md`。G-GEAR の結果待ち。
- 原稿 65d1e63f: A・C（抄録の書き分け・下端 14 倍・§9.3 を小節 `sec:discussion:check` に・段 2 の攻撃者を記録と書き手ごとの値で分ける・R4(8) N = 10 の反例）、直す順 2 の主な箇所（X・U の規則と 2/N の理由・"This bound" → B(2ε, N)・「最善」を 1 つずつ照合する攻撃者の中に・表 6 の判定を語に〔make_tables.py の PIT_VERDICT_TEX〕・図 3 の題・命題 2 を証明の範囲に・"the worst case" の言い換え・§8.4 の「判定できなかった」）、直す順 3 の主な箇所（表 7・C2・§9.3 の ε と平均の条件・「ε = 0.5 から」を ε = 1 に・22 倍を下端 14 倍に〔抄録・C1・表 7〕・抄録に exploratory と "we tried"・抄録の括弧を「全 10 が 0.1 以内に入る公開が 93%」に）、直す順 4（序論に MTurk の成人の 1 文・キーワード "writing process data"・§9.4 の student を条件つきに）、J（§2 の "the lesson is"）、回帰の文（抄録・C2・§8.3・§9.3・表 7・結論）を「別の公開物・より弱い保証・基準なし・1 回の実現」に限った。
- 組版は 0 errors・overfull 14（round 3 は 12）。本文 13,336 語（round 3 の 13,058 から +278）。抄録 300 語（texcount -1）。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 26、`tasklist.md`。
2. `attack-me/manuscript-jedm/round-3/verdict.md` の 4（直す順 5・6）と 2 の 1 人だけの指摘。
3. `git show 65d1e63f --stat` と差分（何を直したか）。

## やること（順に）
1. 直す順 5（移す・まとめる）: §7.2 の探索の段を 2 文に・§7.4（窓と開いた世界）を付録へ・§8.1 の B(ε)→B(2ε) の経緯・§8.3 の τa と sin と並列の合成・H1〜H3 の細部・単一の課題の誤差の細部を付録 G へ・0.020/0.050 と 4.4 → 31.2 の繰り返しを減らす・地位の説明を §6 に寄せる・§2 の "WHAT IS NEW" の後半を C2 に任せる。**本文を 13,058 語より減らす**（今 +278）。
2. 直す順 6 の残り: 負の対照 1.19 倍を表 6 の題に（R1）、分析 10 の区間が名目より狭いと図 3 の題に（R1）、ε の意味と選び方を表 7 の脚注に 3 文（R2）、8.9k/(nε) を表 7 の確かめの升目に（R2）、出さないと失うものを表 7 の What remains に 1 行（R2）、同時区間の範囲を段 3 に（R2）、自己申告のコミットと匿名の写しに履歴を含むことを付録に（R3）、ε_event（R3）、表 7 と結論の現在形を過去形に（監査 N6 の残り）、"floor" の 2 つの意味（監査 N7・抄録の "a floor reached from the length alone" と "These are floors"）、語の揃え（E m-2）・定義の順（E m-3）・噛み砕き（E の表）、Codex 1（"whatever else the attacker knows" を補助情報が書き手のデータと独立な場合に）・Codex 4（sin の写しは潜在の Pearson の復元ではない）。
3. 図 2 の参照線（長さの攻撃者と 2/N・make_tables.py の図の座標）。本文の判定が付録の表に依る件は図 3 で見える程度に。
4. 分析 14 の結果が push されたら Mac で集計の JSON を読み、notes に期待との比べを書き、回帰の文を残すか外すかを研究者に AskUserQuestion（推奨と理由を添える。ρ* が格子にあれば「ρ ≥ ρ* で係数の誤差の中央値が 0.1 以内（標本は固定）」、無ければ「格子の全域で耐えなかった」）。原稿に入れる値は D_β の中央値と ρ*・全 10 係数の割合・射影の影響。
5. 測り直し（組版・語数・readability・図 2・図 3・表 6・表 7 を画像で見る・overfull を 12 以下に）と verdict の 6 に直しの記録。判定の推移を並べ、次の round を回すか閉じるかを研究者に問う（R1〜R3 が minor なので、メインの確かめで閉じる案を推奨）。
6. その後 /cross-review（範囲は 4ac2b9af..HEAD の原稿と steering・Codex を含む）、匿名の repo の更新（判断 97 の手順・分析 9〜14。Force update の前に研究者に確かめる）。

## 組み方・守ること
- 組み方: `cd papers/keystroke-log-release-matching/manuscript-jedm && bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`。preprint は `bash build-preprint.sh <out-dir> /Users/johnd/paper-authors/keystroke-log-release-matching-preprint.tex`。表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`。読みやすさは `python3 -I .steering/20261020-public-keystroke-matching-manuscript/paper-write/readability.py papers/keystroke-log-release-matching/manuscript-jedm`。本文の語数は `texcount -sum -q -1` を本文の 10 節（introduction related threat-model data protocol attackers results withhold discussion conclusion）に当てた和。抄録は `texcount -1 -sum -q sections/abstract.tex` で 300 以下。
- 文献の番号: この枝の最後は V635（DPCopula）。足すときは全枝の最大を登録の直前に見直す。Daries et al. 2014 は入れるなら citation-ssot で一次を読んでから。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。round 3 の `tmp/`（接地の本文）は閉じるまで消さない。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
