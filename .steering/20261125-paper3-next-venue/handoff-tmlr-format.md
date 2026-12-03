# 引き継ぎ: 論文 3 を TMLR の様式へ移す（2026-12-03 →次のセッション）

作業場所: `~/GSE-prototype-paper3`（worktree・枝 `docs/gse-paper3-per-person-learning`）。最後のコミット 93166875（push 済み・PR なし）。

## ここまでの到達点
- 深さの計算 2 つ（gain-source: 頻度の傾け・合成の書き手）を本文の節 4.7 と補足 S16 に入れた（f1ef5084）。計算の記録は `~/GSE-prototype-gain-source`（枝 `exp/gse-per-person-gain-source`）の `experiments/20261130-gain-source/notes.md` と `.steering/20261130-gse-paper3-gain-source/`（tasklist は全部閉じた）。
- attack-me（revision-integrated）は round 1〜3 major → round 4 minor で閉じた（decisions.md の判断 9・10。記録は `attack-me/revision-integrated/round-3/`・`round-4/` の verdict.md）。
- venue-fit を当て直し、推奨は TMLR のまま（`paper-write/venue-fit.md` の末尾の節）。
- 本文 8,177 語・本文 PDF 25 頁・補足 22 頁（`paper-write/length-log.md`）。

## 次にすること（tasklist.md の残り）
1. TMLR の LaTeX へ移す（今は Springer の sn-jnl）。TMLR の公式の様式ファイルを取ってきて、main.tex と supplement.tex を移す。補足は付録にするか別の PDF にするかを、TMLR の Author Guidelines の原文で確かめてから決める（"Looking at the Appendix is at the discretion of the reviewers"）。
2. 匿名化（二重盲）: 著者・所属・ORCID・謝辞・公開 repo の URL（github の per-person-keystroke-models）・Zenodo の DOI（24395569・プレプリント 24402361）・自分の過去の論文への言い及びを伏せる。プレプリントは残してよい（"allowed to upload their submissions to arXiv or other preprint servers at any time"）。
3. 同じ作業で門 3 の言い換えを入れる（2026-12-03 研究者の選択）: 要旨の第 1 文・序論の第 1 段・keywords に machine learning と personalization を、問いを曲げずに入れる。今は要旨に 0 回、序論に "personaliz" 1 回、keywords は "user modelling"。序論 43 行の書き出し（"Adaptive systems that read behaviour logs, ..."）もユーザーモデルの誌の枠のまま。
4. S14〜S16 のコードと集計の値を公開 repo に入れる（Code availability の文は "will be added to the same repository before submission"）。書き手ごとの値は出さない（Data availability の約束）。入れたら文を現在形にする。ただしこの文は gain-source の凍結の句なので、変えるときは逸脱として記録する。
5. プレプリントを新しい版にするかを研究者に問う（判断 4 の「待つ間に行うこと」の最後）。

## 変えないもの（凍結）
- 窓の歩みの比べ（節 4.6・S15）の英文と置き場（条件の第 8 版）。
- gain-source の英文（節 4.7 の第 2・第 3 段落、貢献 (1) と考察の第 1 文の置き換え、要旨の "Two further checks were also added after seeing results."、3.5・限界・Code availability・補足の案内の句）。研究者は凍結し直さないと決めた（判断 9）。査読で指摘されたら扱う。
- S14 の数と読みの文。
- 様式の移しは書式だけで、語と数は変えない。移した後に texcount と PDF で語数・頁を測り直し、length-log に書く。

## 研究者が決めたこと（聞き直さない）
- 投稿先は TMLR。年内は投稿できないので再開を待つ（判断 4）。
- OpenReview の公開の査読は誌の制度として受け入れる。「公開物に投稿先と状態を書かない」は私たちの repo・Zenodo・README に当て続ける（そこに TMLR と状態を書かない）。
- 題は残す（"most of the gain ... vanishes against stronger comparisons"）。

## 入れなかったもの（査読で出たら扱う候補）
- 204 行の長い 1 文を S8 へ移す・302 行の入れ替えの段を縮める（E の M3・任意の縮め）。
- 貢献 (2) の "when consecutive symbols are strongly dependent"（監査役 2-ii・確かめていない仕組みの言い方）。
- Codex の提案: 平滑を個人側と共有側で独立に調整する比べ・放出だけを再推定する対照・比の識別の性能（独立の種での分布）。限界の Status に平滑の総量の 1 文だけ入れた。

## 守ること
- 実データの書き手ごとの値・打鍵の中身を開かない・repo に入れない・外部の LLM（Codex を含む）に送らない。
- PR を開かない（push まで）。`.codex/budget.json` はこの worktree ではコミットしない（Codex の台帳は本線 `~/GSE-prototype` のもの。wrapper は本線から回す）。
- 様式を移した後に attack-me を回すかは研究者に問う（閉じた後の書式だけの変更なら不要と勧める）。
