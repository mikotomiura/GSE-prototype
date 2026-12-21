# 査読（BRM・書字研究の利用者・実務家）round 3・対象 commit f2abb0bf

## 1. 接地
- G1 Conijn et al. (2019) p.2362: "participants paused 36 ms longer between words in the email writing task, compared to the copy task, and 208 ms longer between words in the academic summary task" / "the mean key press time was 5 ms lower"。抄録: "keystroke features are sensitive to small differences in the writing tasks at hand."
- G2 Conijn et al. (2019): "caution should be taken when generalizing the effect of these features across tasks, because these features might differ merely as a result of the task, rather than as a result of the variable of interest"
- G3 Conijn et al. (2019): "Next to these theoretical implications, the findings of the current study have implications for educational practice." / "Educators and instructional designers could use these insights to identify differences in cognitive demands"
- G4 Monaco (2018): "nontrivial information gains can be achieved even in the presence of substantial measurement error" / "the information gained by different temporal features strongly correlates to typing speed and style."
- G5 Crotti et al. (2026): "Given the small sample (two participants), results are only illustrative." / "Thus, it achieved 98,4% precision and 99,6% recall." / "precision and recall of 100% and 95,6%"
- G6 Crotti et al. (2026): "they force the user to type into constrained interfaces ... Such loggers are rarely deemed unobtrusive, which is why researchers have largely abandoned them."

## 2. 評価表
- a 3: 新しく立てた論 "bounds" は根拠より強い（本文自身が "better agreement requires other rules"）。他は値と範囲で書かれている。
- b 4: 事前登録・予測による切り分け・凍結・逸脱の開示は堅い。新しい穴は見つからない。
- c 3: 要旨と結論の主な数字は区間の両端（0.000–1.000 が 8 回）で情報を運ばない。テキスト単位の ICC・Windows の abandon の κ が本文から消えた。示唆に道具の選び方が無い。
- d 4: 84 → 39 頁、論の順に組み直したのは大きな改善。残る重さは要旨の値の羅列と特徴集合の識別子。
- e 4: 要旨 244 語・本文は比べの範囲内・Declarations・OPS・DOI・頁番号。"Figures 2 to 5" が古い。
- f 4: 先行の道具との違いは公平。Hylog の検証は "two participants" とだけ書き、相手の精度・再現率と比べない理由（補遺 S2）が本文に無い。

## 3. 引き継ぎの判定
| # | 判定 | 理由 |
|---|---|---|
| 1 | 一部 | discussion.tex:15 "Its rows followed those rules closely" が値も S12 も添えない評価の語 |
| 3 | 解消 | |
| 4 | 解消 | 段階は method.tex:131–135、きっかけは OPS。方法の節にきっかけを 1 句足すとなおよい |
| 5 | 一部 | 断りは method.tex:119–121 へ。results-agreement.tex:57 の最初のプールした値に断りが無い |
| 6 | 解消 | discussion.tex:45–46。比べの読み方が無い（M3） |
| 7 | 縮めて本文から消えた | 観測された向きが本文から消えた。Windows の abandon の κ 0.431–0.629 を本文で読まない |
| 8 | 縮めて本文から消えた | 問題の文は消えたが ICC の値も本文から消えた（M3） |
| 14 | 解消 | |
| 15 | 解消（補遺へ） | full-logger.tex:161 |
| 16 | 解消 | conclusions.tex:47–48 |
| 17 | 解消 | |
| 20 | 未解消 | 要旨はプールした値も K=10 の正答率も伝えない（M1） |
| 28 | 解消 | |
| 29 | 解消 | |
| 30 | 解消（補遺の表） | |
| 34 | 縮めて本文から消えた（問題も消えた） | 本文は最大値を出さない |
| 36–38 | 一部 | "not a criterion of privacy" は逐語 2 回（recoverability.tex:33・conclusions.tex:51）と言い換え 1 回（discussion.tex:59） |

## 4. 指摘
### [major] M1 要旨と結論の主な数字が、読者に何も伝えない
- main.tex:110–126「Over all trials recall spanned 0.000–1.000 and 0.000–1.000 and precision 0.000–1.000 and 0.000–1.000」。conclusions.tex:11–39 も同じ形。
- 典型の一致（プールした再現率 0.896・0.914・0.889）も漏れの強さ（K=10 で 0.90）も読めないのに、"Omitting text thus settles neither validity nor privacy" と結ぶ。privacy の側の根拠の数字が要旨に無い。"BRM readers want practical solutions."。OPS（declarations.tex:97–102）は §6.1 を越えた値の選び方の未登録と K=10・100 の正答率の事後の追加を既に開示しており、要旨にも足せる。
- 解消: 全試行の 0.000–1.000 の列を消し S13 の 1 句に。空いた語でプールした再現率と適合率（下限の断りつき）と no_time の K=10 の正答率。OPS の既存の文に 1 語足す。自信: 高

### [major] M2 中心の論 "bounds" が macOS の結果を越える
- introduction.tex:23–24・discussion.tex:8–9・見出し discussion.tex:13。
- macOS で示したのは不一致がこのロガーの規則にあること（層の外で予測と logger 1.000、参照との一致 0.960・0.973）で、上限ではない。discussion.tex:19 "better agreement requires other rules" と両立しない。Windows は弁護しやすいが、アプリしだいの経路は外してある。AI declaration（declarations.tex:69–70）と OPS の開示は誠実だが、根拠との一致が要る。G2。
- 解消: "bounds" を "defines" に。例「on macOS nothing reports the conversion, so what is logged is defined by inference rules, and agreement is a property of those rules; on Windows what is reported is a window rather than a composition」。見出しも合わせる。自信: 高

### [major] M3 利用者が使う値と読み方が本文から消えた
- results-agreement.tex:147–148 は ICC を補遺の表に送るだけ（Windows の平均変換時間で 0.361–0.503、macOS で 0.683–0.874〔values.tex:1221–1227 ほか〕）。abandon は results-agreement.tex:127–129 で "upper bounds" と言うだけで κ 0.431–0.629 を読まない。discussion.tex:42–48 は Conijn の 36 ms・5 ms と並べるが何が言えるかを書かない。
- 打鍵の行の間隔の誤差は ±1 ms（ソフトウェアの経路）で、Conijn の差を分解できる。いちばん使える結果なのに読まれていない。G1・G3。
- 解消（移す）: 図 3 を補遺へ。表 4 にテキスト単位の平均変換時間の bias と ICC の 2 列（または補遺の表の行を本文へ）。比べの文を「key-row intervals resolve differences of the size reported by Conijn on the software path (USB sampling not exercised); session durations do not」に。Windows の abandon の κ を 1 句。自信: 中

### [major] M4 示唆 3 つが道具の選び方に答えず、(c) は実行できない
- discussion.tex:57–59 (c)。
- (1) いつ Inputlog・Hylog・Translog-II の代わりに使うかが無い。(2) (c) の攻撃は候補と生成器が既知の前提で、自然な書字では候補が無い。自分のログで攻撃を走らせる方法も無い。(3) "treated as identifying" は条件つきの結果を一般化している（G4）。補遺 S11 の版「used as registered … no log is described here as safe to publish」の方が忠実。
- 解消: (c) を補遺の版に戻す。冒頭に道具の選び方を 1 文（「文字列を保存できない研究で打鍵の間隔と変換の要約が要るなら使える。変換の中身・語の境界・アプリごとの区別が要るなら文字列を記録する道具を使う」）と表 S-measures の参照。自信: 中

### [minor] m1 Hylog の数値と比べない理由が本文に無い（related.tex:14–16）。補遺 full-related.tex:35–36 の 1 文を本文へ。自信: 高
### [minor] m2 "near chance" を平易な語のように使う（discussion.tex:30–31）。0.168 は偶然 0.1 の約 1.7 倍。「below the registered margin of 2/K (0.168 against a chance level of 0.1)」に。自信: 高
### [minor] m3 図の番号が古い（declarations.tex:39・53 "Figures 2 to 5"）。自信: 高
### [minor] m4 Windows の idle の CPU（5.56、最大 20.21）を読んでいない（cost.tex:11–14）。原因が不明なら "cause not examined"。自信: 中
### [minor] m5 プールした値の断りが最初に出る所に無い（results-agreement.tex:57）。参照を 1 つ。自信: 中
### [nit] n1 table-cost の "not to be quoted (section 6.10)" に "of the registration"。
### [nit] n2 (a) "Conversion measures are not compared across systems" を "should not be compared" に。
### [nit] n3 "not a criterion of privacy" の 2 回目以降を消す。

## 5. 総合の推奨: major（新しい解析もデータも要らない）
- 構成と簡潔さは大きく良くなり、round 2 の指摘の多くは解消か補遺へ正しく移った。
- ただし "bounds" が macOS の結果を越え、要旨の数字が使える情報を運ばない。
- 利用者が使う値（テキスト単位の ICC・Windows の abandon・打鍵の行の間隔の精度の意味）が本文から抜けた。文の書き直しと移しで直せる。

## 6. 読めなかった範囲・注入の疑い
読んでいない: 補遺の大半（full-related と full-recommendations は全文、full-logger は grep）・補遺の図表・references.bib・components・本文の図の tex・BUILD.md・outline.md と README は grep・experiment と kit の公開物・values.tex は必要な鍵だけ・接地の 3 本は部分。注入の疑い: 無し。
