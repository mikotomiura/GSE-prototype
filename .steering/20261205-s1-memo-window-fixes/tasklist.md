# タスクリスト

## 1. テストを先に
- [x] 焦点を戻すかの判断（純粋な関数）のテスト
- [x] 出す前・出した後の順と隠す前の順を本文で縛る検査（変異つき）
- [x] Tab を食べる・blur を遅らせる・戻しで blur を捨てる、を本文で縛る検査（変異つき）

## 2. 直す
- [x] 不具合 1: 出すたびに affinity をかけ直して読み返す・出した後にも読み返す（Windows）／共有外しも同じ（macOS）
- [x] 不具合 2: 出す前の前面の窓を覚え、隠す前に戻す（Windows）
- [x] 不具合 3: Tab を食べる
- [x] blur を遅らせて戻しを先に通す（両 OS）

## 3. macOS
- [x] 同じ穴があるかを読んだ（判断 4・読んだだけ）
- [ ] 開発版で確かめる → ディスクの空きが 2.4 GiB（下限 8 GiB）のため行っていない。空きができたら行う

## 4. 仕上げ
- [x] cargo test（lib 1546）・clippy `-D warnings`・fmt・tsc（macOS）
- [x] /cross-review 2 巡（Codex を加える・判断 5・6）と security-checker
- [x] G-GEAR への引き継ぎを書き直した（`.steering/_handoff/next-session-ggear-s1-memo-windows-check.md`）
- [ ] push（研究者に確かめてから・PR は作らない）→ CI の windows のジョブでコンパイルとテスト
- [ ] G-GEAR の実機で確かめ直す
