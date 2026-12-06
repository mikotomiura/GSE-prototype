# 判断

## 判断 1: main をマージする（cherry-pick しない）
- 決定: `feature/s1-v050` に origin/main をマージする（研究者 2026-12-06）
- 理由: 試しに当てた結果、マージの衝突は 27 ファイル。拾う方法でも、条件 4（c73d45ff）と条件 20（手跡の Windows 版）のために手跡の線を約 10 本持ってくることになり、残りの見分けも要る。マージなら取りこぼしが無く、凍結の後に main へ寄せるときの差も減る
- 却下案: 要るものだけ拾う／最小の 4 本だけ拾う（条件 4・20 を満たさない）

## 判断 2: 12-08 の本人の版は予定どおり v0.1.52
- 決定: 取り込んだ版を待たない（研究者 2026-12-06）
- 理由: 本人は macOS。ポインタ（Windows）とどけた回数（3 名の版）は本人の段に要らない。生存監視の直しは v0.1.49 から入っていないので、入れ替えで悪くはならない

## 判断 3: 答えのカードの経路は main の ADR-058 の実装を採る
- 決定: 答えのキー・カードのコマンド・`S1ProbeCard.tsx` は main の版（`answer_s1_probe`・`s1_answer_probe`・`s1_skip_probe`・`get_s1_answer_keys`）を採り、枝の本人の版の写し（`record_probe_progress`・`s1_record_progress`・`s1_record_skip`・`S1AnswerCard`）を外した。しおり・タブ・メモ・腕・鏡は枝のものを残した
- 理由: 同じ機能（手応えのカード）が両側に別の実装で入っていた。main の版は ADR-058（Accepted・3 名の版の正）の実装で、回答の遅れをカードを出した時刻から数える（ADR-058 D3）。押したままのキーの直し（a1e628c4）も main の版にだけある。枝の版は本人の版の判断 23 の写しで、遅れを画面から受け取る
- 行の形（`progress_label` と q が null の `realtime_label`）は両方で同じなので、本人の記録の読みは変わらない
- 枝だけにあったテスト 3 つ（時計の戻り・ハンドラが門の関数だけを呼ぶ・webview に global-shortcut を与えない）は main の関数名に合わせて残した
- 却下案: 枝の版を残して a1e628c4 だけ写す（ADR-058 D3 と食い違ったまま 3 名に配ることになる）

## 判断 4: 手跡の止まりの層（ADR-056）は連続の描き方にだけ重ね、机上の版を hm-desk-4 にする
- 決定: 駆動役は止まりの門に打鍵と一時停止を入れ続けるが、`Effect::Stopped` は連続の描き方（`LiveStage::Continuous`）でだけ出す。机上の道具は鏡の記録で止まりの層のコマを作らず、`render_queries` は鏡の記録を拒む（黙って短い列を返さない）
- 理由: 枝の本番の描き方は鏡（`LIVE_MODE`・b=2・窓 2 秒）。鏡の出力は窓ごとの b ビットの記号だけに縛る（ADR-060 D6・上限の証明の前提）。止まりの状態を足すとこの前提が崩れる。止まりの層は研究者用の設定のときだけ動き、参加者の版の既定では切ったまま
- `DESK_VERSION`: main（重なりを解く・11-17）と枝（鏡で描き直す・12-02）が別々の意味で `hm-desk-3` を名乗っていたので、両方を含む `hm-desk-4` にした
- 机上の重なり: main の `resolve_overlaps` を常に通し、枝の `--clip-overlaps` はその前に任意で通す

## 判断 5: 同意の版の定数は枝の値に戻す（マージが黙って main の値を入れた）
- 決定: `S1_PROBE_CONSENT_VERSION` を `s1-self-trial-1` に戻した
- 理由: 枝はこの行を変えていなかったので、git は衝突なしに main の `s1-n3-1` を入れた。本人の同意の印は `s1-self-trial-1` で、版が合わないと問いが黙って止まる（memory: s1-consent-mark-single-file）。3 名の候補版は候補版の枝で `s1-n3-2` に上げる
- 確かめ: main だけが変えて枝が触れていないファイルを一覧にし（o1.rs・submission.rs・手跡の Windows の部品・生存監視・ポインタ）、段 1 の識別の値はこの 1 つだけと確かめた。o1.rs は時計の関門（main の logger の直し）で、取り込む意図のもの

## 判断 6: gse-dataset との schema の parity は main へ寄せるときに合わせる
- 決定: 今は合わせない
- 理由: 合わない差は枝だけにある行種（`probe_arm`・`s1_tab`・`mirror_trial` など）で、マージの前の枝でも同じだった。gse-dataset の schema は main に合わせる（ルール）。`emit_schema` の出力は `current.json` と一致させた（マージで同じ定義が 2 つ入っていたのを直した）

## 判断 7: マージで二重に入った同じ定義を消した
- `ProgressFeel`（logger.rs・同じ文の enum と impl が 2 つ）、答えのキーの部品（lib.rs）、同じ名前のテスト（lib.rs・logger.rs）、`fire`（s1_driver.rs のテストの補助。main 側を `fire_card` に改名）
- 手跡の guard（main）が、タブの guard（枝）の禁止語の一覧にある `PrintWindow` を「呼んでいる」と読んだ。一覧の語を `concat!` で分けた（一覧の値は同じ）
- capabilities のファイルの数の検査（main は 3）を、枝の `s1-memo.json`・`s1-tab.json` を足した 5 にした
