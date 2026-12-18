# 重要な設計判断

前のタスクの記録は `.steering/20260929-p321-paper-submission-prep/decisions.md`（判断 1〜24）。ここでは番号を 1 から振り直す。2026-11-21 の grill で、研究者が AskUserQuestion で選んだもの。「推奨」は私が出した推奨で、判断 10 のほかはすべて研究者が推奨を選んだ。

## 判断 1: 改訂の範囲 = verdict §5 の major 1〜10 と minor をすべて
- **決定**: major と minor をすべて直す。nit も一緒に拾う。
- **理由**: いま残せば次の査読でそのまま返ってきて、往復が 1 回増える。原稿はいま自由に変えられる。
- **却下案**: major だけ／外延の major（A・B・C・G）だけ（早く出せるが、残りが査読で返る）。

## 判断 2: 指摘 A = 主の定義はそのまま・打ち切りとしての感度分析と区間を足す
- **決定**: 凍結した主の定義は変えない。足すのは 2 つ。(1) 感度分析: DF3 を除く／DF3 と DF5 を除く／D2 の研究期間の終わりを除く。(2) 区間 [R0′, R0] の提示。11.2pp は「最終的な解決に対しては上限」と書き、要旨と結論の "over-states" の言い方を弱める。D1 の DF3 の位置と k = 7 も報告する。
- **理由**: 凍結からの逸脱を作らずに、査読者 3 人の指摘に答えられる。参考値（verdict §4）: DF3 を除くと 2.6pp、DF3 と DF5 を除くと 1.3pp。
- **却下案**: 見出しを 1.3〜11.2pp の区間に替える（凍結からの逸脱として開示が要る）。

## 判断 3: 指摘 B = 誤読の実例を探し、無ければ主張を絞る
- **決定**: 検索の手順（どこを・どの語で・どこまで）を先に decisions.md に決める。見つかれば引く。無ければ「予防的な報告の推奨」に絞り、検索の結果（0 件を含む）を本文に書く。本文が取れなければ Chrome で読む。有料のものは使わない。
- **理由**: 探さずに絞ると、実例を探したかを査読で問われうる。
- **却下案**: 探さずに絞る。

## 判断 4: 指摘 C = 題を変える・案は用語をそろえた後で
- **決定**: 先に本文の用語を、内容を表す名前にそろえる。そのあと題の案を 2〜3 本出し、研究者が選ぶ。前半の "When "no help" is not "solved"" は残す方向。
- **却下案**: 題はそのままにし、本文を題に合わせる。

## 判断 5: 指摘 G = 原著者に照会する・返事を待たずに出す
- **決定**: 文面は Claude が下書きし、研究者が送る（外に出る行為）。待つ期間は 2 週間を目安にする。返事が無ければ「照会したが未回答」と本文に書いて投稿する。
- **理由**: 査読者 2 人が照会を求めている。未回答でも「照会した」と書ける。
- **却下案**: 返事が来るまで投稿しない（時期が読めない）／照会しない。

## 判断 6: 出し先 = 候補を一次で比べてから研究者が選ぶ
- **決定**: 改訂の最初の段で、IST・JSS・IEEE TSE・Software Quality Journal などを比べる。見るのは費用（購読型で 0 か）・発表の義務・範囲・頁の上限・クラス・プレプリントの規程で、出版社の公式ページで確かめる（curl が 403 なら Chrome）。表にして研究者が選ぶ。
- **理由**: 書式（頁の上限・クラス）が改訂の仕方に効くので、改訂の前に決めたい。⚠️ EMSE は判断 24 の通知で「出し直してよい」とは書いていないので、候補に入れるなら受け入れの状況を確かめる。
- **却下案**: なし（研究者に決めた雑誌は無かった）。

## 判断 7: プレプリント = 改訂版を Zenodo に・arXiv は止める
- **決定**: 改訂版のプレプリントを Zenodo に置く。下書きまでは Claude、publish は研究者の確認の後。出し先の規程がプレプリントを許すかは一次で確かめる。arXiv の endorsement は止める（Shepperd には頼まない）。
- **理由**: endorsement が要らない。IME の論文で手順ができている。
- **却下案**: arXiv を続ける（endorsement が取れるまで出せない）／出さない。

## 判断 8: 指摘 K = D1 の派生表をアーカイブに入れる（ライセンスが許せば）
- **決定**: episode 単位の派生表（個人を特定しない形）を Zenodo の新しい版に入れる。元データのライセンスが再配布を許すかを先に一次で確かめ、許されなければ入れずに言い方だけ直す（"every number … one command"）。
- **却下案**: 言い方だけ直す。

## 判断 9: 指摘 H = クラスタが少ないときの区間を併記する・手法は文献で確かめてから
- **決定**: 主の区間は凍結のまま。補助の区間（wild cluster bootstrap などの候補）を、一次の文献（`citation-ssot`）で確かめてから 1 つ選んで足す。あわせて「0 を含まない」の言い方と推定の対象も直す。
- **却下案**: 併記しない（限界として書くだけ）。

## 判断 10: 投稿の前に attack-me round 2 を当てる ／ /reimagine を使う
- **決定**: 直した原稿に attack-me round 2 を当てる。査読者の席は出し先の分野に合わせる。/reimagine は design.md を書いた後、着手の前に使う（研究者の選択。私の推奨は「使わない」だった）。
- **理由**（round 2）: 直した箇所が新しい穴を生んでいないか、round 1 の指摘が本当に閉じたかを確かめる。

## 判断 12: S0 —— journal 版の本文は committed・fresh の件数を書き直していない ／ 照会の前提を一次で固めた（2026-11-21）
- **入手**: Springer のページは有料（"Buy article PDF ￥4,980"・Chrome で確認）。OpenAlex の無料の版は arXiv v1 だけ（別の版）。Google Scholar の「全 4 バージョン」に NSF Public Access Repository の PDF（`https://par.nsf.gov/servlets/purl/10490781`）があった。研究助成の成果の公開の置き場で、合法に無料で読める。2,295,565 B・SHA-256 `38fe70013497c01686dac59c6077cb1c350cc1942dbd49e1435ac9eccd24b94c`・34 頁・"Page 2 of 34 … (2023) 28:117 Empirical Software Engineering" の版面（scratchpad に置いた。repo には入れない）。⚠️ 2026-09-28 に [P433] の全文をどこから読んだかは記録が無い（同じ置き場の可能性があるが、確かめていない）。
- **逐語**（journal 版）: "Consulting resources was the least common activity, occurring in only 33% of debugging episodes. However, 91% of developers consulted external resources at least once." ／ "Consulting resources occurred in all committed debugging episodes, but only 15% of fresh debugging episodes." ／ "coding 89 debugging episodes and 2135 instances of activities" ／ "Half of the debugging episodes focused on committed defects and did not end with a successful fix, either because more information was needed to reproduce the defect or the developer deferred debugging until later."
- **件数**: journal 版の本文（抽出した文字）に、committed・fresh の件数は無かった（図 7 の時系列の図にだけある）。arXiv v1 の逐語は "Ten debugging episodes started because five developers (D1, D2, D3, D5, and D8) worked towards debugging reported defects" ・ "In the remaining 79 debugging episodes"。共有データからの再現も 10・79（`metrics.json` の `d1_gate_v1`）。→ verdict §4 の注意（「journal 版が committed 10・fresh 79 を報告しているか」）への答えは、「**報告していない。ただ『committed の半分が修正に至らなかった』は 10 件中 5 件と合う**」。原稿の 33% と 24.7% の不整合は「v1 の件数を仮定すると」という条件つきで書く（S5）。
- **照会の文面**: `inquiry-alaboudi-latoza-draft.md`（英語・4 問: consultation の定義／件数と起点の割り当て／コーディングの改訂／DF3 の episode のその後）。宛先は研究者が確かめる。

## 判断 11: 出し先 = Journal of Systems and Software（JSS・Elsevier）（2026-11-21・研究者の選択）
- **調べ方**: 出版社の系統ごとに Sonnet の汎用エージェント 3 本へ並列で渡した（判断 6）。3 本とも、誌ごとの投稿ガイドの本体を WebFetch で読めなかった（ScienceDirect・Wiley は 403、Springer は認証へのリダイレクト）。そこで判断に使う行は、私が Chrome の `javascript_tool` で公式のページから逐語で取った（下の「一次」）。「代行」はサブエージェントが取った逐語で、私は開いていない。
- **比較**（費用は購読型で出す場合）:

| 誌 | 費用 | 査読 | preprint | 長さ・書式 | 範囲 |
|---|---|---|---|---|---|
| **JSS** | 一次 "No open access publication fee."（`sciencedirect.com/journal/journal-of-systems-and-software/publish/open-access-options`） | 一次 "This journal follows a single anonymized review process." | 一次 "Authors may share preprints in line with Elsevier's article sharing policy. Sharing preprints, such as on a preprint server, will not count as prior publication." | 一次 "It is encouraged that authors submit full-length papers of less than 36 pages single-column or 18 pages double-column." ／ 要旨は "does not exceed 250 words"（いまの要旨は超える） | 代行 "All articles should provide evidence to support their claims" ・ "The journal welcomes reports of practical experience for all of these topics, as well as replication studies."（`shop.elsevier.com/journals/journal-of-systems-and-software/0164-1212`）／ 代行 JSS Open Science Initiative（再現一式を Open Science Board が審査し、採否には影響しない） |
| IST | 一次 "No open access publication fee." | 一次 single anonymized | 一次（JSS と同じ文） | 一次 "A research paper's maximum length is 15,000 words … figures and tables count 200 words each." ／ 構造化した要旨が必須 | 一次 "Empirical studies of all aspects of engineering and managing software development" ／ データは一次 "Option C"（寄託が必須） |
| SQJ | 一次 "The journal does not charge a submission fee or publication fee." | 一次 "This journal follows a single-blind reviewing procedure." | Springer 全体（前タスク判断 23 の一次） | 一次 "The submission must be generated via LaTeX using the header \documentclass{sn-jnl}." | 一次 品質と品質管理が中心（"all aspects of software quality"） |
| JSEP | 一次 "There is no page charge to authors." | 確かめられなかった | 一次 "…allow authors to submit manuscripts that have already been made available on a non-commercial preprint server." | 確かめなかった | 代行（検索の要約）開発・テスト・保守・進化 |
| TSE | 代行（IEEE CS の MOPC の PDF）"Any pages or fraction thereof exceeding this limit are charged $200 per page." ・ "…12 formatted pages for Transactions…" → 外した | — | — | — | — |
| TOSEM | 代行（検索の要約）2026-01-01 から全面 OA・APC が要る → 外した（memory `feedback_venue_no_talk_zero_cost` と同じ） | — | — | — | — |

- **決定**: JSS（研究者の選択・私の推奨）。
- **理由**: 範囲に「主張に証拠を」と「replication studies の歓迎」があり、再解析の論文にいちばん合う。Open Science Initiative があり、公開済みの再現一式を生かせる。査読は single anonymized なので、Zenodo の preprint（判断 7）と両立する。
- **却下案**: IST（範囲は合う。構造化した要旨が要るだけで、条件は満たす。JSS が不採択なら次の候補）／SQJ（書式の手間は最小だが範囲が品質管理に寄る）／JSEP（査読の方式が未確認・範囲が保守と進化に寄る）／TSE（超過頁料）／TOSEM（APC）。
- **改訂への効き方**（design.md の前提）: 要旨を 250 語以内に削る ／ 書式は elsarticle を勧められている（"We encourage you use our LaTeX template"。初回の投稿で必須かは、JSS の LaTeX の節を design の段で確かめる）／ 編集できるソース一式を出す ／ Highlights が要るかを確かめる ／ Open Science Initiative に参加するか（研究者の判断・design の段で）。
- ⚠️ **未確認**: 代行の行（範囲・Open Science の文）は私が開いていない。design の段で JSS の投稿ガイドの Article structure・Highlights・LaTeX・Open Science の節を一次で読む。サブエージェントは「JSS が 2025 年に査読の依頼に 20 件の上限を設けた」と編集者の論考（arXiv 2601.19217・本文は読んでいない）の要約から報告した → 受け付けの状況に関わるので、design の段で確かめる。

## 判断 13: S0c —— 照会を送った（2026-11-21・研究者）
- 研究者が mmiura.network の Gmail から送った。宛先は `tlatoza@gmu.edu`・`aalaboud@gmu.edu`（journal 版の著者情報）。文面は `inquiry-alaboudi-latoza-draft.md` の改稿（丁寧に直した版。4 つの問いの中身は判断 12 の版と同じ）。
- 待つ目安は 2 週間 = **2026-12-05**。返事を待たずに S1〜S8 を進め、S9 で返事か「未回答」を RQ4 の節へ入れる。
- 同じ日に研究者が決めたこと: Open Science Initiative に参加する ／ 推薦の査読者の欄は投稿の直前（S9）に確かめる（候補の下書きは S2 の F と一緒に作る）／ 費用が無いなら JSS のまま（判断 11 の一次 "No open access publication fee." と購読型の出し方で無料）。

## 判断 14: S1 —— 枠を elsarticle に移した（論文用リポジトリ `revision-jss` の `061938a`・未 push）
- **分け方**: `main.tex` を `abstract.tex`（要旨の 1 段落）・`body.tex`（§1〜結論）・`declarations.tex`（声明。`\bmhead` を枠が定める `\declhead` に替えただけ）と、枠 `main-jss.tex` に分けた。旧 `main.tex` は `git rm`（タグ `submission-2026-09-29` に残る）。
- **本文の差分 0 の確かめ方**: 使い捨てのスクリプトで、3 つのファイルを旧 `main.tex`（main の版）の該当行と文字単位で比べた → 一致。題・キーワードも一致。
- **枠**: `elsarticle` の `preprint,12pt,authoryear`・`elsarticle-harv`・`hyperref`（本文の節題が `\texorpdfstring` を使う。sn-jnl は hyperref を読んでいた）・`geometry` で A4・余白 25mm。理由: 既定の余白だと表 3 つが本文幅を 30〜59pt はみ出した。本文（表）を変えずに収めるため、枠の側で幅を広げた。10pt なら 14 頁、12pt で 18 頁（はみ出しは 2〜3pt が 2 件で、旧版にも 1 件あった程度）→ 査読で読みやすい 12pt を採った。36 頁未満の規程に十分。
- **`build.sh`**: Springer の zip の取得とハッシュの検査を消した。代わりに、Tectonic の bundle から取る `elsarticle.cls`（"elsarticle 2020/11/20, 3.3"）と `elsarticle-harv.bst` の版の行を照合し、頁数が 35 を超えたら止める。変異で 3 つとも止まることを確かめた（頁の上限 10・クラスの版 3.4・bst を num）。`bash paper/build.sh` exit 0（18 頁）・`bash run.sh` exit 0（`results/` は変わらない）。
- **README**: 組版の段落・配置の表・ライセンスの表（Springer の行を消した）を直した。
- Tectonic 0.17.0 は scratchpad に取り直した（`tectonic-0.17.0-x86_64-pc-windows-msvc.zip`・SHA-256 `f61ce51f…`）。
- **未確認**: 投稿画面に推薦の査読者の欄があるか（S9 で研究者が確かめる・判断 13）。

## 判断 15: S2-B —— 誤読の実例の検索の手順（検索の前に決めた・判断 3）
- **何を「実例」と数えるか**: 公刊物（論文・プレプリント・学位論文・技術報告）の本文で、(a) 参照・助けの求めが記録されなかった単位（episode・task・session）を、解決した・自力で解いた・助けが要らなかった、と読む文、または (b) 参照の頻度の低さから助けの必要の低さ・自力での解決を推す文。分類は「実例」「近い（参照が少ないことを述べるだけで、解決や必要には触れない）」「該当なし」。
- **どこを**: (1) 前向きの引用: Alaboudi & LaToza の arXiv 2021（2105.02162）と EMSE 2023（10.1007/s10664-023-10352-5）、Li & Coblenz 2026 を引く文献を、OpenAlex（`cites:`）と Semantic Scholar の citations で全部挙げ、各文献で引用している箇所の前後を読む。(2) 語の検索: Google Scholar と OpenAlex で、下の語を 2021〜2026 年の範囲で検索し、各問いの上位 30 件の題と抄録を見る。
- **語**: "debugging" と組み合わせて "without consulting" / "without seeking help" / "rarely consult" / "without external help" / "resolved on their own" / "self-resolved" / "unaided"。および "help seeking" "programming" "did not ask for help" "did not need help"。
- **どこまで**: 有料の本文は使わない（無料の版を OpenAlex と Google Scholar の「すべての版」で探す）。無料の本文が無ければ抄録だけを読んだと記録する。締切 25 分。
- **記録**: 候補ごとに、書誌・DOI か URL・読んだ版（本文か抄録か）・該当する文の逐語（25 語以内）・分類。0 件も結果として本文に書く（判断 3）。
- **裏取り**: 「実例」「近い」に分類された候補は、メインが本文を開いて逐語を確かめてから使う。

## 判断 16: S2・S3 —— 調べもの 3 本の結果と、補助解析を追加だけで足した（2026-11-21）
- **S2**: 3 本の戻りは `survey-s2.md`（要約。使う前にメインが一次で確かめる）。B は実例 0・近い 0（浅い検索・本文は 3 本だけ）。H は「k と分布を主、補助は CR2 と Bell–McCaffrey の t 区間」を推奨。F は 5 系統の候補と査読者の候補 8 人（抄録のみ）。
- **H の採否**: CR2-BM を補助の区間として採った。理由: 閉じた式で決定的、クラスタの大きさが不揃いなら df が自動的に下がる、Imbens & Kolesár の 10 クラスタの不揃いな設計で被覆が最良（エージェントの引用・メインは未確認）。WCR（restricted wild cluster bootstrap）は回帰の制約つき検定を反転する必要があり、比率の平均だけの今回には重い。「役に立たない」は選ばない。D1 の区間は [5.9, 16.6]（df 6.84）で、パーセンタイル区間 [6.8, 15.7] より広い。D2 は df 9.0 で下限が 0 未満（-7.4）＝情報が乏しい。本文には「0 を含まない」を検定として書かない。
- **K**: figshare の 2 つの項目を Chrome で一次で読んだ。どちらも "CC BY 4.0"（creativecommons.org/licenses/by/4.0 へのリンク）で、どちらも "This item is shared privately"。→ 帰属を示せば派生表を再配布できる。私的なリンクは消えうるので、派生表をアーカイブに入れる理由が強まった。派生表の実装は S9 の前（Zenodo の版を作るとき）に。
- **S3**（論文用リポジトリ `revision-jss` の `c3e1133`・未 push）:
  - `config.json` に `post_review_additions` を、`analysis/post_review.py` を新しく足した。結果は `results` の `post_review` の下にだけ出る。
  - 凍結の守り: `analyze.py` が、凍結した config の部分（`_comment` と新しい節を除く）と、提出版の `metrics.json`（タグ `submission-2026-09-29`・`f13cd9e4…`）の SHA-256 を定数で持つ。`post_review` 以外が 1 つでも違えば結果を書かない。self-test は陰性対照つき（凍結の項目を変えると検出・違う metrics は拒否・新しい節と `_comment` は対象外）。
  - コードの外からも確かめた: 新しい `metrics.json` から `post_review` を除くと、タグの版と完全に一致。`report.md` は追記だけ（削除 0 行）。
  - `bash run.sh` は先に拒否され（期待どおり）、`ALLOW_RESULT_CHANGE=1` で 1 回だけ通した。`paper/build.sh` exit 0。
  - self-test で 1 件落ちた: 時間重みの検査の前提（合成の episode が全部同じ長さ）が誤り。合成データの最初の episode は中断をはさんで 60 秒。期待値を (59×30+60)/(99×30+60) に直した（コードは正しかった）。
  - NOTES.md に Deviation 8 を書いた。
- **主な値**（strict|DF1）:
  - DF3 を除くと 2.6pp [0.0, 7.3]、DF3 と DF5 を除くと 1.3pp [0.0, 5.0]。round 1 の参考値と一致。
  - DF3 を解決に数え直すと、数え直した後の R0′ が 76.4%・numerator effect 2.2pp。
  - k = 7/11（1 人に集中する最大の割合 0.2）。
  - DF3 は 12 件・うち 4 件がセッションの最後の episode。参照なしの DF3 は 8 件・うち 2 件が最後（5 人・6 セッション）。
  - 時間で重みをつけると numerator effect 19.1pp。未解決で参照なしの episode の中央値は 290.5 秒、解決で参照なしは 108 秒。
  - D2 で研究期間の終わり（P4TA）を除くと table5 は 6.2pp・k=2、table+text は 0.0pp・k=1。P1TA を除いた table+text は 5.9pp。
- **研究者に聞くこと**（S4 の前に）: B の 2 回目（やり残しの本文を開く・Google Scholar と教育系）を回すか。

## 判断 17: S4 —— 名前は「内容名＋新しい記号」・概念の語は unaided resolution（2026-11-21・研究者の選択・私の推奨）
- **決定**: unconsulted share U = (a+b)/N ／ unaided-resolution share A = a/N ／ unaided-resolution rate among resolved units A|R = a/S。差は unresolved-unconsulted share（U − A ＝ b/N）・conditioning difference（U − A|R）・denominator difference（A − A|R。分解にだけ使う）。"effect" は使わない。概念は "unaided resolution" に統一する（self-resolution・resolved without help の揺れを消す）。`metrics.json` のキー（R0・R0_prime・R1・numerator_effect など）は外部の契約なので変えない。
- **理由**: R2 の指摘 3 点（4 つのセルに 6 つの名前・R0′ のプライムが R0 の変種に見える・effect が因果を連想させる）をすべて解く。記号が中身を表す（U = unconsulted、A = unaided）。
- **却下案**: 内容名＋記号は今のまま（プライムの誤解が残る）／記号を主にして effect だけ替える。
- **実施**（`revision-jss` の 2 つ目のコミット・未 push）: マクロ `\Rz`・`\Rzp`・`\Ro` の出力を U・A・A_{|R} に替えた。本文の語を使い捨てのスクリプトで一括で置き換え、残った 5 か所は手で直した。表の列見出しは記号の差にして、表の幅を保った。
- **置き換えの途中で起きたこと**:
  - "self-resolution" の一括置き換えで、Data availability の GitHub の URL（`self-resolution-measure`）まで書き換わった → 戻した。
  - sed で表の見出しを直そうとしてバックスラッシュが落ち、`Rz{}` が文字のまま組まれた。ビルドは通ってしまう → Edit で直し、`[^\]R[zo]p?{}` を grep して 0 件を確かめた。
- **残り**（S5）: "the effect"・"two effects" などの一般語の effect（約 10 か所）と、文の流れの手直し。題は S6。

## 判断 18: S5 の前半 —— 内側の節を書き直した（2026-11-21）
- **B の扱い**: 2 回の検索（`survey-s2.md`）で、実例は 0 件。判断 3 のとおり「予防的な報告の推奨」に絞り、検索の範囲と 0 件を本文（§2.5）に書く（S5 の後半）。Marwan et al. 2020 の逐語は、§2.2 の「頼まないことは要らないことではない」の支えに使える（使う前に PDF で確かめる）。
- **論文用リポジトリ**（`revision-jss`・未 push）:
  - `b80b2d8`: P1TA を未解決に数え直す解析を足した（D2 の table のみの値が 11.8 → 17.6、table+text は 5.9 のまま）。§5 に「最初の版の後に足した解析」の節（打ち切り・区間 [A, U]・k と CR2・時間・P1TA）を置いた。§4 に配信者の選択的なコーディングと P1TA の逐語を入れた（どちらも arXiv v3 の PDF から一次で取った）。κ を 0.75・0.84 にした。引用を 3 件足した（Imbens & Kolesár 2016・MacKinnon, Nielsen & Webb 2023・Manski 2003。書誌は OpenAlex、前の 2 件は本文の該当文を PDF で確かめた）。
  - `19400ba`: RQ2 に時間で重みをつけた版を足し、差を指す "effect" を消した。
  - `c84c86b`: 提言を受け手別（設計する人／再利用する人／道具を評価する人）にし、最小の報告として 2×2 表（表 6）を置いた。§7.1 と結論を「区間 [A, U] の幅」の読みに直した。§7.2 の一般論に「未解決が少ない場合」を足した。§7.4 の言い切りを 4 定義の範囲に絞った。RQ4 の D2 の "undercounts" と §8 の食い違いを解いた。§8 に打ち切りの仮定・k・CR2・二次データの倫理の節を足した。段落の題の末尾の「..」（elsarticle が自分でピリオドを打つ）を 24 か所直した。
  - 新しい質的な文はすべて `make_results.py` の検査にし、変異で止まることを確かめた（6 本）。既存の変異 2 本が新しい検査で先に止まった → `post_results` を `claims` の後に回し、重複する検査を 1 つ消した。
  - 22 頁（36 頁未満）。
- ⚠️ **約束を書いたが、まだ実装していないもの**: §8 の倫理の節に「再現一式の派生表は URL・名前を含まない」と書いた → K の派生表（`results/d1_episodes.csv`）を S9 の前に必ず実装する。実装しないなら、この文を消す。

## 判断 19: S5 の後半 —— 序論・§2・§5.5・RQ4・要旨・声明・K を直した（2026-11-21）
- **研究者に聞いたこと**（AskUserQuestion）: 照会の返事はまだ無い ／ 解析のコードは研究者は読んでいない（出力だけを見た）→ §5.5 にそのとおり書いた ／ モデルの版を記録から抜き出してよい。
- **モデルの版の出どころ**: 論文用リポジトリと GSE の commit の Co-Authored-By の行（一次）。2026-09-06 の探索 = Claude Opus 5、09-28・29 と 11 月 = Opus 5.5、11 月の調べものの委譲 = Sonnet 5.5（この機械のセッション記録の `model` で確かめた）。9 月の委譲の Sonnet の版は記録が無い → 本文に「記録していない」と書いた。各インスタンスへの指示文は一式として保存していない → そう書き、渡したものを文で説明した。
- **一次で確かめた文献**（PDF を pypdf・書誌は Crossref）: Marwan, Dombe & Price 2020（著者の PDF・抄録の逐語）・Ko, DeLine & Venolia 2007（著者の PDF・抄録の逐語）・Parnin & Rugaber 2011（SQJ 版・著者のページ・抄録の逐語）。`docs/references.md` に [P635]〜[P640]（前半で足した Imbens & Kolesár・MacKinnon ほか・Manski も含める）を登録。`check_citations.py` は違反なし。
- **journal 版の 8 つの報告値**: NSF PAR の PDF（SHA-256 `38fe7001…`・判断 12 と同じ）から抽出した本文で、`config.json` の逐語 7 本と活動数 2135 がすべて見つかった（"Consulting resources occurred in all committed…" は抽出で語がつながっていたが同じ文）。long = "23 episodes" は本文にある・short は "bottom quartile" とだけあり件数が無い → 22 は 89 の 4 分の 1 の切り捨てと本文に書いた。⚠️ 研究者はまだ PDF と照合していない（本文にそう書いた。S7 で照合すれば書き換える）。
- **論文用リポジトリ**（`revision-jss`・未 push）:
  - `8109d1f`: 序論（予防の主張に絞る・貢献の並べ替え・分解は恒等式）、§2（中断と後回し・Marwan・部分識別・2 回目の検索の範囲と 0 件）、§5.5（版・日付・渡したもの・再現率は不明・コードは読んでいない）、RQ4（22 の根拠・報告値どうしの算術 22/89 = 24.7%・照会）、RQ2 の範囲を D1 と D2 で分けた、合わせ込みの的と検査の区別、要旨（249 語・符号を「上がる」に）、Highlights、声明を Elsevier の形に（生成 AI の申告を最後に）。`check_frontmatter.py`（要旨の語数・キーワード・Highlights の字数・申告の位置・禁止する文言・変異 8 本）を `build.sh` の Step 2 にした。`make_results.py` に算術の検査と変異 2 本。
  - `5372cdb`: K を実装した。`analysis/derived.py` → `results/d1_episodes.csv`（匿名の開発者とセッションの番号・符号・長さ。名前・URL・元のセッション ID・時刻なし）。`analyze.py` は 8 つのセルと活動数を表から戻せないと書かない。自己検査に破損 2 本と漏れの検査。metrics.json と report.md はバイト同一（`run.sh` を `ALLOW_RESULT_CHANGE=1` で 1 回・CSV が無かったため。その後の素の `run.sh` は identical）。awk で CSV から別に数えても 70/89・60/73・60/89・DF3 12（最後 4）。NOTES の Deviation 9・DATA.md の帰属。再現一式の文言（config の `_comment`・docstring・"drift"・"other project"・L10・κ）。
  - `8129e92`: 入れ子の定義の注・小数 2 桁の脚注。
- **生成 AI の申告**: 「使った後に著者が読み、必要に応じて直した」の文は、S7 の通読の後にだけ足す（いまは書いていない）。

## 判断 20: S6 —— 題は案 A（2026-11-21・研究者の選択・私の推奨）
- "When “no help” is not “solved”: unconsulted shares and unaided resolution in two public debugging datasets"（`6d0d3b4`）。本文の 2 つの名前がそのまま入り、self-resolution の語が消える。README の見出しも替えた。README の引用の bibtex は旧い版（タグ）の題のまま → S9 で新しい版の DOI と一緒に替える。
- Highlights 5 本（`paper/highlights.tex`・各 85 字以内）とキーワード 6 つ（変えていない）は S7 で研究者が見る。

## 判断 21: S7 —— 研究者の通読と修正案をすべて採る（2026-11-21）
- **研究者の通読**: 済み。全体の修正案（`JSS_draft_comprehensive_revision_plan_20261121.md`・研究者のローカル・外の査読ではない）を受けた。主旨は、測定の妥当性・観測終了・再現性の研究として立て直すこと。半分ほどは原稿に既にある。
- **研究者の決定**（AskUserQuestion・私の推奨は (1)+(2)+数え直しだった）: 全部を採る。
  - (1) 誤りに近い所: RQ1 の "does not establish the sign" を直す（U−A は定義から 0 以上。区間が 0 を下回るのは近似の性質）／ DF3 の寄与を同じ分母の 8/89 で示し、2/77 は対象の集合が変わった値と書く ／ §3.4 の冒頭に「unaided resolution は観測した単位の中で、記録された相談なしに解決したことの略記」。
  - (2) 小さい追加: b/(a+b)（既存の数からの割り算・NOTES に記録）／ RQ4 の表を「構造の確かめ」と「相談の統計の再現」に分ける ／ 2×2 表を §6.1 に移す ／ LODO（D1・post_review・Deviation 10）。
  - (3) 別の実装で 2×2 表を数え直す（`analysis/` を見せない別インスタンス・本文の記述と codebook だけから）／ 文献探索をやり直し、1 件ごとの判定の表を付録にする（いまは件数しか残っていない）。
  - 要旨: D1 の bootstrap 区間を外し、読み手（設計する人・再利用する人・道具を評価する人）を足す。
  - 一般化: §7 に段落を足す（U−A = u·q。移るのは仕組みで、大きさではない）。他の分野の例の文献もサブエージェントで探す。
- **採らないもの**: 題と RQ の全面的な書き換え（題は判断 20 で決めた。RQ は文言を observed 寄りに直すだけ）。
- **生成 AI の申告**: 通読が済んだので「読んで直した」の文を足してよいかは、改訂の後に改めて研究者に聞く（まだ聞いていない）。

## 判断 22: 判断 21 の実施（2026-11-21）
- **論文用リポジトリ** `a55b9bb`（未 push）:
  - §3.1: r_i・c_i が何を記録しているかを書いた（観測した単位の中での解決・記録された相談）。b/(a+b) も定義した。§3.4 の冒頭に unaided resolution の但し書き。
  - RQ1:
    - b/(a+b) = 14.3%（D2 は 18.2・11.1）。
    - DF3 の寄与 9.0pp（8/89）。DF3 を除いた 2.6 は「残った 77 件の集合の値」と書いた。
    - LODO: D1 は 10.3〜12.5pp で、8 定義すべて正のまま。D2 table+text は 0.0〜7.1 で、一人を除くと消える。
    - D2 の CR2 が 0 を下回るのは近似の性質と書き直した。
  - 2×2 表を RQ1 に移した。§7.3 に単位ごとの表の列を書いた。
  - RQ4 の表を構造（1/2）と相談（strict 3/6・他 2/6）に分けた。+OT2 系は「最も近いが一致の保証はない」と書いた。
  - §7 に「Beyond these two datasets」を足した（u·q・Hellas 2023 の 1.3%・Shihab 2025 の 30 分の制限）。§8 と結論にも反映。
  - 要旨は 249 語。区間を外し、読み手を足した。
  - 検査: make_results に検査 4 本（LODO 2・活動数が 1 違う・b の範囲）と変異 3 本。analyze.py の自己検査に LODO 2 本。NOTES の Deviations 10・11。`run.sh` は `ALLOW_RESULT_CHANGE=1` で 1 回（lodo の追加だけ。ほかの欄と CSV は不変を確かめた）→ 素の run は identical。26 頁。
- **別の実装での数え直し**（Sonnet 5.5・`analysis/` を見せず、本文 §4.1・codebook・rowData だけ）:
  - 一致: 8 つの 2×2・終了コード・開発者ごとの内訳・由来・長さの中央値（ブロックの和）・活動数 2136。
  - 食い違い: 「DF3 がセッションの最後」の件数（3/1 対 4/2）だけ。数え直しはファイルの順で並べていた。Video8 はファイルの順が時刻順でない → いまの解析（時刻の順）が本文の定義どおり。
  - `audit/independent-recount/` に台本・出力・比較を入れた。§5.5 と §8 には「同じ種類の道具による 2 つ目の実装であり、人による数え直しではない」と書いた。
- **一般化の文献**（Sonnet・本文の逐語はメインが抽出テキストで確かめた）: Hellas 2023 は既に引いている [P435]。Shihab ほか 2025 ICER を [P641] として登録した（書誌は Crossref。arXiv 版と題が 1 語違う）。IDE のテレメトリの例は確かめられず、使わなかった。
- **残り**: 文献検索のやり直し（付録）はサブエージェントの戻り待ち。生成 AI の申告の「読んで直した」は改訂の後に研究者に聞く。

## 判断 23: 文献検索の記録付きのやり直し —— 前半だけ済んだ（2026-11-21）
- Sonnet 5.5 の汎用エージェント・約 13 分。記録は scratchpad の `search-log/` にある（`citing-works.tsv`・`keyword-queries.tsv`・README・本文の txt）。scratchpad は消えうる → 次のセッションの最初に論文用リポジトリへ移す。
- **A（前向きの引用）**: 一意の 70 件（生の記録 121 件・D1 を引くもの 64・D2 を引くもの 6。D2 そのものを含む）。本文を読めたのが 43 件（NONE 41・NEAR 2・INSTANCE 0）、読めなかったのが 27 件（引用文脈だけで判定。該当なし）。
  - 1 回目の 58 件との差は説明できていない（S2 だけ 12・OpenAlex だけ 16・両方 42）。
  - NEAR 2 件は、メインが抽出テキストで逐語を確かめた:
    - C04 "Time spent checking external resources was limited (<5%)…"（arXiv 2512.22418）
    - C29 "consult (2.3% of total time) were not major bottlenecks…"（arXiv 2510.08834）
    - どちらも時間の配分の話で、助けが要らなかったとは推していない → 実例ではない。
- **B（キーワード）**: 未了。OpenAlex の 1 日の上限（429・UTC 0 時に戻る）。代わりの S2 の語句検索は 7 問・2 件で、どちらも無関係。→ 日本時間 9 時以降に OpenAlex でやり直す。
- §2.5 と付録はまだ書き換えていない。B が済んでから、二つの回の数（58/36 と 70/43）を両方書き、記録した回を付録にする。

## 判断 24: 研究者の回答（2026-11-21）
- 生成 AI の申告に「読んで直した」を足してよい → 足した（`bab36eb`）。同じ文に「解析のコードは読んでいない」を添え、§5.5 (4) にも通読と手入れを書いた。
- journal 版の 8 つの報告値を研究者が PDF（NSF PAR・`https://par.nsf.gov/servlets/purl/10490781`）と照合する → 照合の結果が届いたら、§5.3 の "the author has not compared them with the PDF" を直す（いまは直していない）。
- 次のセッションは引き継ぎから始める（文献検索 B のやり直しが先）。
- 研究者が 8 つの報告値を NSF PAR の PDF（SHA-256 `38fe7001…`・34 頁）と照合し、すべて一致した（2026-11-21）。照合の前に、場所（頁と節）を渡した: 2135 は 1・2・23 頁 ／ 79% は 13 頁 4.1 ／ 0% と 74% は 14 頁 4.1.1 ／ 33% と 91% は 16 頁 4.2.2 ／ committed と 15% は 22 頁 4.4.2。→ §5.3 を「著者が照合した」に直した（`75e8e76`）。

## 判断 25: S8 —— attack-me round 2 の結果と研究者の採否（2026-11-22）
- **やり方**: 文献検索 B（OpenAlex）は 429・Retry-After 33,996 秒で回せなかった（検索 1 回 10 クレジット・残り 4）→ 研究者の選択で S8 の attack-me を先にした。§2.5 は書き直し待ちとして対象外にした。照会の返事はまだ無い（研究者に確かめた）。
- **記録**: `attack-me/manuscript-jss/round-2/`（`c077e5bf`）。R1・R2 は round 1 と同じ立場と文献（原本の SHA-256 が一致）。R3 は Hesterberg 2015 を MacKinnon, Nielsen & Webb 2023（arXiv 版）に替えた（design.md S8 の席）。JSS の規程は Chrome で開き、17 文が原文に逐語で在ることを機械で確かめた。
- **結果**: R1 major（minor に近い）・R2 minor・R3 minor（major に近い）→ 編集者の判定は major revision（直すのは文と小さな作業が中心）。round 1 の重い指摘は 3 人とも実質的に解消と判定。偽陽性は監査役の 2 件（判断 24 を context-B に入れなかったメインの漏れ）。
- **研究者の採否**（AskUserQuestion・4 問とも推奨を選んだ。4 問目は推奨に加えて 2 つを選んだ）:
  - 直す一覧: verdict.md §4 の major・minor・nit をすべて。
  - 2 つ目の実装: 文を直す（一致を「入力の本文に在った値」と「無かった値」に分ける・指示文が残っていないと書く・duration の span と sum を両方書く・§8 で「実装の誤りを見つける手段」に下げる）＋ **研究者が D2 の 17 件を転記から手で数え直す**（結果を本文に書く）。D1 の数件の確かめはしない。
  - D2 の打ち切り: **4 件（P4TA・S3TA・S4TB・S5TA）すべてを打ち切りにした値（差 0）を post_review に足し**、P4TA だけの値と並べる。"positive in both" を観察した単位の中の解決に限った言い方にする。
  - 長さ: 重複を消す（区間と DF3 の但し書きを方法の節で 1 回・凍結の開示を短くし詳細は NOTES へ・結論を短く）。8,000 語までは削らない。
  - 新しく足すもの: 再利用する人の表（U だけ／U と u／2×2 表で A について言える範囲）・**debugging のログ研究の文献**（サブエージェントで探し、メインが一次で確かめてから citation-ssot）・**CV3 か WCR の区間**（MacKinnon et al. 2023 の §7 の推奨。足した後で言い換えも直す）。D1 の標本の再コードはしない。
- **次**: 文献検索 B → 付録 → §2.5 と一緒に、round 2 の直す一覧を実施 → `/cross-review` 2 巡。要旨の「実例は見つからなかった」は §2.5 と一緒に範囲つきにする。

## 判断 26: 文献検索 B（OpenAlex）の結果と K19 の扱い（2026-11-22）

- **やり方**: 17:04 JST に OpenAlex が 200 を返したので、`search-log/README.md` の 7 問を、語を変えずに Sonnet のサブエージェントに回させた（page 1・各 50 件・2021〜2026）。7 問とも 1 回目で 200。
- **数**: meta.count は 185・3・5・35・393・23・7。page 1 の 173 行 → 重複を除いて 171 件。題と要旨で選んで KEEP 43・OFF-TOPIC 128。本文を読めたのは 27 件（K109・K110 は K105 の別の版として K105 の本文で判定）。INSTANCE 1（K19）・NEAR 1（K169）・NONE 27・NOT-READ 14。
- **裏取り（メイン・一次）**: K19（Sychev 2022, ICSE-SEET, arXiv 2204.09036）の PDF（%PDF を確かめた）で、要旨の "most of the training question attempts resulted in finding the correct answer without help from the teaching staff" と 4 頁の "almost 80% of the questions without support from the teaching staff" を逐語で確かめた。職員への相談は試行ごとに記録されていない。諦めた試行（13.6%）は別に報告している。K169（arXiv 2603.28295）の "The remaining questions were self-resolved, or marked by the student as no longer relevant" も逐語で確かめた（依頼は記録されている → NEAR）。表の 171 行の内訳も数え直した。
- **研究者の決定**（AskUserQuestion・私の推奨どおり）: K19 は INSTANCE として数える。基準は事前に固定して文字どおり当てる約束で、後から動かさない。§2.5 と要旨には「1 件見つかった（CS1 の小テスト）。ただし未完了の試行は別に報告しており、未解決を解決に混ぜてはいない」と範囲つきで書く。「実例は見つからなかった」という言い方はやめる。
- **抜け**: page 1 だけ（"unaided" は 393 件中 50 件）。正規表現だけで読んだ。NOT-READ の 14 件のうち 4 件（K53・K59・K61・K143）は、機関リポジトリの PDF で、ブラウザなら開ける見込みがある。
- **記録**: `search-log/keyword-hits-openalex.tsv`・`keyword-queries-openalex.tsv`・`search-b-openalex-run-notes.md`・`scripts/search-b/`。

## 判断 27: 研究者による D2 の手での数え直し（2026-11-22）

- **結果**（研究者がチャットで返した。コードの値は見ずに数えた）: 表 5 だけ N=17・S=13・a=9・b=2 ／ 表 5 と本文 N=17・S=13・a=8・b=1。P1TA の本文の 2 行は 1 件として数えた。迷った行は無い。
- **照合**（メイン）: `results/metrics.json` の `d2.results.<mode>.counts`（`resolved_no_consult` 9・8、`unresolved_no_consult` 2・1、n 17、resolved 13）と一致。
- **本文**（論文用リポジトリ `caeaece`）: §5.5 (2) と §8 に「著者が転記から手で数え直し、同じ表を得た（数え方の確かめであって、転記の確かめではない）」と書いた。§8 の "can be recounted by hand" を消した。`audit/independent-recount/README.md` に結果と、2 つ目の実装の「入力に在った値 / 無かった値」を足した。

## 判断 28: round 2 の直し（新しく足すもの 3 つと構成概念）（2026-11-22）

- **debugging のログ研究**: Sonnet のサブエージェントに候補を探させた（Beller 2018・Bourcier 2024・Petrillo 2019・Fontana 2021。Afzal 2018 と Soto-Valero 2018 は本文が取れなかった）。メインが本文で逐語を確かめた 2 本だけを §7.3 に引いた。Beller 2018（ICSE '18 本会議。Crossref で確かめた。OpenAlex は Companion としているが誤り）と Bourcier 2024（VISSOFT）。内容は、セッションを道具の事象で区切ること・IDE の外の助けは記録されないこと。Petrillo と Fontana は、ログで debugging を観察した研究として弱いので引かなかった。（`d917ecb`）
- **CV3**: MacKinnon et al. 2023 の式 (18)（leave-one-cluster-out の平均）と t(G−1) で、`post_review/*/cv3` を足した（Deviations 13・自己検査 3 本・既存の値の変化 0）。D1 は [6.2, 16.2]、D2 は [−6.8, 30.4] と [−7.3, 19.0]。CR2-BM とほぼ同じ。言い換えの "no method is known to be reliable" は、原典の逐語 2 つ（"tends to be more reliable…"・"always reassuring when several methods yield essentially the same inferences"）に替え、クラスタの大きさの中央値と最大も書いた。WCR は足していない。（`9b5e247`）
- **再利用する人の表**（tab:reuse・§7.4）: U だけ／U と u（Fréchet の上下限）／2×2 表／A|R だけ。D1 の例は 60.7〜78.7%。上下限は make_results が計算し、A が範囲の外なら止まる。（`219855f`）
- **構成概念**: 表 1 を「観察した単位の中（測った）」と「最終的（観察されない・[A, U]）」の 2 行に分けた。Bounds・§7.1・要旨の "not a loss" を両面の書き方にした。最後の DF3 の数は「セッションの中で戻る機会」と書いた（指摘 B）。要旨は 246 語。（`25f7191`）
- **ほか**: `check_frontmatter.py` は、バックスラッシュの落ちた `\R{}` を止めるようになった（sed で落ちたため）。

## 判断 29: round 2 の残りの minor・nit（2026-11-22・論文用 `dba6ec2`）

- **一次で確かめたこと**（メイン）: journal 版（NSF PAR の本文）の κ は「The last iteration yielded a Cohen's Kappa inter-rater agreement … of 75% for episodes and 84% for activities」で、episode の一致が成果コードを含むかは書いていない。同意は、journal 版が Study 2 の面接（"After completing virtual consent"）だけ、D2 が参加者だけ（"The first author obtained informed consent"）。配信者の同意の記述は D1・D2 とも見つからなかった。Sjøberg & Bergersen（TSE・refs の sjoberg2023）の formative の定義は「when one chooses one or more indicators to form (define) a concept, one has a formative measurement model」。派生表 `results/d1_episodes.csv` を数えると 8 通りの 2×2 表がすべて metrics.json と一致した。
- **直したもの**: Highlights 2〜4（観察した単位の中・まだ開いている単位・一つのデータセットで）／ 要旨（D2 の 2 件と 1 件は観察が終わった時点でまだ開いていた・推奨に「rule and coding」・247 語）／ §3.4 に formative と help の範囲 ／ §4.1 に block を開始時刻で並べること（2 つ目の実装の README の「本文が述べている」も直した）と κ が何の一致か分からないこと ／ §8 の Consultation の段落にも単一コーダーの限界 ／ §7.4 の道具を評価する人への提言（時間制限・割り当てた助け・IDE のログ）／ §8 の倫理に同意の記述 ／ Data availability に「行を数えれば 2×2 表が出る・読むスクリプトは無い」／ 言い回し（序論の "with one command"・`sec:related`→`sec:search`・"resolved without help"・"effect"・"direction"・"doubles"・"every definition"・unresolved-unconsulted share を pp に）／ 表 3 の所要時間を 2 行に ／ 要旨の "Its complement"。README の名前を原稿の名前にし、metrics.json のキーとの対応を表にした。
- **検査**: make_results に「派生表から 8 つの 2×2 表が出る」を足し、変異 2 本（DF3 を DF1 に直す・1 行落とす）と D2 の 2 倍の変異 1 本を足した。selftest OK・`run.sh` 緑（結果は不変）・build 28 頁・Overfull は前と同じ 3 件。
- **残したもの**: 所属の書き方（"Hiroshima, Japan" だけ）は研究者に聞く。README の引用の題（旧い題）と Data availability の DOI は S9。

## 判断 30: 所属・`/cross-review` 2 巡（2026-11-22・論文用 `1f75851`〜`bbd436e`）

- **研究者の決定**（AskUserQuestion）: 照会の返事はまだ無い → RQ4 の "at the time of submission we had not received a reply" はそのまま。所属は推奨どおり "Independent researcher, Hiroshima, Japan"（`1f75851`）。
- **1 巡目**（範囲 `75e8e76..1f75851`・コードと文章の 15 ファイル。生成物と tsv は外した）: Codex 57,210 トークン・4 件 ／ code-reviewer（Sonnet）10 件。採った: D2 の 4 件を「まだ開いていた」と書かない（原典は各タスクの終わり方を書いておらず、配信者は諦めても終わる・Codex と Claude が一致）／ 序論の "in this way" を Sychev 2022 のしたことに限る ／ CV3 の自己検査が中心の取り違えを見分けない（手計算 17/600 の例を足した）／ Data availability の「どのスクリプトも読まない」（今回足した検査と矛盾）／ 検索の数は works でなく records、全文は read でなく searched、"without consulting" も 50 of 185 ／ 2 回目の査読の後に足した解析（CV3・D2 の 4 件）を方法の節に ／ "largely cancelled" に検査 ／ CV3 の言い換え。採らなかった: Codex 1（生成物を範囲から外したための誤検知・ビルドは通る）。要旨の "one published instance" は判断 26 の研究者の言い方なので変えていない。（`5567594`）
- **2 巡目**（範囲 `27a8ef2..5567594`・今日の差分）: Codex 43,593 トークン・3 件 ／ code-reviewer 8 件。採った: 派生表の検査が不正な値を通す（終わりのコードと 0/1 の旗を検査・変異 2 本）／ 助けの割り当ては利用ではない ／ D2 の "end of observation" の残り 3 か所（128・192・結論）／ 別の版で判定した 2 行 ／ 並べ方の同時刻の扱い ／ 2 回の査読の間の改訂計画 ／ 派生表の検査は分析との照合であってコーディングとの照合ではない ／ "largely" の読み方をコメントに。採らなかった: "positive in both"（0 より大きいという中身のある言明）・Highlight 3（"postponed"＝D1 と "unresolved by the study's end"＝D2 の or）。（`bbd436e`）
- **Codex 2 巡で同じ指摘が 2 回**: 要旨の "one published instance" が「未解決を解決と読む例」に見える（1 巡目 2・2 巡目 3）。研究者に聞いた → 推奨どおり限定を足す: "Our searches found one published instance, outside debugging, reading unrecorded help as no help."（他を削って 249 語・`84a9eb5`）。判断 26 の「INSTANCE として数える」は変わらない。
- **検査**: make_results selftest OK・run.sh 緑（結果は不変・provenance の analyze.py の hash だけ変わった）・build 29 頁（上限 35）・Overfull 3 件（前と同じ）。

## 判断 31: 照会への返事なし → 枝 B で投稿へ（2026-12-16・研究者の決定）

- **事実**: 2026-11-21 に送った照会（Alaboudi・LaToza）に、12-16 の時点で返事が無い（研究者の言「著者から返信来ない」）。待つ目安 12-05（判断 5）を過ぎた。RQ4 の "at the time of submission we had not received a reply" はそのまま。
- **投稿する価値の議論**（研究者の求め）: 返事は RQ1〜3 の前提ではない（共有のコーディングだけで閉じる）。問い 4 の答えがあれば [A, U] を狭められたが、本文はすでに上限として読む形。弱さは返事と別の所にある —— D1 の 11.2pp は 89 件中 10 件・うち DF3 が 8 件（除くと 2.6pp）、D2 は 2 件か 1 件（4 件を打ち切りなら 0）、debugging の誤読の実例は 0 件。いちばん頑健なのは RQ4 の定義に依らない算術（10 + 0.15×79 ≈ 22/89 ≈ 25% ≠ 33%）。主なリスクは「重要性が薄い」での不採択で、返事の欠けではない。原著者が査読者になりうる（RQ4 は査読で問われる）。
- **選択肢**: A JSS へそのまま ／ B 短い論文に組み直す ／ C プレプリントだけ ／ D 返事を待つ。私の推奨は A＋C（原稿はほぼ完成で追加の費用が小さい）と、止める規則（重要性での不採択なら止めてプレプリントで残す・3 回目の大きな改訂はしない）。
- **研究者の決定**: 投稿する（「じゃあ投稿するか.進めて」）。→ S9 へ。
- **Gmail の一次の確認**（2026-12-16・研究者の指示で Chrome から mmiura.network 側を読み取りだけ）: スレッド "A few questions about the consultation figures in \"What constitutes debugging?\" (EMSE 28:117)" は 2 通で、どちらも研究者の送信（11-21 17:36 と、研究者が送った催促 12-14 20:47）。宛先は `tlatoza@gmu.edu`・`aalaboud@gmu.edu`。`in:anywhere`（迷惑メール・ゴミ箱を含む）で 11-20 以後の mailer-daemon・postmaster・gmu.edu・alaboudi・latoza を検索して、該当はこのスレッドだけ。不達の通知・自動応答・返事は無い。→ 2 通とも届いた前提でよい（届いたことの証明ではない）。催促は送り済みなので、追加の再送はしない。

## 判断 32: S9 の前半 —— DOI の予約・原稿の差し替え・タグ（手元）・zip と PDF の検証（2026-12-16）

- **Zenodo**: 自動モードの規則（`Read(//c/zenodo/**)` を拒否）で私は token を読めない → scratchpad の `zen_reserve.py` を研究者が `!` で実行した。1 回目は私の検査の誤り（一覧の API が `status=draft` でも公開済みの 23029603 を返し、それを下書きと数えた）で作成の前に止まった（何も作られていない・`zen_reserve_out.run1-aborted.json`）。`submitted` が偽のものだけを数えるように直して 2 回目: 再現一式の新しい版の下書き **25247257**（予約 DOI `10.5281/zenodo.25247257`・concept 23029602・前の版の zip を引き継いでいる・版は空）／ プレプリントの下書き **25247276**（予約 DOI `10.5281/zenodo.25247276`）。どちらも unsubmitted。
- **論文用リポジトリ** `66d7383`: Data availability の DOI を 25247257 に。README のバッジ・アーカイブの節（前の版 23029603・concept 23029602・プレプリント 25247276）・引用の bibtex（今の題・版 `submission-jss-2026-12-16`）。`run.sh` exit 0（結果は不変）・`build.sh` exit 0（29 頁・要旨 249 語）。
- **タグ** `submission-jss-2026-12-16`（注釈付き・`66d7383`・手元だけ・未 push）。
- **zip**（`git -c core.autocrlf=false archive`）: 179,389 B・SHA-256 `606e6f4a…89c9d5`。展開してファイルの一覧（42）と各 blob のハッシュがタグと一致。`raw/` に D1 を置いて `run.sh` exit 0・`build.sh` exit 0（29 頁）。
- **プレプリントの PDF** = 展開した zip から組んだ `main-jss.pdf`（29 頁・SHA-256 `0a5fd56e…7742f1`）。脚注 "Preprint submitted to Journal of Systems and Software"・DOI は 25247257 だけ・GSE 0 件。
- **公開前の履歴の検査**: `origin/main..revision-jss` の 31 コミットを、私の grep（作者のメールの `\ead` だけ・既知）と security-checker（コミットごと・31/31 件）で。止めるもの 0。LOW 1（audit の README に元データのセッション名 "Video8"・人名でも URL でもない → 直さない）。私が派生表の URL 0 件を確かめた。
- **`/cross-review`**: `66d7383` は DOI と引用の文字列だけ（2 ファイル・7 行）なので回さない。本文の中身は判断 30 の 2 巡の後に変わっていない。
- **次**（研究者）: `zen_fill.py` を `!` で実行（下書きにファイルとメタデータ・公開しない）→ 下書きの画面を見る → push（`revision-jss` を main へ早送り・タグだけ）→ Zenodo の 2 件を公開 → DOI の解決を確かめる → JSS へ投稿。

## 判断 33: push・投稿前の読みやすさの手直し（図 1・要旨の恒等式）（2026-12-16・研究者の決定）

- **push**（研究者の承認「これで」）: 論文用 main を `66d7383` へ早送り・タグ `submission-jss-2026-12-16` だけ（成功・公開のタグの頁は 200）。Chrome の Zenodo はログインしておらず下書きの画面は見られなかった（API の応答と MD5 で確かめた）。
- **研究者の問い**（頁数・JSS への貢献・一般化・分かりやすさ）への私の点検: 頁は 29（36 未満）で規程内。ただし本文約 11,000 語・図 0 枚。一般化の核 U − A = u·q が §3 と §7.3 にしか無く、要旨と Highlights に無い。JSS の 20 件の査読依頼の上限（arXiv 2601.19217）では、読み始めの分かりやすさが査読者の集まりに効く。→ Zenodo の公開を止めて 3 点を直すと提案し、研究者が採った（「ちょい修正してからにするか.図なども併せてやろう」）。手描き風の図は学術誌で浮くので使わず TikZ。
- **直したもの**（論文用 `17e17f2`）: 図 1 = D1 のモザイク（行の高さ = 解決 / 未解決、各行の濃淡 = 相談なし。A = 薄い面積、u·q = 濃い面積、U = 合計、A|R = 薄い部分の幅）。数は `\R{}` から pgfmath で計算。要旨に恒等式・3 文目を "ends not only when fixed but also when"・b/(a+b) の括弧を外した。序論に恒等式と図への参照・時間制限のあるアシスタントの評価の 1 文（§7.3 = `sec:beyond` の範囲）。Highlight 1 を「差は未解決かつ相談なしの単位」。キャプションのデータに依る文を make_results で検査し、変異を付けた。
- **`/cross-review` 1 巡**（範囲 `66d7383..17e17f2`・5 ファイル）: Codex 3 件（中 2 件は該当なし = 図は PDF で目で確かめ Overfull は前と同じ 3 件・`build.sh` が LaTeX まで組む／低 1 件 "done" は採る）。code-reviewer: HIGH 0・数式と座標は手計算で一致。採った: "done" → "attempted"・§7.3 は "worked on"／要旨の最後の文（"observational studies, reanalyses and tool evaluations"）・恒等式の文を記号で始めない／キャプションの譲歩／`\S` の改名／b = 0 の変異。採らなかった: Highlight 1 の言い換え（Highlight 2 が差を定義）・図の pp と % の不揃い（本文の慣例）・図の幅（PDF で確かめた）。（`0da13db`）
- **検査**: selftest OK（新しい変異 2 本とも "Fig. 1:" で止まる）・`run.sh` exit 0（結果は不変）・build 29 頁・要旨 248 語・Overfull 3 件（前と同じ）。
- **タグ**: 公開済みの `submission-jss-2026-12-16` は図の前を指すので付け直さず、新しいタグ `submission-jss-2026-12-16b`（`0da13db`・手元）。README の版名もこれに。zip 180,790 B・SHA-256 `445678d6…6c5f7e`・42 ファイルの一覧と blob が一致・展開して `run.sh` と `build.sh` exit 0。PDF 218,370 B・SHA-256 `defc76c4…76f9f`。公開前の grep（2 コミット）0 件。
- **次**: 研究者の承認で push（main を `0da13db` へ・タグ `submission-jss-2026-12-16b` だけ）→ `zen_replace.py`（下書きのファイルを差し替え・公開しない）→ `zen_publish.py`（MD5 を新しいファイルに直した）→ DOI の解決 → JSS へ投稿。

## 判断 34: push・Zenodo の公開・投稿の一式（2026-12-16）

- **push**（研究者の承認「push して」）: 論文用 main を `0da13db` へ・タグ `submission-jss-2026-12-16b` だけ。公開のタグの頁は 200。
- **Zenodo**（研究者が `!` で実行）: `zen_replace.py` で下書き 2 件のファイルを図 1 の版に差し替えた（MD5 が手元と一致: zip `01301d6d…`・PDF `3e0e6ce0…`）。`zen_publish.py` で 2 件を公開（どちらも 202・state done）。DOI の解決を確かめた: `10.5281/zenodo.25247257`（Dataset・版 `submission-jss-2026-12-16b`・concept 23029602）・`10.5281/zenodo.25247276`（Preprint・concept 25247275）。どちらも CC BY 4.0。最初の `zen_replace.py` は 120 秒を超えて背景に回ったが、完了して結果を保存していた（二重には走らせていない）。
- **投稿の一式**: scratchpad の `jss-submission/`（`make_jss_bundle.py` で、タグの paper/ から 4 つの \input を main.tex に取り込み・refs.bib・Tectonic で main.bbl・highlights.docx）。単独で組んで 29 頁・本文の文字列がタグの PDF と一致・Overfull は同じ 3 件。手順と入力は `jss-submission-steps.md`、カバーレターの下書きは `cover-letter-jss-draft.md`（EMSE の経緯を書くかは研究者）。
- **次**: 研究者が JSS に投稿 → 原稿番号を記録 → GSE 側の PR（steering だけなので push だけでよい）。

## 判断 35: 投稿は次のセッションへ・一式を steering に写した（2026-12-16・研究者の決定）

- **研究者の決定**: カバーレターに EMSE の経緯（査読に回らず不採択）は書かない。具体的な投稿は次のセッションから（引き継ぎ `_handoff/next-session-p321-jss-submit.md`）。
- **写したもの**（scratchpad は消えうるので）: `jss-submission/`（main.tex `4e1d546a…`・refs.bib `262f5dce…`・main.bbl `a38a402a…`・highlights.docx `503087ed…`・highlights.txt・abstract.txt `6668f20d…`・make_jss_bundle.py）／ `zenodo-runs/`（Zenodo のスクリプト 4 本と実行結果の JSON。token は含まない）。`jss-submission-steps.md` の置き場所を写しに直した。

## 判断 36: JSS へ投稿した（2026-12-16・研究者の指示「claude in chrome で一気に進めて」）

- **受付**: 2026-12-15T18:22:34Z（日本時間 12-16 03:22）に受付のメール（件名 "JSSOFTWARE-D-26-03690 - Confirming your submission to The Journal of Systems & Software"・em@editorialmanager.com）。**原稿番号 JSSOFTWARE-D-26-03690**・種別 Research Paper。下書きの段の番号は JSSOFTWARE-S-26-04848（システムが組んだ PDF のファイル名）。
- **照会**: 投稿の前に Gmail（mmiura.network・`in:anywhere`）を見て、原著者のスレッドは研究者の送信 2 通（11-21・12-14）だけ・返事も不達もない → 本文の RQ4 はそのまま。
- **操作の分担**: 私が Chrome で入力とファイルの添付をした。研究者がしたこと: Elsevier へのサインイン・雑誌の登録の規約への同意（自動モードの検査が私の同意を止めた）・最後の "I accept" と Approve Submission（1 回目は Edit Submission を押して下書きに戻った → 私が PDF を組み直して承認待ちに戻し、2 回目で受付）。
- **雑誌の登録**（研究者の承認）: Title "Mr."（研究者の選択）・Independent researcher・Hiroshima・JAPAN・ORCID 0009-0000-4196-0508（結び付け済み）・査読者として登録しない・マーケティングのメールを断った。登録の分類 3 つとキーワード 6 つ（論文と同じ）。
- **添付した 7 ファイル**（写しは `jss-submission/`、Drive `JSS/JSSOFTWARE-D-26-03690 (submitted 2026-12-16)` に 9 ファイル＝下の 7 ＋ cover-letter.tex ＋ システムが組んだ PDF）:
  - Manuscript = 公開済みのプレプリントの PDF（Zenodo 25247276 から取得・SHA-256 `defc76c4…76f9f` が判断 33 と一致・29 頁）。⚠️ `jss-submission-steps.md` は「main.pdf は上げない」だったが、JSS の規程の原文は「LaTeX のときは編集できるソース一式と PDF を一緒に」（Chrome で guide-for-authors を読んだ）→ 規程に従った。
  - LaTeX Source Files = main.tex・refs.bib・main.bbl（判断 35 の SHA-256 と同じもの）。
  - Highlights = highlights.docx。
  - Cover Letter = `cover-letter-jss-draft.md` の本文をそのまま LaTeX で 1 頁に（研究者の選択「下書きのまま」・`cover-letter.tex` / `.pdf`）。
  - Declaration of Interest Statement = 私が作った Word（`make_declaration_docx.py`）。Elsevier の申告ツール（declarations.elsevier.com）は雑誌からのリンクでないと進めなかった。1 版目は ☒/☐ の記号を使ったが、システムが組んだ PDF で記号が消えて「ない」と「ある：」の 2 文が区別できずに並んだ → 記号なしで「ない」の 1 文だけの版に差し替え、組み直した（`63ef48aa…`）。
- **画面の入力**: 原稿の分類 = Empirical research & measurement／Human/social aspects／Maintenance & Evolution/program analysis/comprehension。題・要旨（abstract.txt と 1 字も違わないことを確かめた）・キーワード 6。著者 1 名・CRediT は原稿と同じ 8 役割。資金 = なし（"Funding information is not available"・原稿の Funding の節と同じ）。
- **質問票**: 資金を謝辞に書いた確認・著者の承認・未発表の確認 = 確認／Open Science Initiative = Yes（判断 13）／データのリンク = 10.5281/zenodo.25247257／データの申告 = Other ＋ DOI の説明／**SSRN への無料のプレプリント掲載 = No**（Zenodo にプレプリントがあり DOI が二重になる・私の判断）／**採択後に学会から発表に誘われること = No**（登壇しない方針・memory）／ORCID の欄 = "Mikoto Miura (0009-0000-4196-0508)"。推薦の査読者の欄は無かった。
- **システムが組んだ PDF の確認**（36 頁）: 表紙・カバーレター・Highlights・原稿 29 頁（上げた PDF と文字列が同じ。違いはシステムが足した "Click here to view linked References" の 1 行だけ）・LaTeX へのリンク 3 頁・申告。図 1・表 1〜7・参考文献・ORCID あり・GSE 0 件。システムは上げた PDF をそのまま使い、LaTeX からは組んでいない。
- **画面の操作の技術メモ**（次に EM を触るとき用）: EM は内側の iframe に画面があり、Chrome の file_upload は届かない → 外側に中継の `<input type=file>` を作って受け、DataTransfer で iframe の入力へ移した。分類とキーワードのポップアップは別ウィンドウ（タブのグループの外）に開く → 同じページに iframe で開くか、送信の応答を fetch で受けて `opener.classids` / `opener.keywordIDs` を自分で入れて `updateClassifications()` / `updateKeywords()` を呼んだ。要旨の「確認が要る」の印は欄を開いて Next を押すと消える（消えないと Build PDF が無反応）。
- **次**: 編集者からの返事を待つ（引き継ぎ `_handoff/next-session-p321-jss-reply.md`）。

## 判断 37: JSS は査読に回さず不採択・Elsevier から移送の提案（2026-12-18・枝 B-T）

- **事実**（逐語は `jss-reply-2026-12-18.md`）: 2026-12-17T21:05Z に編集長（D. C. Shepherd）から不採択。理由の文は "This paper is not yet ready for publication in a leading journal. Please consider getting feedback from workshops or conferences prior to submitting to JSS." だけで、Comments to Authors は空。35 秒前に Elsevier の Transfer Your Manuscript から移送の提案（5 誌）。原著者の照会の返事は無い（RQ4 はそのまま）。
- **分け方**: 範囲（scope）の理由ではなく、出来（readiness・quality）の理由。ただし個別の指摘が無い定型の文で、何が足りないかは分からない。査読者が集まらなかった件ではない（事前の選別の段で落ちた）。EMSE（11-21・査読の手不足）に続いて 2 度目の desk reject。
- **編集者の勧め（workshop・会議で意見をもらう）**は、登壇しない方針（memory `feedback_venue_no_talk_zero_cost`）と合わない。
- **移送の候補**: 費用なしで出せるのは HYBRID の IST と SCP だけ（購読型の道。規程の原文は未確認）。Array・High-Confidence Computing・J. Web Semantics は APC のある完全 OA なので外れる。
- **未決（研究者が決める）**: (a) attack-me の round 3 を先に回すか、(b) 次の投稿先（移送で IST／SCP、移送を断って別の雑誌）。
- **研究者の決定**（2026-12-18・AskUserQuestion、どちらも推奨の案）: (a) 先に attack-me の round 3 を回して原稿を直す（編集者の役は事前の選別の 4 基準 = 科学的な質・新しさ・英語と体裁・範囲に絞る）。(b) 次の投稿先は Elsevier の移送で IST（購読型）。移送は直した原稿を移送の先で差し替えてから出す。
- **次**: 引き継ぎ `_handoff/next-session-p321-round3-ist.md`。移送の提案は受けるまで保留（'Decline all' は押さない）。
- **追記（同日・研究者の指示）**: IST は仮。「IST で本当に合っているか否かなどの厳密なジャッジをしたうえでの判断を行うようにしよう」。移送の外も含めた投稿先の判定（基準を先に固定・一次の根拠つきの表）を round 3 の前に行い、その後に研究者が確定する（引き継ぎ §1.5）。

## 判断 38: 投稿先の判定の基準を、候補を見る前に固定する（2026-12-18・引き継ぎ §1.5-1）

- **§1 で測った事実**（2026-12-18）:
  - 原著者の照会の返事は無い（Gmail `from:gmu.edu OR alaboudi OR latoza` 12-15 以降 0 件）→ RQ4 はそのまま。
  - 移送の提案に期限の記載は無い（メールと journalfinder の頁）。Elsevier の説明頁（elsevier.support「How can I transfer my rejected manuscript…」2025-12-16 更新）は「移送を確定してから 90 日以内に改訂して投稿を完了する。過ぎると失効しファイルは消える」。→ 確定を急ぐ理由は無い。確定は round 3 の直しの目処が立ってから。
  - IST の規程（sciencedirect.com guide-for-authors を Chrome で読んだ）: 購読型は「No publishing charge」（journalfinder の頁）。Research Paper は最大 15,000 語で、参考文献と付録も数え、図と表は 1 つ 200 語。構造化要旨（Context・Objectives・Methods・Results・Conclusion）が無いと扱わない・300 語以内。キーワード 1〜7。Highlights は任意（3〜5 個・各 85 字以内）。データは Option C（リポジトリに置いてリンク）。LaTeX は編集できるソース一式と PDF。査読は single anonymized・編集者が先に選別。短い論文の節（Short Communications・2,500 語・"Negative" results も対象）がある。
  - 原稿の長さ（JSS に出した `main.tex` を texcount）: 本文 14,661 語（参考文献を含む）＋見出し 296＋キャプション 406、図表 8 つ。IST の数え方で約 15,360 ＋ 1,600 ≈ 17,000 語 → **上限を約 2,000 語超える**。要旨は 248 語で構造化されていない。
- **判定の基準**（候補の値はこの順に表へ入れる。候補を見た後で基準を足したり重みを変えたりしない。変えるときは理由を書いて別の判断にする）:
  - (a) 範囲: 誌の aims and scope の原文が、この論文の型（公開データ 2 つの再解析・デバッグ中の助けの求め方・観察研究の指標の測定の妥当性）を含むか。逐語を引く。
  - (b) 前例: 直近 3 年（2024〜2026）にその誌に同じ型の論文（開発者の観察・人の側面の実証・既存データの再解析・測定の妥当性）が載っているか。題で数え、件数と例 2〜3 件の DOI を残す。
  - (c) 事前の選別の厳しさ: desk reject の率・受理率・編集長の方針の公開の文（例: 「leading journal」型の門があるか）。公開の数字が無ければ「不明」と書く（推測で埋めない）。
  - (d) 型と長さ: 原稿の型（research／short／data／replication・reanalysis の枠）と語数・頁の上限。今の約 17,000 語（IST の数え方）が収まるか、どれだけ削るか。
  - (e) 費用ゼロ・登壇なし・購読型またはダイヤモンド OA の道（memory の方針。APC のある OA は外す）。
  - (f) 初回の判定までの日数（誌の公開の値）。
  - (g) 他の論文の投稿先との重なり（進行中: IME=BRM・照合=JEDM・論文 3=MBR・RMAL＝RMAL-D-26-00674）。
- **判定の重み**（先に決める）: (a)(e) は門（満たさなければ外す）。残りは (c)(b) を重く、(d)(f)(g) を軽く。2 回の desk reject（EMSE・JSS）を受けて、(c) と (b) で「同じ型が査読に回って載っている誌」を優先する（§1.5-3）。
- **候補の出し方**: 移送の IST・SCP に、移送の外の購読型・ダイヤモンド OA の SE 誌と実証の手法の誌を加える。EMSE・JSS は外す。洗い出しはサブエージェント、規程の原文は私が Chrome で確かめる。

## 判断 39: 次の投稿先は Programming 誌（2026-12-18・研究者の決定）

- **判定**: `venue-judgement.md`（判断 38 の基準・門 a/e・重い c/b）。候補 16 誌のうち門を通って残ったのは IST・SCP・Programming 誌・JSERD（JSEP は一次が取れず保留）。私の推奨は Programming 誌を第一、SCP（移送）を予備、IST は推奨しない（IST の 2026 年の編集者ノート doi:10.1016/j.infsof.2026.108197 が挙げる事前の選別の門に、公開データ 2 つの再解析・単著・独立研究者がそのまま当たりうるため）。
- **研究者の決定**（AskUserQuestion・推奨の案）: **The Art, Science, and Engineering of Programming**（AOSA・ダイヤモンド OA・費用ゼロ）。次の締切 **2027-02-01**（AoE）→ 初回の通知 04-01 → 改訂 05-01 → 最終の通知 05-15。
- **規程の要点**（programming-journal.org・2026-12-18 に取得）: 誌の LaTeX の雛形が必須。本体 22 頁（誌の様式）まで・参考文献と付録は無制限。要旨は 500 語までの平易な文で Context/Inquiry/Approach/Knowledge/Grounding/Importance を含む（形式に合わないと査読なしで落とす）。英語の水準が低いと査読なしで落とす。"Papers whose length is incommensurate with their contribution will be rejected." 論文の型（Art/Science/Engineering）と専門領域を投稿時に申告（ここは Science (Empirical)・Testing and debugging／Programming environments）。全査読は 3 人以上・2 回（1 回目で選ばれた論文に改訂を求める）。ACM の分類が必須。"must not overlap significantly with the authors' previously published work, and must not be under review for another journal" → Zenodo のプレプリント（査読なし）は出版に当たらないと読む（投稿の欄で開示するかは研究者）。arXiv には誌が代わりに載せる（"right to act as 3rd-party uploader"）→ 研究者の arXiv の endorsement は要らない。著作権は著者・既定は CC BY。
- **移送**: SCP の提案は予備として残す（'Decline all' を押さない）。提案に期限の記載は無い。IST への移送は使わない。
- **round 3 への影響**: 編集者の役（E）は Programming 誌の Associate Editor の立場で、選定の基準（"Novelty and Importance"・"Scholarship and Clarity"・Science の論文は "describe the methods or formalisms in detail, as well as any data and scripts used to analyze it"）と、査読なしで落とす条件（英語・要旨の形式）と、長さが中身に見合うかで判定させる。査読者の接地は Programming 誌に載った開発者の研究（例: 2025 "Dynamic Program Slices Change How Developers Diagnose Gradual Run-Time Type Errors"）を候補にする。直しは「本体を 22 頁へ絞り、残りを付録へ移す」と要旨の 6 項目への組み替え。
- **次**: 引き継ぎ `_handoff/next-session-p321-round3-programming.md`。

## 判断 40: 論文としては止め、引き継ぎの ZIP にまとめる（2026-12-19・研究者の決定）

- **研究者の言**: 「これは論文として書く価値自体があるのかがわからない」→ 私の評価（正す相手の誤読の実例が 1 件だけ・中心の差は恒等式から出る・データが小さい・DF3 を打ち切りとすると D1 の差は 2.6 pp・2 誌で desk reject）を伝えた。推奨は「止める（C）、続けるなら短い論文（B）」。研究者「B もあんま面白くなさそう」→ **論文としては止め、発見の概要をつけて他の人に引き継げる形で渡す**。
- **作ったもの**: `C:\no-help-is-not-solved-handover\no-help-is-not-solved_handover_2026-12-19.zip`（392,461 バイト・著者名を「三浦 尊統」に直し、公開向けの名前に改めた版。添える文面は同じフォルダの `handover-message.md`）。中身は 4 つ。
  - README.md（英語・発見・弱み・経緯・次の一手）
  - summary-ja.md（日本語の概要）
  - preprint.pdf（Zenodo 25247276 から取り直した・SHA-256 `defc76c4…576f9f` が判断 33 と一致）
  - 再現用リポジトリのタグ `submission-jss-2026-12-16b` の git archive
  - GSE への言及は 0 件。私信（JSS の通知の全文・照会のメール）は入れていない（JSS の理由の 1 文だけを引いた）。
- **判断 39 の扱い**: Programming 誌への投稿はしない。round 3 は回さない。引き継ぎ `_handoff/next-session-p321-round3-programming.md` と `next-session-p321-round3-ist.md` は不要になった。Elsevier の移送の提案は放置する（受けない。'Decline all' を押すかは研究者）。
- **残るもの**: Zenodo の公開物（25247257・25247276）と GitHub の公開リポジトリはそのまま。原著者から返事が来たら、ZIP の README の "Possible next steps" に沿って渡す相手に知らせる。
