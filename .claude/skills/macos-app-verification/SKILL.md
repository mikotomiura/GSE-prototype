---
name: macos-app-verification
description: >
  macOS で GSE のアプリ（gse-next）の画面と操作を、実物を動かして確かめるときに必ず読む。
  次のときに起動する:
  - overlay（問いのカード・鏡の課題のカード・右の縁のタブ）や手跡の背景の層・下の縁の帯を確かめるとき
  - 開発版を本人の gse-next と並べて起動するとき
  - 合成のクリックやキー（CGEvent・System Events の keystroke）で操作しようとするとき
  - 画面を撮って見た目を確かめようとするとき
  - AX で窓や中身を読もうとするとき・「研究者に見てもらう」と考えたとき（その前に、ここの手順で自分で見る）
---

# macOS でアプリの画面と操作を確かめる

研究者の Mac には本人の gse-next（段 1・O1 の記録中）が常に動いている。開発版はそれと並べて動かし、本人の記録と本人の操作に何も残さないことを最優先にする。

## 1. 開発版を並べて起動する

0. 確かめる機能が入った枝のチェックアウトでビルドする。段 1 の右の縁のタブ・鏡は、2026-12-03 の時点で `feature/s1-v050` にだけある（main には無い）。`git grep -l s1_tab src-tauri/src` などで、確かめる機能がその枝にあることを先に見る。
1. identifier を変えてビルドする:
   `CARGO_TARGET_DIR=$HOME/.cache/gse-target npx tauri build --debug --bundles app --config '{"identifier":"com.johnd.gse-next.<用途>"}'`
   （本人の版の二重起動防止のソケットに当たらない）
2. bundle を scratchpad の置き場へ写し、実行ファイルの名前を変える（同じ名前のプロセスでの AX の取り違えを防ぐ・2026-10-30 に O1 を約 43 分止めた）:
   ```
   cp -R ~/.cache/gse-target/debug/bundle/macos/gse-next.app $X/gse-dev.app
   mv $X/gse-dev.app/Contents/MacOS/gse-next $X/gse-dev.app/Contents/MacOS/gse-dev
   /usr/libexec/PlistBuddy -c "Set CFBundleExecutable gse-dev" -c "Set CFBundleName gse-dev" $X/gse-dev.app/Contents/Info.plist
   codesign --force --deep -s - $X/gse-dev.app
   ```
3. 置き場 `$X` に、配布フォルダと同じ印を置く。写し元は本人の配布フォルダ `~/Desktop/S1_実施用_macOS/`（中身を書き直さず `cp` で写す・元は変えない）: `o1.mode`（空）・`s1.mode`（`audience=self`）・`handmark_seed.txt`・`handmark_assignment.json` と `.sha256`。`g1-submit.json`（送信先）と `o1.autostart` は置かない。
   - 割付の表は「2 日ずつの組で片方があり・片方がなし」でなければ `table_broken` になる。今日を「あり」にするなら今日の組だけ入れ替える。手跡に関わらない確かめ（タブ・問いのカードの焦点など）では表に触らない。
4. 一時の HOME（`$X/home`）に同意の印を置く。形はアプリが書くものと同じにする（`submission.rs` の `write_s1_probe_consent_at` など）:
   - `.gse/o1_consent_ack`: `{"acknowledged_at":<ms>}`
   - `.gse/s1_probe_consent`: `{"acknowledged_at":<ms>,"consent_version":"<V>"}`。`<V>` はビルドする枝の `submission.rs` の `S1_PROBE_CONSENT_VERSION`（枝ごとに違う。2026-12-03 で `feature/s1-v050` は `s1-self-trial-1`、main は `s1-n3-1`）。
   - 過去の記録が要る機能（鏡の課題の再生の元など）は、合成の記録を `home/Documents/GSE-sessions/` に置く。
5. 起動: `cd $X && HOME=$X/home GSE_S1_MODE=1 GSE_DEBUG=1 <確かめ用の env> nohup $X/gse-dev.app/Contents/MacOS/gse-dev > $X/stdout.log 2>&1 &`
6. 開発版の pid は実行ファイルのパスで取る: `P=$(pgrep -f "$X/gse-dev.app/Contents/MacOS/gse-dev")`（`pgrep -x gse-next` は本人の版を拾う）。
7. 起動の後に確かめる: `launchctl print gui/$(id -u)/com.johnd.gse-next.o1 | grep "program ="` が本人の版のままか（開発版は自動起動の plist を一時の HOME にだけ書く）。アプリのログは `$X/home/Documents/GSE-sessions/gse-app.log`。

## 2. 窓を見る（AX は pid で読むだけ）

- overlay の窓（NSPanel に作り替えた窓）も、AX で pid を指定すれば読める（2026-12-03 に開発版と本人のリリース版で確かめた）。窓は `AXWindow/AXSystemDialog`（題名「GSE」がタブ、「GSE Overlay」が問いのカード）、その下の `AXWebArea` にカードのボタンや文が出る。
  - 最初に読んだ直後は、WebView の下の子が -25212（値なし）で空のことがある。もう一度読むと出る。
  - System Events や JXA で名前で引かない。同じ名前の本人の版と取り違える（2026-12-02 に「読めない」と誤って結論した一因と見られる）。`AXUIElementCreateApplication(pid)` を使う。
  - AX は読むためだけに使う。押すのは §4 の CGEvent（AX の押下は使わない）。
- 窓の有無と位置は CGWindowList を pid で読む（scratchpad に小さな Swift の道具を作る）:
  ```swift
  let list = CGWindowListCopyWindowInfo([.optionAll], kCGNullWindowID) as! [[String: Any]]
  for w in list where (w[kCGWindowOwnerPID as String] as? Int32) == pid { /* name・layer・onscreen・bounds を出す */ }
  ```
  bounds は左上原点のポイント座標で、CGEvent の座標と同じ向き（そのまま押せる）。overlay が閉じているときは bounds が `-10000 -10000 1 1` になる。押す前に毎回、画面上の座標にあることを確かめる。
- 窓の題名はほとんど「GSE」なので、題名では見分けない。問いのカードは「GSE Overlay」。右の縁のタブは画面の右端に沿った 10×44 pt の窓（休みのとき・`s1_tab.rs` の `geometry`）で、大きさと位置で選ぶ。タブが出るのは、段 1・問いへの同意あり・一時停止していないとき（`s1_tab.rs` の `TabInput::shown`）。一時の HOME の同意の印が正しければ起動の数秒後に出る。見つからなければ押さずに止める（座標を推測しない）。

## 3. 見た目を撮る

- overlay・手跡の背景の層・帯・右の縁のタブは `set_content_protected` で画面の取り込みから外れていて、撮っても写らない。
- 確かめのときだけ外す: コミットしない一時の変更（例: `GSE_TMP_ALLOW_CAPTURE=1` のときだけ `set_content_protected(true)` を呼ばない・読み返しの門も外す）を入れてビルドし、ビルドしたらすぐソースを元に戻す（`git diff` が空であることを確かめる）。
- 撮影は `osascript -e 'tell application "System Events" to key code 20 using {command down, shift down}'`（`~/Desktop` に数秒後に保存される）。`screencapture` は権限が無く使えない。
- 研究者の画面全体が写るので、必要な所だけ切り出して読み（`sips -c <高さ> <幅> --cropOffset <y> <x>`・Retina は座標の 2 倍）、元の画像はすぐ消す。
- 動きは静止画を 2 枚（例: 打つ前と打った数秒後）並べて比べる。手跡の面は窓の長さの分だけ遅れて動く。

## 4. 押す・打つ

- 押すのは座標の CGEvent（`mouseMoved`→`leftMouseDown`→`leftMouseUp` を `.cghidEventTap` へ）。AX の押下は使わない。
- 「書いていたアプリ」の代役は Finder にする。押すだけで打たないときも、押す前に `tell application "Finder" to activate` で前面を Finder にし、前面の pid が Finder であることを確かめてから押す（押した後の比べの基準になる）。
- フォーカスを奪わないかは、押す前と後の前面のアプリを `lsappinfo info "$(lsappinfo front)" | grep -o "pid = [0-9]*"` で比べる（目の確かめで決めない）。
- 合成のキーは、焦点の行き先を確かめられないまま打つと別の場所に入る（2026-12-03 に VS Code の別のセッションの入力欄と Finder に入った）。打つ前に:
  1. `tell application "Finder" to activate` で前面を Finder にし、前面の pid が Finder であることを確かめる（外れても Finder の頭文字選択で済む）。押した後にもう一度確かめ、違えば打たない。
  2. `key code 102`（英数）で日本語入力を切る。
  3. 1 文字ずつ `delay 0.15` で打つ（まとめて流し込むと滞留の時刻が意味を持たない）。
- 合成のキーは本人の gse-next のフックにも届く。打つ前に本人の記録を止めてもらう（一時停止を頼んでも終了されることがある。本人の記録の `recording_pause` 行とアプリのログで実際の状態を確かめる・記録は 8〜12 秒遅れて書かれる）。

## 5. 片付け

1. 開発版を pid で止める。名前を機械的に確かめてから止める: `[ "$(basename "$(ps -o comm= -p $P)")" = gse-dev ] && kill $P`。
2. デスクトップに撮影が残っていないかを先に見て（確かめの前に `ls ~/Desktop` を控えておき差を見る）、それから置き場（一時の HOME・合成の記録・撮影の切り出し）を消す。
3. 本人の gse-next が止まっていれば `open` で起動し直し、アプリのログに `CGEventTap installed` が出たことと、新しい記録が始まったことを確かめる。
4. 確かめの手順と結果を `.steering/` の tasklist に書く。

## 関連

- `browser-verification`（Chrome で HTML・GAS を確かめるとき）
- memory: `macos-app-visual-check-workflow`（IME の駆動・入力ソースの切り替え）・`jxa-same-name-process-ax-crosstalk`・`nspanel-click-activates-app`
