# 次のセッション（G-GEAR・Windows）: 段 1 の右の縁のしおりのタブを Windows で作る（ADR-060 D4）

書いた日: 2026-12-01（Mac）。Mac で 3 つの腕のくじを実装し、枝 `feature/s1-arms` を push した。タブは Mac のタスク（`.steering/_handoff/next-session-gse-stage1-tab-macos.md`）で OS に依らない部分を先に作る。このタスクは、その上に Windows の窓の作りを足す。

## 入口の文

```
git fetch して、枝 feature/s1-tab の .steering/_handoff/next-session-gse-stage1-tab-windows.md を読んで、§1 から進めて。
```

## 0. 始める前の条件

- **Mac のタスクが `feature/s1-tab` を push してから始める。** `git fetch` して `origin/feature/s1-tab` が無ければ、まだ始めない（研究者に言う）。それまでに Mac の枝の上で Windows を先に書くと、同じファイル（`lib.rs`・`main.tsx`・部品）がぶつかる。
- Mac の作業記録 `.steering/<日付>-stage1-tab/`（Mac のタスクが作る）の design.md と decisions.md を先に読む。値（タブの大きさ・伸びる量）と、押す経路・しおりの全日の口・記録の形はそこで決まっている。

## 1. 何をするか

ADR-060 D4 の要点（ADR-060 は Mac にだけある枝 `docs/adr-060-stage1-redo` の文書なので、要点をここに写す）:

- 画面の右の縁の中ほどに、本のしおりのような細いタブを常に置く。両 OS・全日・前期も後期も同じ場所と形。
- 普段は少し出ていて、押すと挟める。誘い（腕 b）ではゆっくり少し伸び、窓が過ぎれば静かに戻る。文字も数も出さない。挟んでいる間は垂れた形と色になり、押すと戻る。トレイの項目は予備の入口。
- フォーカスを奪わない。タブの外のクリックは後ろへ通す。読める文字を置かない（ADR-026 PC-8）。画面共有から外す（Windows は `WDA_EXCLUDEFROMCAPTURE`）。「静かにする」を強度を下げることで実装しない（PC-3）。提示されていることを記録で確かめる（PC-12）。

Windows で足すもの:

1. **タブの窓の作り**: Mac の窓（NSPanel）に当たるものを Windows で作る。
   - 焦点を取らない・タスクバーに出さない・常に前面（`WS_EX_NOACTIVATE`・`WS_EX_TOOLWINDOW`・`WS_EX_TOPMOST` の類）。
   - ⚠️ **Windows の透明な WebView2 の窓は、`setIgnoreCursorEvents(true)` でもクリックを後ろへ通さない**（Tauri の既知の制約 #11461・#13070・#2090。memory `macos-overlay-clickthrough-bug` の続報で、Windows で背後のクリックを奪った）。窓をタブの大きさだけにし、伸びるときは窓ごと伸ばす。透明な余白を残さない。
   - 画面共有から外す: `SetWindowDisplayAffinity(hwnd, WDA_EXCLUDEFROMCAPTURE)`（`windows` crate のみ。`winapi` は禁止）。読み返し（`GetWindowDisplayAffinity`）で確かめ、失敗したら理由を 1 行警告して続ける（タブは従）か止めるかを、Mac の決め方に合わせる。unsafe はラッパーに閉じる（`rust-standards` Skill）。
   - 右の縁の位置: 主画面の作業領域（タスクバーを除く）の右端。DPI の倍率（論理と物理の座標）に気をつける。
2. **しおりが Windows で使えること**: 今は Windows にしおりの使える日の口が無い（手跡の駆動役が macOS だけ・ADR-059 の決めずに残すもの 2）。Mac のタスクが OS に依らない口を作るので、Windows でもそれが立つことを確かめる。
3. **提示の記録（PC-12）**: Mac で決めた形（伸びた・見えていたか）を Windows でも出す。見えているかの読み方は Windows では別（例: 窓が覆われているかは `DwmGetWindowAttribute` の `DWMWA_CLOAKED` や前面の窓の矩形で近似）。読めないときは「見えていない」側に倒す。

## 2. 確かめ

- `cargo test --workspace`・clippy・`emit_schema` の照合・golden の `--snapshot` を G-GEAR で回す。Windows だけのコードは Mac の手元の検査では 1 行もコンパイルされないので、ここで必ず通す（memory `windows-only-code-needs-ci`）。
- 実機で: タブが右の縁に出る・押すと挟む／戻る・誘いで伸びる（開発版の確かめ用の経路があれば使う）・タブの外のクリックが後ろのアプリに届く・フォーカスを奪わない・Teams か Zoom の画面共有と「Snipping Tool」の録画に写らない。スクリーンショットか録画を残し、研究者に見てもらう（memory `ui-changes-need-eyes`）。
- 完了時: `/cross-review`（Codex を含む。「diff の外を読むな・見る箇所」を明記）と security-checker。

## 3. 守ること

- G-GEAR で本人の段 1 の版や O1 を動かしているなら止めない。開発版を動かす前に、動いている GSE のプロセスを確かめる。
- 段 1 の同意を本人のアカウントで押さない。`S1_PROBE_CONSENT_VERSION` を変えない。
- NDJSON の生ログ・打鍵の内容を外部 LLM に送らない。
- push は研究者に確かめる（G-GEAR の push は研究者の既定の指示に従う）。PR は作らない。
- 修正の判断に迷ったら、Mac の文脈側（研究者）に返す。G-GEAR では Windows の窓の作りと確かめに専念する（memory `windows-agent-collection-only` と `feedback-ggear-tasks-stay-on-ggear`）。
- 決めてほしいことは、推奨と理由を付けて AskUserQuestion で、日本語で聞く。

## 4. 終わったら

- 作業記録は Mac と同じ `.steering/<日付>-stage1-tab/` に Windows の節を足すか、`.steering/<日付>-stage1-tab-windows/` を作る（Mac の記録とぶつけない）。
- 確かめの結果（写らなかった共有アプリ・クリックが通ったか・値）を記録の枝に push し、Mac で読めるようにする。
