# 設計: 段 1 の右の縁のしおりのタブ（macOS）と、しおりの全日化

## 全体

```
s1 の駆動スレッド (1Hz)          トレイ / タブの押下
   │ consent・paused                 │
   ├─ shiori_set_context(available=consent)   ← しおりの全日の口（手跡のスレッドから外す）
   │                                  ▼
   │                         shiori_press(app, shown, by)   by = Person(トレイ) | Tab
   ▼                                  │
s1_tab_sync(app)  ◀───────────────────┘  （誘いの開閉・しおりの切り替え・tick の後）
   │  S1TabInput { shown, bookmarked, invite_open } → s1_tab::TabView（純粋）
   │  変わったときだけ
   ├─ emit_to("s1-tab", "s1-tab-state", TabView)      → React（S1Tab.tsx）が形を描く
   ├─ s1_tab_window::apply(view)  (macOS)              → 窓の大きさ・位置を動かす（伸び縮み）
   └─ 提示の記録（伸びが終わったら s1_tab の on:false 行）

s1_tab_window の見張り (250ms・macOS)
   └─ 窓が伸びた大きさになっていて見えているか → s1_tab::Presence::sample → s1_tab の on:true 行・見えていた ms
```

## OS に依らない部分

### `src-tauri/src/s1_tab.rs`（純粋・Tauri も OS API も持たない）

- `TabInput { shown, bookmarked, invite_open }` → `TabView { visible, bookmarked, extended }`
  - `visible = shown`（段 1・同意あり・一時停止していない・判断 3）
  - `extended = visible && invite_open && !bookmarked`（挟んでいる間は垂れた形が優先。誘いは開いた時に挟んでいれば `already_bookmarked` で閉じる）
  - React へ送る値は 3 つの真偽値だけ（量・時刻・腕を送らない・PC-10/ADR-025 D1）。
- `Presence`（提示の記録・PC-12・判断 2）
  - `sample(now, applied_extended, seen)`: 窓が伸びた大きさになった最初の見張りの刻みで `on:true` 行（`seen` はその刻みの読み）。以後、見えていた刻みの間隔を `seen_ms` に足す。
  - `end(now, seen)`: 伸びが終わった（`extended` が偽になった・一時停止・終了）ときに、`on:true` を書いていれば `on:false` 行（`shown_ms` = 伸びていた長さ・`seen_ms`）。
  - `seen_ms` は 1 回の刻みあたり最大 `SAMPLE_CAP_MS`（1 000）で頭打ち（見張りが止まった間を見えていたと数えない）。
- 行: `{"type":"s1_tab","t","on","seen","shown_ms","seen_ms"}`（on:true は shown_ms=seen_ms=0）。

### しおり

- `ShioriBy::Tab`（`"tab"`）を足す（判断 1）。`Shiori::press(shown, t, by)` に入口を渡す。トレイは `Person` のまま。
- しおりの全日の口: `shiori_set_context(available)` を **段 1 の駆動スレッドから** `available = 同意あり` で毎秒呼ぶ。手跡の駆動スレッドの `in_late_period` からの呼び出しを外す（D5）。段 1 でない走行では駆動スレッドが無いので使えないまま。Windows も同じ口を通る（ADR-059 決めずに残すもの 2 を閉じる）。
- 押す経路: `shiori_press(app, shown, by)`（今の `shiori_press_from_tray` を一般化。ロックの順 `HANDMARK_DRIVER` → `SHIORI` は変えない）。タブは Tauri コマンド `s1_tab_press { bookmarked }`（窓が描いていた形）を呼び、Rust が `Insert`/`Return` に読み替える。状態と違えば何もしない（古い表示の押下）。段 1・同意・一時停止をコマンドの側でも見る。
- 押した後に `s1_tab_sync`。

### 信号

- タブの窓へは `emit_to("s1-tab", "s1-tab-state", TabView)` だけ。窓は起動時に `get_s1_tab_state` で今の値を読む（emit の取りこぼし対策）。
- `s1_invite_state` は残す（Windows のタスクも使える）。

## macOS の窓の層 `src-tauri/src/s1_tab_window.rs`

- label `s1-tab`。`setup()` で隠したまま作る。`accept_first_mouse(true)`・透明・枠なし・`focused(false)`・`background_throttling(Disabled)`。
- NSPanel（`convert_overlay_to_panel`・Floating・NonActivating・`becomesKeyOnlyIfNeeded`）。振る舞い: 全 Space・Stationary・IgnoresCycle・全画面の補助。
- **クリックを受ける**（`ignoresMouseEvents = NO`）。窓 = タブの大きさだけ（透明な余白を作らない・memory `macos-overlay-clickthrough-bug`）。押した後に `resign_key_window`（フォーカスを奪わない）。
- 共有から外す: `set_content_protected(true)` → `sharingType` を読み返し `None` でなければ出さない（fail-closed・`handmark_stage.rs` と同じ）。ScreenCaptureKit で効くかは研究者と画面共有・QuickTime で確かめる。
- 置き場: 主画面の `visibleFrame` の右端（Dock が右でも重ならない）・縦は `visibleFrame` の中ほど。
- 形ごとの窓の大きさ（点・**仮の値**・研究者に画面で見てもらって決める）:

| 形 | 出ている幅 | 高さ | 色 |
|---|---|---|---|
| 普段 | 10 | 44 | 淡い灰青 `#8c97a8`（不透明度 0.85） |
| 誘い（伸びた） | 22 | 44 | 同じ色 |
| 挟んでいる（垂れた） | 12 | 76（下へ垂れる・下端に V の切れ込み） | 臙脂 `#a6403a` |

- 伸びる速さ（仮）: 伸びるのは 1.6 秒、戻るのは 1.0 秒。窓の枠を 40ms ごとに段で動かす（ease-in-out）。形の切り替え（挟む・戻す）は 0.25 秒。
- 縦の位置は形によらず上端をそろえる（垂れるのは下へ）。
- 見張り（250ms・開いている間だけ）: `occlusionState` とセッション（ロック・前に出ているか）・主画面の眠りを読む（`handmark_edge_strip.rs` の `strip_seen` と同じ読み方。他のアプリの窓の一覧は読まない）。窓が伸びた大きさに達しているかと合わせて `Presence::sample`。
- 作れなかった・出せなかった: 理由を 1 行だけ警告。タブが出ないとき `Presence` は on 行を書かない（「提示されなかった」は on 行が無いことで分かる）。

## React `src/components/S1Tab.tsx`

- 窓いっぱいに 1 つの `div`（SVG でしおりの形）。文字・数・`title`・`aria-label` を置かない（PC-8）。
- 押すと `invoke("s1_tab_press", { bookmarked })`。ホバーで少し濃く（強度を下げて静かにするのではない・形の切り替えは窓の大きさで行う）。
- `main.tsx` に `s1-tab` の分岐（背景を透明に）。capabilities は新しいファイル `s1-tab.json`（`core:event:allow-listen`・`allow-unlisten` だけ。アプリのコマンドは窓ごとに縛っていない＝他の補助の窓と同じ）。

## 記録の行種 `s1_tab`

- `logger.rs`（`LogEntry::S1Tab`・byte-equal のテスト）・`schema_dto.rs`・`schema/current.json`・`capabilities.rs`（段 1 かつ macOS のときだけ宣言・判断 4）・`redaction.rs`（区間 `t − shown_ms`〜`t`・`shown_ms` は誘いの窓の上限で頭打ち）・`bin/replay.rs`（読み飛ばし）・`s1_replay.rs`（読み飛ばし・照合の対象外）。
- `shiori.by` に `tab`: `schema_dto::ShioriByDto`・logger のテスト・redaction の変化なし。

## ADR-026 M11 の検査（`s1_tab_guard.rs`・cfg なしで両 OS で走る）

1. **文字・量を出さない**: `S1Tab.tsx` の JSX にテキストの子が無い（`>` と `<` の間に空白以外が無い）・`title=`・`aria-label`・`toFixed`・`toString`・`String(`・`Intl`・`Date` を含まない。`TabView` の直列化が 3 つの真偽値だけ。仕込んだ本文で赤になることを確かめる（3 状態: 正常は緑・文字を仕込むと赤・ファイルが無いと include_str で build が落ちる）。
2. **共有状態を読む API を呼ばない**: `s1_tab_window.rs`・`s1_tab.rs`・`S1Tab.tsx` に `SCShareableContent`・`SCStream`・`CGWindowListCopyWindowInfo`・`copy_window_info`・`CGDisplayIsCaptured`・`CGPreflightScreenCaptureAccess`・`CGRequestScreenCaptureAccess`・`getDisplayMedia`・`CGDisplayStream` が無い。仕込んで赤を確かめる。
3. **誘いの間タブが空でない**: `TabInput { shown: true, invite_open: true, .. }` は必ず `visible`。`extended` のときの窓の大きさが普段より大きい（幾何の関数のテスト）。`S1Tab.tsx` が `visible` で描く要素を持つ（静的）。

## テスト

- `s1_tab`: 形の表・提示の記録（on 行は伸びた後の最初の刻み・見えていた ms・頭打ち・伸びなかったら行なし・終わりで off 行）。
- `shiori`: `by` の 3 値・タブの押下も古い表示は何もしない。
- logger の byte-equal・schema の drift・capabilities・redaction の区間・replay の読み飛ばし。
- 画面: 研究者と（tasklist）。
