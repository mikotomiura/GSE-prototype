# タスクリスト

## 準備
- [x] worktree を切る（`C:/wt/per-person-power-paper`・枝 `docs/per-person-power-paper`・exp の先端 + survey の枝を merge）
- [x] 引き継ぎ・next-step-options・notes・判断 1〜25・15 を読む
- [x] 論文 3 の判断 3〜12 を読み、関係を確かめる
- [x] 研究者に費用ゼロの OA を候補に入れてよいかを確かめた（入れてよい・12-15）

## Step 0（投稿先）
- [x] 母集団を作る（20 誌以上・出どころつき）
- [x] 1 次の篩い（費用・登壇・記事種別）
- [x] 2 次の判定の基準を書く
- [x] 2 次の判定（Aims & Scope 全文・最近の論文 5〜10 本）
- [x] 表と推奨・次点 → 研究者に確かめる（BRM・判断 3・IME の論文の重なりの追記）

## Step 1（主張）
- [x] 記録した検索のやり残しの扱いを決める（判断 5）
- [x] outline.md の先頭（持ち帰り 1 文・貢献・主張しないこと）
- [x] 新しさの比べに人ごとのモデルの標本の大きさの系統を足す（判断 4・V636〜V638）

## 締め
- [x] decisions に記録・次の引き継ぎ（`_handoff/next-session-per-person-power-paper-step2.md`）・push（PR は本文の段の後。/cross-review は外枠に未公開の結果の数が入るため Codex に送らず skip）

## Step 2 以降（2026-12-15・2 本目のセッション）
- [x] 文献のラウンド（判断 4・5）: サブエージェント 3 本・カード 6 枚・V639〜V643・Google Scholar 5 本・[V583] の zip（判断 6）
- [x] BRM の規程の残り（venue-fit 第 7 節・判断 7）
- [x] outline の C1 の比べの文を直す（判断 6）
- [x] outline に節の構成と語数の予算
- [x] 本文（manuscript）と補足資料（supplement）: main.tex・supplement.tex・references.bib・generated/s-tables.tex（make_tables.py で summary.json から生成）。ビルドはエラー・未定義・overfull とも 0（main 16 頁・supplement 14 頁）
- [x] length-log に語数・繰り返しの検査（本文 5,423 語・要旨 246 語）
- [x] commit → attack-me round 1（判定 major・研究者が直す一覧を承認・事後の読みを計算済み）
- [x] round 1 の直し（3 本目のセッション・_handoff/next-session-per-person-power-paper-revision1.md）

## round 1 の直し（2026-12-15・3 本目のセッション・verdict.md の直す順）
- [x] 1 B・A・I: τ=∞ の割合と中央値だけの読み（事後）を結果の 1 段落と補足 S10 に・非単調を結果で明示（原因は未確かめ）
- [x] 2 C: 持ち帰り 1 文・考察の冒頭・結論を検出力の主張に・題を「2 つの検定に要る記録の量」の問いに・最も強い主張を要旨と序論で同文、考察と結論は短く言い換え
- [x] 3 D・E・F: 推奨を報告と計画の作法に（別の結果として報告・自分のデータと規則で地図を作り直す・陰性対照を記録と量と構成でそろえる）・長さの数を書かない・単位の換算（36 nats/時間）
- [x] 4 J・N: R の量の帰無の見分け 2〜6/15 を結果と限界に・"not an artefact" を弱める・外部の参照を超えない段での両検定の検出を 1 文
- [x] 5 K・監査 1-2〜1-4: 自分の先行と分かる書き方・その合成との違いの段落・\tbd で版・"existing" をやめる・:45 に出典・"has shown" → "argued"
- [x] 6 R2-6: Saeb [V98]・DeMasi [V535] を序論に 2 文・時間で分けることを方法に 1 文（bib に足す・citation-map に足す）
- [x] 7 H: Declarations を Open Practices の前へ
- [x] 8 G・E4・監査 3-8: 限定の文を限界の節に集める（方法の規則の段は定義だけ）
- [x] 9 L・M・R3-9: 表 2 の R k=110 3e-2 の B に印・境界のセルに印（事後・boundary.py）・"31 of 32" に数えるかの変化
- [x] 10 O・監査 3-2: 貢献 3 と outline C3 を「この変換と 1 次の神託の範囲で最大の段に届かなかった面」に
- [x] 11 R3-8: 偽陽性の門の粗さと二項の確率を限界に
- [x] 12 E5: 方法の細部（逸脱の経緯・帰無の門の数・τ の格子・計算時間・5 特徴）を補足へ
- [x] 13 E7: 結果の見出しを主張の文に・§3.3 を §3.2 に統合・貢献 2 を「2 つの土台で順序が一致」に
- [x] 14 監査 1-6（FA の区間と「感度の差とは限らない」）・1-8（R の量の帰無の短さ）・2-5（"no condition" の範囲）・3-6（S1 の出どころと "three rounds"）・3-7（115 と 15-session）・3-9（"near a boundary"）・R2-8（書き手の数の固定）・R2-11（選択の基準）・R3-13（ADEMP の表・種と並列の流れ）・E10（要旨の用語）
- [x] 15 outline: 持ち帰り・C1〜C3・最も強い主張・four temporal structures・C3 の言い方
- [x] nit: R1-n1（"both" の内訳）・R3-14（"thus" を外す）
- [x] ビルド（エラー・未定義・overfull 0）→ measure.py → length-log → commit
- [x] round 2 を回すかを研究者に問う → push（回すと答え、round 2 を回した）

## attack-me round 2（2026-12-15・3 本目のセッション）
- [x] context-A/B・panel・carryover・依頼文を作り、5 本を並列に起動（判定 major: R1 major・R2 minor・R3 minor・E 査読に回す）
- [x] 裏取り・verdict・研究者に問う（判断 8〜10）
- [x] 見分けを p ≤ .005 で読む事後の表（判断 9・水準は計算の前にコミット）
- [x] 直す順 3〜13 と nit・主張の文を得の軸の範囲に狭める（計算までの当面の形）
- [ ] 各 k で得られる得の計算（判断 8・計画を先にコミット → P は G-GEAR・R は HP Z2 か Mac）→ 本文に入れる（次のセッション・_handoff/next-session-per-person-power-paper-attainable-gain.md）
- [x] round 3（計算を入れた版で・同じ立場と文献）

## 各 k で得られる得（事後・判断 8・2026-12-15 の 3 本目のセッション）
- [x] 計画を書いてコミット（`attainable-gain/plan.md`・323a3681・計算の前）
- [x] `attain.py`（自己検査: 手計算・a = ∞ で 0・神託の得の再現は相対誤差 0）と `classify.py`
- [x] 土台 P を G-GEAR で回した（`out_P.json`・521 秒）。予測が検出しなかった 13 セル = 検出力の不足 4・得られる得がほぼ無い 9。検出した 3 セルはすべて規則を満たす。段 0 は規則を満たさない
- [x] 土台 R を袋のある機械（HP Z2 か Mac）で回す（引き継ぎ `_handoff/next-session-per-person-power-paper-attainable-gain-r.md`・計算と push だけ。論文と round 3 は G-GEAR の元のセッションで続ける）
  - 2026-12-15 HP Z2 で済み（30 並列・134 秒・自己検査は通過・袋の SHA-256 は summary.json と一致）。R の未検出 14 セル = 検出力の不足 5・得られる得がほぼ無い 9。規則で検出 2（(0.03, 50)・(0.03, 110)）。level 0 は得られない。結果は `attainable-gain/classify-out.txt`
- [x] 論文に入れる（結果 3.4・補足 S10 の段落と表 S14・主張の文と限界・判断 11）→ ビルド（main 18 頁・supplement 19 頁・エラー・未定義・overfull 0）→ measure（本文 6,369 語・要旨 247 語）→ length-log
- [x] attack-me round 3（判定 minor・R1/R2/R3 minor・E 査読に回す）→ 直し（研究者が 9 セルの 5/4 の分け・非単調は限界・round 4 は回さないを選んだ・判断 12）→ 直しの確かめを verdict の末尾に。本文 6,590 語・要旨 245 語・ビルド 0/0/0
- [ ] 投稿の準備（原稿の tbd の空欄・公開の置き場・投稿用の版面）
  - [x] 研究者の判断 3 つ（置き場＝新しい repo＋Zenodo・事前登録＝英訳＋SHA-256・得のコードを写す）→ 判断 13
  - [x] 著者・所属・ORCID・資金を IME の論文（BRM に投稿済み）の文面に合わせて埋めた
  - [x] 投稿用の版面（`build.sh --submission`・二重行送り・1 インチ・右上の頁番号）・`submission/title-page.tex`・`BUILD.md`。ビルド 3 本ともエラー・未定義・overfull 0
  - [x] outline 第 6 節を消した（対応は `paper-write/citation-map.md` にある）
  - [x] 公開の repo を手元で組む（`public-repo/assemble.sh`・判断 14）。写し 507 ファイル＋凍結の原本。`tools/verify.sh` が exit 0（キット・SHA-256 の鎖 252 件と事前登録の照合・陽性対照・補足の表 3 つと classify-out の作り直しがバイト単位で一致・漏れの検査 0 件・陽性対照。Windows では記号のリンクの対照だけ skip）
  - [x] Zenodo の下書き 25239061 で DOI 10.5281/zenodo.25239061 を予約 → 原稿の Availability・Code availability・Open Practices の空欄を埋めた（ビルド 0/0/0）
  - [x] Open Practices Statement と公開物の中身を照らした（事前登録・コードとハッシュ・複製の集計・セルの表・得られる得の計算・取り置きは出さない、がそろう）
  - [x] 補足 S1 の検索の全記録: `docs/search-record.md` を公開物に入れ S1 を埋めた（判断 16）
  - [x] 投稿の前の引き直し: arXiv・Google Scholar は 12-16、OpenAlex の Q3〜Q8・Q15〜Q19 は 12-19 に済み（新しい先行 0 件・判断 16）
  - [ ] references.bib の Miura2026seq を論文 3 の新しい版（年明け）に替える
  - [x] レビュー（code-reviewer・security-checker・Codex 2 巡）→ 直し（判断 15）。組み直した写しで verify.sh が両方の形で exit 0
  - [ ] 公開（GitHub の repo を作って push は研究者が `!` で・Zenodo の publish は都度確かめる）は投稿の直前
