# 次のセッション: IME の論文（BR-Org-26-1306）を縮めて組み直し、BRM に差し替えを出す

> 作成: 2026-12-21（G-GEAR）。枝 `docs/ime-brm-shorten`（worktree `C:/wt/ime-brm-shorten`・`origin/docs/ime-release-1.0.2-published` から切った）。記録は `.steering/20260927-ime-observation-paper-eval-design/decisions.md`（最後は判断 238・次は 239）。BRM の返事の全体の手順は枝 `docs/per-person-power-paper` の `.steering/_handoff/next-session-brm-reply.md`。

## 入口の文

```
.steering/_handoff/next-session-ime-paper-brm-shorten.md を読んで、IME の論文を縮めて組み直す修正を始めて。
```

## いきさつ

- 2026-10-10 に BRM へ投稿した（判断 236）。12-20 に状況を問い合わせ、12-21 に journal managing editors（Sam Ponton）から返事が来た。判断を待つ列の 9 番目（299 本中）だった（判断 237）。
- 研究者の判断（12-21）: 提出した版は長すぎる。今の paper-write と attack-me の目で見ても直すべきなので、編集者が判断する前に差し替えたい。
- 12-21 に、差し替えてよいかを ScholarOne の Contact Journal から尋ねた（送信済み・件名 "BR-Org-26-1306: request to replace the manuscript with a shortened version"・判断 238）。次の記録は判断 239。
  - 文の要旨: 本文が必要より長い（90 頁）。研究・データ・結論は変えずに、細部を補足資料へ移して大きく縮める作業をもう始めている。同意をもらえれば、2026 年 12 月 31 日までに直したファイルを返信で送る（ScholarOne に上げるほうがよければそうする）。列の位置は残してほしい。
  - **研究者の決定: Sam さんの OK が来てからファイルを送る**。OK が来る前でも修正は進める（「もう始めている」と書いたので）。

## 測った長さ（12-21・提出した版）

- `C:/ime-submission/main-submission.pdf`: 90 頁・約 34,800 語（pypdf で数えた。参考文献を含む）。補遺 `supplement.pdf` は 174 頁。
- 節ごとの語数（`papers/ime-observation/manuscript/sections/*.tex`、コメントを除いて `wc -w` で数えた。TeX の命令を含むので目安）:
  - method 6,873
  - results-agreement 3,457
  - recoverability 2,716
  - logger 2,621
  - observability 2,087
  - limitations 1,568
  - dataset 1,438
  - related 1,435
  - discussion 1,368
  - declarations 1,237
  - recommendations 799
  - introduction 767
  - conclusions 684
  - cost 568
  - results-text 483
  - 合計約 28,100
- 比べると、段 1 の論文（BR-Org-26-1787）の本文は 20 頁・約 8,700 語。

## 手順

1. **始める前に**
   - Skill `paper-write` を読む（とくに「直しは足すより移す」「但し書きを 1 か所に」「語数を機械で測る」）。最後の段で Skill `attack-me` を使う。
   - BRM の投稿規程（Submission guidelines）を一次で読み、本文の長さ・抄録・図表の上限があるかを確かめる。memory `reference_brm_scholarone` に、curl ＋ cookie で原文が取れたとある。比べるために、BRM の最近の方法の論文（ツールの検証の論文）の長さも 2〜3 本測る。
   - そのうえで目標の長さを決め、decisions.md に書く。目安は本文 30〜40 頁（約 10,000〜13,000 語）だが、これは 12-21 の見積もりで、規程を見て決め直す。
   - **直す範囲**（研究者の言・12-21「短縮するだけでなく内容や構成なども必要であれば修正する」）: 縮めるだけでなく、次のものも必要なら直す。
     - 節の構成と順序。
     - 主張の立て方と新規性の書き方。
     - 序論・考察の組み立て。
     - 図表の選び方と置き場所。
     - 文の書き方。
     paper-write の今の基準（主張と新規性を先に確定する、中心の仕組みごとに「何を確かめるつもりで・何を測り・何が分かり・なぜ大事か」で組む、但し書きを 1 か所に）で組み直してよい。
   - **変えないもの**（編集部に「研究・データ・結論は変えない」と約束した）:
     - 研究の計画と事前登録の記述・逸脱（D1〜D13）。
     - データ。
     - 生成した値（`generated/values.tex`・`generated/*.tex`）。
     - 結論の向き。
     主張を根拠に合わせて狭める・言い直すのは構わない。新しい解析を足す、結論の向きを変える、といった直しが要ると分かったら、そこで止めて研究者に聞く（編集部への約束を越えるので、続けるなら先に編集部に伝える）。
   - 本文から外したものは補遺へ移し、消さない。どこへ移したかの表を残す。
2. **外枠を先に作る**: `manuscript/outline.md` を今の形で読み、縮めた後の節の構成と、主張と根拠の対応表を作る。研究者に見せてから本文に手を付ける。method と results-agreement と recoverability と logger が大きいので、詳細な手順・層ごとの表・事後の解析を補遺へ移す候補にする。
3. **本文を直す**: 節ごとに直し、そのたびに `bash build.sh <template> <out>` で組み、エラー・未定義・overfull・`\rv` の未生成が 0 であることを確かめる。テンプレートは Springer の sn-article-template（BUILD.md の SHA-256）。この機械では `C:/ppm-submission/tpl` にあるはず（無ければ BUILD.md の手順で取る）。語数と頁数を毎回測って記録する。
4. **attack-me**（投稿の前）: 縮めた版にかける。指摘は一次で裏取りし、直すかは研究者が決める。
5. **差し替えのファイル**: `C:/ime-submission/` の形で作り直す。
   - main-submission.pdf と supplement.pdf を作り直す。
   - title-page は変えなければそのまま使う。
   - カバーレターを直すかは研究者に聞く。
   - 古い版は `C:/ime-submission/submitted-20261010/` へ移して残す。
   - SHA-256（先頭 16 桁）を記録する。
6. **送る（Sam さんの OK の後だけ）**: Sam さんの返事は ScholarOne と受信箱の両方で確かめる。
   - OK が来たら、指定された経路（返信か ScholarOne か）で送る。送る文は先に研究者に見せる。
   - 12-31 に間に合わないときは、その前に遅れと新しい日付を Contact Journal で知らせる（研究者の承認を得て）。
   - 断られたとき（今の版で判断する、と言われたとき）は送らずに止め、研究者に聞く。
7. **公開物**: 公開 repo（v1.0.2）と Zenodo のプレプリントは 10-10 の原稿を持っている。差し替えた原稿を新しい版として出すかは研究者が決める（急がない。出すなら v1.0.3 で、Zenodo の newversion のスクリプトは token を表示せず、研究者に `!` で流してもらう）。
8. **記録**: 判断 239 以降に、Sam さんの返事・目標の長さ・移したものの表・送ったファイルを書く。.steering だけのコミットは push だけ。原稿の変更は PR にする（CI は papers/ では軽い。git-workflow ルール 6）。

## してはいけないこと

- 研究・データ・結論の向き・事前登録の記述・生成した値を変えない（編集部に約束した）。構成・主張の立て方・文は直してよい。
- Sam さんの OK の前に差し替えのファイルを送らない。返信・送付・Submit は研究者の承認なしに進めない。ログインは研究者が行う。
- 認証情報・住所・電話をチャットや記録に書かない。
- 論文の成果物は学術的な英語で書き、GSE に触れない。
- 打鍵の中身・NDJSON の生ログを外部の LLM（Codex を含む）に送らない。
- LaTeX のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない。Edit か Write で作った .py で行う。
- 開発の repo で `git add -A` や `git add <dir>` を使わない。応答は日本語で書き、★ や ⚠️ を多用しない。
