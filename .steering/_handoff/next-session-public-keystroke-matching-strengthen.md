# 次のセッション（Mac）: 照合の論文 —— quick reject の後、防御と読みやすさで強める

作成 2026-12-11（判断 100 の後）。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-strengthen.md を読んで、照合の論文を強める設計を始めて。
```

## 今の状態

- PoPETs 2027 Issue 3 の #55 は 2026-12-11 に quick reject（講評は定型文・判断 100）。申し立てはしない。
- 投稿先は未定（PoPETs に戻るなら 2028 Issue 1 以降・cfp27.php）。ジャーナルを含めて調べてから決める（下のやること 0）。
- プレプリントは改訂版ができてから（判断 100 の 3）。Dr. Tian には今は知らせない（判断 100 の 4）。
- 最後に出した版: `keystroke-log-release-matching-submission-20261201.pdf`（SHA-256 `51c09d102b6e…`・判断 99 の追記 2）。

## 先に読むもの

1. `.steering/20261012-public-keystroke-matching-prereg/decisions.md` の判断 95〜100。
2. `.steering/20261020-public-keystroke-matching-manuscript/attack-me/manuscript-matching/round-6/verdict.md`（E の 2b・4c の読みやすさの数）。
3. `.steering/_handoff/_used/next-session-public-keystroke-matching-review-response.md` の「論文を強める案」。
4. `docs/adr/ADR-039-research-use-and-release.md` の D6 と、PR #417（書き手単位の差分プライバシーで過程の指標だけを出す研究の設計・main にマージ済み）の設計文書。

## やること（範囲と順は最初に研究者に AskUserQuestion で確かめる）

0. 投稿先の調べ（研究者の依頼・2026-12-11）: PoPETs に戻ると決めていない。ジャーナルを含めて候補を調べ、強め方と合わせて決める。投稿先で頁の上限・範囲・求める貢献（防御が要るか）が変わるので、設計より先に行う。
   - 目的（打鍵の記録を公開する側と PETs の評価の研究者に、出し方の材料を渡す）から候補を挙げる。分野は privacy・データ公開の統計的開示制御・学習分析・作文研究。
   - 各候補で、規程の原文（範囲・頁・費用・プレプリントの扱い）と最近の近い論文を見る（memory「投稿先は目的から選ぶ」: 規程の文だけで決めない）。費用は無料の道を先に（memory「無料で済ませる」）。
   - 既に落ちた先（JEDM・UMUAI・PoPETs）と、別の論文が査読中の先（IEEE TDSC）は扱いを明記する。
   - 結果を表にし、推奨と理由を添えて AskUserQuestion で研究者に決めてもらう。
1. 防御の貢献（案 2）: 加工の代わりに守れる出し方を設計し、同じ枠（下限の正答率 × 過程の指標）で測る。候補は (a) 過程の指標だけを出す、(b) 書き手単位の差分プライバシー。(b) は PR #417 の設計と同じ問いなので一緒に設計する。事前登録の外なので、手順を先にコミットしてから回す（分析 8 と同じ作法）。キャッシュは G-GEAR にあるので、計算は G-GEAR に任せる（memory「G-GEAR の作業は G-GEAR に任せる」）。
   - 中心の問い（研究者・2026-12-11）: 「結び付けを防げる出し方はあるか、あるならその出し方で過程の指標はどれだけ使えるか」。答えは有る・無いのどちらでも結果になるように、先に判定の基準（偶然の何倍以下を「防げた」とするか・指標の使える度合いの下限）を決めてから測る。
   - 既にある値から始める: 今の原稿の区間・数ごとの DP（探索・discussion.tex 60–62 行）は、ε = 1 で結び付けが 77.1%、ε = 0.5 でも 48.8% 残り、そのとき休止の指標の相関は 0.21 以下（付録の explore-dp-r0・explore-dp-score）。つまり今の DP は守れず、指標も壊れている。書き手単位はさらに雑音が大きくなる見込みなので、使える度合いの落ち方を正直に出す。
   - 試した攻撃者に頼らない保証が言えるのは DP の側だけ（今の結果は試した攻撃者の下限）。防御の節はこの違いを主張の軸にする。
2. 読みやすさ（案 4）: §4〜§7 の形と攻撃者の記号（R0〜R7・A0〜A4）を本文では言葉の名前にし、記号は表と付録へ。脅威の模式図を 1 枚。抄録の 1 文を短く。`paper-write/readability.py` で前後の数を測る。
3. 一言を作り直す: 新規性が「知見と脅威の枠組み」だけにならないよう、防御を入れた後の一言を、客観的な棚卸しから組む（memory「尖りは客観的な棚卸しから組む」）。
4. 強めた版に attack-me（Codex を含む）と /cross-review。

## 守ること

- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない。それらを外部 LLM（Codex を含む）に送らない。原稿の diff は Codex に送ってよい（判断 83）。
- 足すより移す・削る（本文の頁は投稿先の規程に合わせる）。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める（PR は研究者に確かめる）。
- 匿名の複製（期限 2027-04-17）は再投稿の版で作り直す。study repository を公開するときは `results/main_a4_without_cpu_writer.json` を入れない（判断 96）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion で聞く。
