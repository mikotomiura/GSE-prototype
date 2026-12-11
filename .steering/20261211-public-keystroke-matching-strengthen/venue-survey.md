# 投稿先の調べ（2026-12-11）

集め方: 2 系統（privacy・開示制御／教育データ・作文研究）をサブエージェント（Sonnet・WebSearch と WebFetch だけ）で並列に集め、判断を左右する JPC・TDP・JEDM・JLA の 4 点はメインが別のエージェントで原文を取り直して逐語で確かめた（下の「確」）。それ以外は 1 回の取得か、検索の要約だけ（「要」）。

## 表

| 候補 | 範囲の近さ（最近の近い論文） | 長さ | 費用 | プレプリント | 査読 | 判定まで |
|---|---|---|---|---|---|---|
| JEDM | 近い。Edwards et al. 2023「Review of CSEDM Data and Introduction of Two Public CS1 Keystroke Datasets」（非識別化した打鍵のデータの公開）・Stinar et al. 2024「An Approach to Improve k-Anonymization Practices in EDM」（守りと有用性）。攻撃の評価は無い | 規程に上限なし（未確認） | 確: "There are no article processing charges, submissions fees, or any other costs required of authors" | 要: "permitted and encouraged to post online a pre-publication manuscript" | 確: 匿名化した原稿なら二重盲検 | 確: "aims at evaluating papers within three months" |
| TDP | 近い（題だけで判断）。2026 の「Issues in Estimating Reidentification Risk Using Log-Linear Models…」・membership inference の評価 2 本など、再識別と開示の危険の論文が続く | 規程に上限なし | 確: "no publishing costs (diamond open access)" | 規程に記述なし | 確: 単盲検（著者名は見える） | 確: 3〜4 か月 |
| PoPETs 2028 Issue 1 | 近い（Powar & Beresford 2023 の SoK・既に引用済み）。1 回目は quick reject | 本文 12 頁 | 費用なし | 査読中の公開は「discourage」 | 二重盲検・反論 250 語 | 約 2 か月。締切は 2027-05-31 ごろ（cfp28 は未掲載・推定） |
| JPC | 範囲の文は合う（disclosure limitation）が、最近の号は DP の手法の論文で、公開物の照合の評価は見当たらない | 上限なし（抄録 300 語） | 確: "a publication fee of $500 for each accepted manuscript"（2025-04-01 から・免除の記述なし） | 確: arXiv・SSRN を許す | 規程に記述なし | 記述なし |
| JLA | 範囲の文に privacy と data stewardship。近い論文は Khalil & Ebner 2016（概念の論文）だけ | 確: 研究論文は抄録を含め「generally no longer than 8,000 words」（今の本文は 11,060 語） | 費用の記述なし（diamond OA） | 確: 公開を勧める | 要: 二重盲検 | 記述なし |

外した候補: J. Cybersecurity（全面 OA で APC 約 2,000 USD・要）、Computers & Security（購読の道は無料の見込みだが未確認・近い論文なし）、ACM TOPS（2026-01-01 から全面 OA で APC か免除・所属なしは困窮の証明にならない・要）、Data & Policy・Patterns（APC）、BRM（別の論文が投稿中・範囲が心理学の方法）、IEEE TLT（14 頁・無料の道は未確認）、JoWR（範囲が書く過程そのもの・判断 58 で外した）、JOS・SJ-IAOS・PSD（規程を取れず・最近の近い論文なし）、IEEE TDSC（別の論文が査読中）。UMUAI は別の論文が不採録になった先で、範囲も外れる。

## 落ちた先・査読中の先の扱い
- PoPETs: 本論文が 2026-12-11 に quick reject。cfp27 の規程で 2028 Issue 1 から再投稿できる。
- JEDM: 別の論文（論文 1・2）が 2026-11-27 にデスクで不採録（新しい寄与が無い）。本論文は未投稿。同じ編集の目に通るので、防御の貢献が新しい寄与として立つことが条件になる。
- IEEE TDSC: 別の論文（打鍵版の論文 B）が査読中。避ける。
