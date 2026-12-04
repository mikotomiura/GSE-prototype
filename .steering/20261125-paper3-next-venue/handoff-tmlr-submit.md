# 引き継ぎ: TMLR が投稿を再開したら論文 3 を投稿し、プレプリントを新しい版にする（2026-12-04 → 年明け）

作業場所: `~/GSE-prototype-paper3`（worktree・枝 `docs/gse-paper3-per-person-learning`）。始める前にこのファイルだけでなく、同じ dir の `decisions.md`（判断 4・11・12）と `tasklist.md` を通して読む。

## 前提（確かめ済み・2026-12-04）
- TMLR は年末年始に新規の投稿を止める（保存した TMLR のページの告知では 12 月 2 日〜1 月 5 日ごろ・判断 4 と 12）。最初に OpenReview の TMLR の投稿ページで、再開したかを確かめる。まだなら何もしない。
- 投稿の材料はできている。
  - 本文と付録: `papers/per-person-learning/manuscript/tmlr.tex`。`paper-write/to_tmlr.py` が main.tex と supplement.tex から作る（判断 11）。匿名で、著者欄は "Anonymous authors"。Code availability ではリンクを伏せ、匿名の写しを補足に付けると書いている。
  - 補足の ZIP: `papers/per-person-learning/manuscript/tmlr-supplement-code.zip`。git で追跡していない。16.1 MB、SHA-256 は 625849255ebb11a8… で始まる。作り直すときは `public-repo/make_anon_zip.py ~/per-person-keystroke-models v1.1.0 <出力>` を使う（判断 12）。
  - 公開 repo: v1.1.0 で、Zenodo の DOI は 24817852（全版の DOI は 24395568）。main.tex の Code availability はこの DOI を引いている。
- keywords は LaTeX に欄が無く、OpenReview のフォームで入れる。案は "personalization, machine learning, evaluation protocol, baselines, hidden Markov models, keystroke logs"（判断 11）。

## 研究者が決めたこと（聞き直さない）
- プレプリント（Zenodo 24402361）は、投稿と同じ時期に新しい版にする。tmlr.sty の [preprint] を使い、投稿先と状態は書かない（判断 11 の研究者の選択 (2)）。
- 公開物（README・Zenodo・プレプリント）に投稿先と状態を書かない。
- 投稿画面の同意の印は私が押す。取り消せない操作（規約の同意・Submit）は、押す直前にチャットで 1 回確かめる。Submit の前に、組んだ PDF を研究者に見てもらう。

## 次にすること
1. 再開を確かめる。あわせて Author Guidelines と投稿フォームの欄（補足の上限は 100MB、PDF の様式）が 12 月から変わっていないかを読む。変わっていれば、その点だけ直して decisions に記録する。
2. `to_tmlr.py` で tmlr.tex を作り直して組む（警告・はみ出し 0）。PDF のメタデータ（Author・Title）が空であることと、著者を示す語が無いことを grep で確かめる。原稿を 12-04 の後に直していなければ、tmlr.tex に差分が出ないはず。
3. ZIP を作り直すか、そのまま使う。公開 repo に v1.1.0 の後の版が無ければ、そのまま使う（SHA-256 を照合する）。作り直したら展開し、`git init` してから `tools/verify.sh` を回し、全部通ることを確かめる。
4. Chrome で OpenReview の TMLR の投稿フォームに入れる。入れるのは題・要旨・keywords・PDF・補足の ZIP。Submit の前に研究者に PDF を見てもらい、押す直前に確かめる。投稿の番号と日を decisions に記録する。
5. 同じ時期にプレプリントの新しい版を出す。
   - tmlr.tex から [preprint] の版を作る。`\usepackage[preprint]{tmlr}` にして著者欄を戻す（著者情報は記憶 user-author-identity）。Code availability は、公開 repo と DOI 24817852 の URL を出す元の文（main.tex）に戻す。to_tmlr.py に preprint の出力を足すか、別の小さなスクリプトにする。置き換えは 1 回だけ当たることを確かめる。
   - tmlr.sty の [preprint] の頭の行や脚注に "TMLR" や "Under review" が出ないことを PDF で確かめる。出るなら消す。投稿先を書かないため。
   - Zenodo 24402361 の新しい版を API で出す（token は Python の中で読み、表示しない）。版の説明・メタデータに投稿先と状態を書かない。
   - TMLR の規程は、匿名の投稿から著者名のある版へのリンクを禁じている。tmlr.tex と ZIP からプレプリントへリンクしない。
6. tasklist の最後の項目を閉じる。記憶 project-paper3-umuai-submitted を、投稿済み・番号・日に更新する。コミットして push する（PR は開かない。`.codex/budget.json` はこの worktree でコミットしない）。

## 守ること
- 実データの書き手ごとの値・打鍵の中身を開かない・repo に入れない・外部の LLM に送らない。
- attack-me は回さない（12-03 に minor で閉じた）。原稿の語や数を変えたら、そのときだけ /cross-review をかける。
