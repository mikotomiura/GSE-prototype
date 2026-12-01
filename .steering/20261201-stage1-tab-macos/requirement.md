# 段 1 の右の縁のしおりのタブ（macOS）と、しおりの全日化

## 背景

ADR-060（Proposed）は段 1 を作り直し、機会ごとに (a) 問う・(b) 誘う・(c) 何もしない を 1/3 ずつくじで割り付けた（D2・前のタスク `.steering/20261201-stage1-arms-lottery/`）。
(b) 誘う は、今は記録（`probe_invite`）と信号（`s1_invite_state { open }`）しか無く、画面に何も出ない。
タブが無いまま 12-08 に本人の版を入れ替えると (b) は実質 (c) になり、誘いの比べのデータが取れない（D8）。

また、しおりは今は手跡の駆動スレッドが後期の日だけ使えるようにしている（ADR-059 D2）。
ADR-060 D5 は、しおりと 3 つの腕を前期から全日で使うと決めた。

## ゴール

1. macOS で、画面の右の縁の中ほどに、しおりのタブを常に置く（ADR-060 D4）。
   - 普段は少し出ている。押すと挟む（しおりの `on`）。挟んでいる間は垂れた形と色。押すと戻る。
   - 誘いが開いている間はゆっくり少し伸び、閉じれば静かに戻る。文字も数も出さない。
   - フォーカスを奪わない。窓はタブの大きさだけ（タブの外のクリックは後ろへ通る）。
   - 画面共有から外す（`sharingType = None`・読み返して fail-closed）。
2. しおりを、段 1 の問いの同意がある間は全日で使えるようにする（D5）。OS に依らない口にする。
3. タブを押す経路をしおりの `press` に繋ぐ。押した入口を `shiori.by = "tab"` で分ける（判断 1）。
4. 誘いでタブが実際に伸びたことを、新しい行 `s1_tab` で記録する（PC-12・判断 2）。
5. ADR-026 M11 の検査を、このコミットで入れる。

## スコープ

### 含むもの
- OS に依らない部分: タブの状態（純粋）・押す経路・しおりの全日の口・信号・記録（`s1_tab` 行・`shiori.by=tab`）・React の部品。
- macOS の窓の層（NSPanel・右の縁・伸び縮みの動き・見えているかの見張り）。
- 記録の行種を足すことに伴う logger・schema_dto・schema/current.json・capabilities・redaction・bin/replay.rs・s1_replay.rs。
- M11 の 3 つの検査（文字・量を出さない／共有状態を読む API を呼ばない／誘いの間タブが空でない）。

### 含まないもの
- Windows の窓（G-GEAR の別のタスク）。
- しおりのメモ欄（同意文書の改訂の後・ADR-060 決めずに残すもの 4）。
- 事前登録・同意文書の改訂・鏡・gse-dataset の schema の同期（判断 6 と同じく main へ移すとき）。
- 誘いの回数の上限（PC-6・ADR-060 決めずに残すもの 2）。

## 受け入れ条件

- [ ] `cargo test`（src-tauri）が緑。タブの状態・提示の記録・M11 の検査・しおりの by=tab・全日の口のテストを含む。
- [ ] `cargo clippy`・`tsc` が緑。`emit_schema` の出力が `schema/current.json` と一致。
- [ ] 開発版を動かし、タブが右の縁に出る・押すと挟む／戻す・誘いで伸びて戻る・タブの外のクリックが後ろへ通る・フォーカスを奪わない、を画面で見る（研究者と）。
- [ ] 画面共有（Meet か Zoom）と QuickTime の画面収録でタブが写らないかを研究者と確かめ、結果を記録する。
- [ ] 大きさ・伸びる量・速さの仮の値を design.md に書き、研究者に画面で見てもらう。
- [ ] `/cross-review`（Codex を含む）と security-checker。

## 関連ドキュメント

- ADR-060 D4・D5（`/Users/johnd/GSE-prototype-adr060/docs/adr/ADR-060-stage1-redo-arms-tab-mirror.md`）
- ADR-026 PC-1〜PC-12・M11、`docs/architecture/expression-channel.md` §7.5 A18〜A20
- ADR-059（しおり）
- `.steering/20261201-stage1-arms-lottery/`

## 運用メモ
- /reimagine 適用: No
- 理由: 決める設計は ADR-060 D4・D5 と研究者の 3 つの選択（判断 1〜3）で閉じている。窓の作りは既存の手跡の帯と overlay の NSPanel の作法を写す。
