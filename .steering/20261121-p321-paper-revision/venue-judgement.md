# 投稿先の判定（判断 38 の基準による・2026-12-18）

> 基準と重みは decisions.md 判断 38 に、候補を見る前に固定した。値には出典を付ける。規程の原文は Chrome で読んだもの（読んだ日 2026-12-18）。

## 一次で読んだ規程（Chrome）

### IST（Information and Software Technology・Elsevier）
- 出典: https://www.sciencedirect.com/journal/information-and-software-technology/publish/guide-for-authors
- (a) "Articles submitted for review should have a clear component of software engineering or address ways to improve the engineering and management of software development." 領域の列挙に "Empirical studies of all aspects of engineering and managing software development"。
- (d) "A research paper's maximum length is 15,000 words ... References and appendixes are part of the submission and count against the total number of words and that figures and tables count 200 words each." Short Communications 2,500 語（"new ideas, controversial opinions, "Negative" results"）。構造化要旨（Context・Objectives・Methods・Results・Conclusion）が無いと扱わない・300 語以内。
- (c) "Your submission will initially be assessed by our editors. If your submission is deemed suitable, it will typically be sent to be reviewed by a minimum of two reviewers"。
- (e) journalfinder の移送の頁: "Subscription — No publishing charge"。
- (f) journalfinder: Submission to first decision 7 days（Elsevier の表示値）。
- 原稿の長さ: 約 17,000 語（IST の数え方）→ 約 2,000 語を削るか付録を補足資料へ移す（付録も数えるので、補足資料のファイルに出す必要）。

### SCP（Science of Computer Programming・Elsevier）
- 出典: https://www.sciencedirect.com/journal/science-of-computer-programming/publish/guide-for-authors
- (a) 関心の列挙に "Human factors in software, software for social interaction, software for social computing"。研究論文の 4 つの線のうち "Descriptive software technology deals with observational studies of current software development practices"、"Concepts and methodology is open for methodological, philosophical and sociological studies on all aspects of computer software production and usage"。
- (d) 研究論文に語数・頁の上限の記載なし。要旨は 250 語以内（今の 248 語で収まる）。
- (e) journalfinder: 購読型（HYBRID）。(f) 6 days（journalfinder）。

### Programming 誌（The Art, Science, and Engineering of Programming・AOSA）
- 出典: https://programming-journal.org/ ・ /submission ・ /cfp/ ・ /timeline/（curl で取得・2026-12-18）
- (a) 論文の型 "Science (Empirical): knowledge and technical skills acquired through experiments and systematic observations. Examples include user studies and programming-related data mining." 領域に "Testing and debugging"・"Programming environments"。
- (c) 審査: "There are two rounds of review"・"at least three reviews are sought for each submission that undergoes full review"。査読なしで落とす理由として書かれているのは英語の水準（"may be disqualified without review"）と、要旨の形式（500 語・Context/Inquiry/Approach/Knowledge/Grounding/Importance）。"Papers whose length is incommensurate with their contribution will be rejected." 選定の基準は "Novelty and Importance" と "Scholarship and Clarity"、Science の論文は "should describe the methods or formalisms in detail, as well as any data and scripts used to analyze it"。
- (d) "The main part of the paper should not exceed 22 pages (in the provided style of the journal), but there is no limit for bibliography and appendices."
- (e) "Diamond open access, free-of-charge to authors."・arXiv のオーバーレイ（誌が arXiv に載せる）。
- (f) 周期の締切: 次は 2027-02-01 投稿 → 04-01 初回の通知 → 05-01 改訂 → 05-15 最終の通知。

### IST の編集者ノート（事前の選別の公開の文）
- Staron, Travassos, Russo, Ghosh (2026). How not to get your paper rejected — From the editors' notebook. IST 197, 108197. doi:10.1016/j.infsof.2026.108197（Complimentary access・Chrome で全文を読んだ）。
- 2025 年に投稿が大きく増え、desk reject が増えている。理由の分類は Low novelty（最大）・Out of scope・Insufficient quality・Premature work。逐語（対句ごと）:
  - Low novelty の 2 つ目: "overly incremental; they merely extend existing work or target very narrow, specialized, often not very relevant problems. These manuscripts usually describe methods applicable only to a very restricted set of issues and are often validated solely on static datasets."
  - Insufficient quality: "This category predominantly contains manuscripts that are submitted by non-academics without consulting guidelines for academic writing."
  - 範囲の門: "We search for manuscripts that present either new empirical studies or new methods and technology for software engineers and AI engineers."
- この論文への当てはまり（私の読み）: 公開データ 2 つの再解析は「新しい実証研究」とも「新しい方法」とも読まれにくい。所属が Independent researcher であることも、2 つ目の分類の目で読まれうる。Fig. 1 の数（各分類の件数）は画像で、読んでいない。

## OpenAlex の前例（基準 b）
- スクリプトと生の結果: `search-log/oa_precedent.py`・`oa_dev.py`・`venue-oa_*-2026-12-18.json`（鍵は含まない）。題の検索（title.search）・2024-01-01〜2026-12-31・type:article。
- ⚠️ 限界: 題だけで数える粗い指標。`dev_obs`（AND を含む式）は全誌 0 件近くで、式が効いていない疑いがある → 判定に使わない。SPE と Programming は誌名の完全一致が取れず先頭の候補（S4210199781 は題の一覧から Programming 誌と確かめた）。

| 誌 | 2024–26 の論文 | 題に developers | programmers | debugging | replication 等 | 例 |
|---|---|---|---|---|---|---|
| IST | 661 | 18 | 2 | 2 | 3 | 10.1016/j.infsof.2025.107932（初学者の debugging の経験）・10.1016/j.infsof.2026.108408（不慣れなコードの debugging の経験） |
| SCP | 297 | 0 | 3 | 3（道具） | 1 | 10.1016/j.scico.2026.103575（user story の replication）・2024 "Will I be replaced?"（programmer の認識） |
| Programming | 39（OpenAlex の収録） | 1 | 1 | 2 | 0 | "Dynamic Program Slices Change How Developers Diagnose Gradual Run-Time Type Errors"（2025）・"Does Task Complexity Moderate the Benefits of Liveness? A Controlled Experiment"（2024） |
| TSE | 652 | 15 | 1 | 7 | 4 | 10.1109/tse.2024.3465222（debugging の認知モデル） |
| TOSEM | 1101 | 18 | 3 | 8 | 1 | — |
| JSEP | 266 | 8 | 0 | 1 | 1 | — |
| JSERD | 67 | 3 | 1 | 0 | 0 | — |
| IJHCS | 466 | 0 | 1 | 1 | 0 | — |
| IwC | 165 | 1 | 0 | 0 | 0 | — |
| BIT | 788 | 2 | 0 | 0 | 0 | — |
| 参考: EMSE | 549 | 27 | 3 | 2 | 7 | — |
| 参考: JSS | 843 | 16 | 3 | 1 | 2 | — |

## 判定の表（判断 38 の基準・門 = a, e）

| 誌 | (a) 範囲 | (e) 費用ゼロ | (c) 事前の選別 | (b) 前例 | (d) 型と長さ | (f) 初回 | (g) 重なり | 判定 |
|---|---|---|---|---|---|---|---|---|
| IST | 通る（Empirical studies of all aspects） | 通る（購読型・一次） | **厳しい**。編集者ノートが「既存の固定データだけ」「学外の投稿」「新しい実証研究か新しい方法か」を門に挙げる。JSS と同格（CiteScore 10.8） | 強い（人の側面の debugging が 2 本） | 約 2,000 語を削る＋構造化要旨 | 7 日 | なし | 3 度目の desk reject の危険が高い |
| SCP | 通る（Human factors・observational studies of current practices） | 通る（購読型・一次） | 公開の文なし（不明）。格は低い（IF 1.6） | 弱い（人の側面は programmers の 3 本ほど） | 上限なし・要旨 250 語に収まる・今のまま出せる | 6 日 | なし | 範囲の逐語は最も合う。読者は少ない |
| Programming | 通る（Science (Empirical)・Testing and debugging） | 通る（ダイヤモンド・一次） | **明示**。査読なしで落とすのは英語と要旨の形式。全査読は 3 人以上・2 回 | 中（開発者の debugging の研究が 1 本・再解析はなし） | 本体 22 頁（誌の様式）・付録は無制限 → 本体を絞り付録へ移す。要旨は 500 語の 6 項目 | 周期（02-01 → 04-01） | なし | 査読に回る見込みが最も確か。読者は言語寄り |
| TSE | 通る（search の要約・逐語は未取得） | 未確定（超過頁の料金の規程が 2018 の要約だけ） | JSS より上の格 | 中 | 12 頁の上限の疑い | 不明 | なし | §1.5-3 の根拠（主要誌で 2 回落ちた）と逆向き → 外す |
| TOSEM | 未取得（403） | **通らない見込み**（ACM は 2026 年から完全 OA。APC の逐語は未取得） | — | 中 | — | — | — | 外す（費用） |
| IEEE Software | 実務の雑誌 | 未確定 | — | — | 約 4,200 語（特集の CFP の要約） | — | — | 型を変える別の論文になる → 外す |
| JSEP | 第三者の写しのみ（403） | 未確定（Wiley hybrid） | 不明 | 中（developers 8） | 不明 | 6–12 週（第三者） | なし | 一次が取れていない → 保留 |
| JSERD | 一般的（SE research and innovation） | 通る（"free of charge for both authors and readers"） | 不明 | 弱い（3 年で 67 本） | 不明 | 不明 | なし | 予備 |
| SQJ・SPE・ASE・IJHCS・IwC・BIT | SQJ は品質管理・SPE は設計と実装に限る・ASE は自動化・HCI 3 誌は SE の前例がほぼ 0（IwC は 12,000 語まで） | — | — | 弱い | — | — | — | 外す |

## 推奨（私の判断・確定は研究者）
- 第一: **Programming 誌**（2027-02-01 の締切）。重い基準の (c) で、査読に回る条件が公開の文で最も明確（英語と要旨の形式・長さが中身に見合うこと）。JSS の編集長の勧め（"getting feedback"）に、登壇せずに沿える唯一の道でもある（3 人以上の査読）。ダイヤモンド OA で費用ゼロ。直しは「本体を 22 頁に絞って付録へ移す」で、`paper-write` の「足すより移す」と同じ向き。弱み: 読者が言語寄りで、前例の開発者研究は少なく、再解析の前例は無い。
- 第二（予備）: **SCP**（Elsevier の移送）。範囲の逐語（observational studies of current software development practices・Human factors）が最も合い、今の原稿のまま出せる。移送の提案に期限は無いので、Programming の結果（04-01）まで提案を残せる（'Decline all' を押さない）。
- **IST は推奨しない**。範囲と前例は最もよいが、編集者ノートが挙げる門（新しい実証研究か新しい方法か・既存の固定データだけ・学外の投稿）にこの論文がそのまま当たりうる。JSS と同格で、2 回の desk reject の後に同じ型で出す合理は弱い。
- round 3 への影響: 編集者の役（E）は第一の誌の査読者・編集の立場（Novelty and Importance・Scholarship and Clarity・Science の論文はデータとスクリプトの詳述・長さが中身に見合うか）に置く。査読者は Programming 誌の開発者の研究（上の例）で接地できるかを panel で確かめる。
