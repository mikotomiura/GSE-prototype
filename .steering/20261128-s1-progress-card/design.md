# 設計

## 記録の形

新しい行種 `progress_label`（答えたときだけ書く）。

```json
{"type":"progress_label","t":<答えた時刻>,"probe_id":"…","progress":"not_progressed|slightly|progressed|away_from_task","latency_ms":…,"recall_window_start_ms":…,"recall_window_end_ms":…}
```

- 別の行種にする理由は ADR-031 と同じ。capabilities は行種の粒度で計器の有無を宣言するので、`realtime_label` や `activity_label` の値として足すと「古いビルド」と「答えなかった」を分けられない。
- 時刻キーは `t`、区間指定削除は窓 ∪ `t` で拾う（`activity_label` と同じ・ADR-031 D6）。
- カードの答えた／閉じたは、今までどおり `realtime_label` で示す。答えたときは `answered=true`・`q1_friction`・`q2_progress` は null（main の `realtime_label_s1_answered` と同じ行の形）。gse-replay の段 1 の読み（回答・終了の数え）は `realtime_label` の answered と skip_reason だけを見ているので崩れない。
- 閉じた・思い出せない・層化の差し替えは、前の版と同じ経路（`record_probe_skip`・`emit_s1_superseded`）で、`realtime_label` の skip と `activity_label` の未回答（cannot_answer）の 2 行を書く（判断 3）。答えたときは `activity_label` を書かない。新しい記録の `activity_label` は未回答だけなので、答えの有無と中身は `realtime_label` と `progress_label` で読む。
- `gse-replay --calibration` はこの枝では、答えたのに q が null の行を壊れた行として数える（main は分けて数える形に直してある）。段 1 の記録に `--calibration` は使わない（段 1 の解析は s1_replay と事前登録の script）。
- 書く門は `activity_label` と同じ同意の門（`o1::activity_label_allowed` の戻り値の参照を要求する）。

## カード

- 見出し「作業は進みましたか」、添え「カードが出る前の30秒について」。
- 押し場所: 進まなかった・少し・進んだ（一本の軸に並べる）・作業から離れていた（離して置く）。小さく「思い出せない」「閉じる」。
- 1 回押せば送って閉じる。送るボタンは無い。
- 説明（初回）: 「作業から離れていた」＝この作業から離れていた（離席・会話を含む）。PC の外で作業していたときは進みで答える（判断 24）。

## 本人の版（段 1）

- 枝 `fix/s1-self-progress-card`（`fix/s1-self-canvas-hotfix` = v0.1.45 から）。v0.1.46・prerelease・main に入れない。
- 同意の版 `s1-self-trial-1` は変えない。
- schema の差分は main と同じ追加だけ（行種 1 つと値の型 1 つ）。

## main の版（3 名）

- 同じ行種・同じ値。カードに ADR-057 の答えのキー（修飾＋1〜4）。
- 同意の版を上げる（`s1-n3-2`）。同意文書の §3 のカードの説明を直す。
- ADR-058 で ADR-055・ADR-057 のカードの部分を置き換える（本文は変えない）。
- gse-replay の段 1 の終了の数え（詰まりの件数）を「進まなかった」で数える形に直すかは、事前登録の書き換えと合わせて決める。

## テスト

- logger: `progress_label` の行の形（値・窓・`t`）と、同意の門の外で組めないこと。
- redaction: 窓だけ・`t` だけ重なる削除で消える。
- replay: `progress_label` を含む記録で止まらない。
- schema: `emit_schema` と `current.json` の一致。gse-dataset の写しとの突き合わせは main で。
- 画面: shim のハーネス（`scripts/tests/s1-probe-card-view.html` 相当）で目で見る。
