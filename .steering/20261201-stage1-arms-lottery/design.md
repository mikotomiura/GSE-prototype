# 設計: 段 1 の 3 つの腕のくじ

## くじ（`probe_arbiter.rs`）

- `Arm { Ask, Invite, None }`。`draw_arm(config, frame_seed, stratum, ts)` は
  `SplitMix64(frame_seed ^ ARM_SALT ^ ts·φ ^ 層の符号)` の一様数を、設定の確率の累積で切る。
  - 鍵は機会の時刻（無作為は候補の時刻・層化は引き金の押下の時刻）と層。tick の位相・それまでの経過に依らない。
    候補の列の乱数（`StdRng`）とは別の流れなので、くじを足しても候補の時刻は動かない。
  - 無作為化検定は `frame_seed` を引き直して調停器ごと再生する（ADR-060 D3）。
- 設定に `arms_enabled`・`arm_p_ask`・`arm_p_invite`・`arm_p_none`（既定 1/3 ずつ）・`invite_window_ms`（仮 180 000）を足す。
  `probe_frame` 行に書く。
- `ARBITER_VERSION = "s1-arbiter-2"`。`arms_enabled = false` は v1 と同じ振る舞い（再生は `s1-arbiter-1` の行をこれで読む）。
- 無作為: 連鎖を通ったら `record_fire`（腕によらない）→ くじ。`Ask` だけがカードを開き（`open = Random`）、
  層化のカードを差し替える。`Invite`・`None` は開いているカードを変えない。
- 層化も同じ（`record_fire` → くじ。`Ask` だけ `open = Strat`）。日の終わりの問いには当てない。
- 区切りか最中かの生の量（判断 2）: 機会の時刻より前の最後の押下からの経過 `since_press_ms`、
  最後のフォーカスの遷移からの経過 `since_focus_ms`（どちらも厳密に前・最後の再開・復帰・枠の起点より後だけ・無ければ null・`SINCE_CAP_MS` = 600 000 で頭打ち・判断 8）。
  調停器は観測の時刻だけを持つ（推定器を使わない）。
- 出力: `Action::FireProbe` に `arm: Option<ArmDraw>`（`arms_enabled` のときだけ `Some`）。

## 駆動役（`s1_driver.rs`）

- `FireProbe` で腕が `Ask` か無い → 今と同じカード（`probe_assignment`）。腕があれば `Effect::Arm`（`probe_arm` 行。`Ask` は同じ `probe_id`）。
- `Invite` → `Effect::Invite { on: true }`。誘いは調停器の時計（壁時計 − 2 秒）で開き、`invite_window_ms` で閉じる（判断 7）。閉じる契機と `by`:
  `window`（時間が来た）・`bookmark`（窓の中で挟んだ）・`already_bookmarked`（開く時に挟んでいた・長さ 0）・`pause`（一時停止の要求）・`quit`（終了の直前）・`revoke`（同意の取り消し・行は門で落ちる）・`replaced`（窓の中に次の機会の (a)・(b) が来た）。
- `Ask` は、開いている誘いを `replaced` で閉じてからカードを出す。
- 誘いの開閉は `s1_invite_state { open }` を emit する（タブへの信号の口・表示は次のタスク）。

## 記録

- `probe_arm`: `{"type":"probe_arm","t","scheduled_ts","stratum","arm","p_ask","p_invite","p_none","probe_id"(Ask だけ・他は null),"since_press_ms","since_focus_ms"}`
- `probe_invite`: `{"type":"probe_invite","t","on","scheduled_ts","by"}`（開くときの `by` は `arm`）
- 削除の区間: どちらも `scheduled_ts`〜`t`。`probe_arm` はさらに `scheduled_ts − max(since)` まで（経過が指す過去の押下・遷移の時刻を消す側に倒す・頭打ちで最大 10 分）。
- 介入の操作の区間: (a) のカードは `probe_arm.t`（出した壁時計）〜 同じ `probe_id` の `realtime_label.ts`（閉じた時刻）で既存の行から決まる。しおりのメモの区間は同意文書の改訂の後（判断 3）。
- capabilities の段 1 の行種・`KNOWN_LINE_TYPES`・`bin/replay.rs` の読み飛ばし・schema_dto・gse-dataset の schema。

## 再生（`s1_replay.rs`）

- `probe_frame` は `s1-arbiter-1`（腕の欄なし → `arms_enabled = false`）と `s1-arbiter-2` を読む。それ以外は拒む。
- `probe_arm` 行を読む。照合の結果の文字列は、腕のある発火を `fire:<arm>:<since_press>:<since_focus>` にする。
  記録の側は `probe_arm` があればそれを、無ければ `probe_assignment`（`fire`）を使う（同じ鍵の `probe_assignment` は二重に数えない）。
- 記録の `probe_arm` が `ask` なのに `probe_assignment` が無い・`probe_assignment` があるのに腕が `ask` でない、を数える（`arm_assignment_mismatch`）。

## テスト

- 調停器: くじの決定性と比率・腕によらない空け・(b)(c) でカードを開かない・腕を外すと v1 と同じ列・層化にも腕。
- 駆動役: 誘いの窓の開閉（時間・挟む・一時停止・終了）。
- logger の byte-equal・schema の drift・削除の区間・capabilities・再生（v1 と v2 の行の往復）。
