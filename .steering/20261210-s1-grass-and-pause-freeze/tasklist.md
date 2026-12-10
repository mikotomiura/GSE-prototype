# tasklist

- [x] ディスクを空ける（判断 2）
- [x] 草を消す（TS・コメント）
- [x] 一時停止の止め（Rust の Effect・イベント・lib.rs・背景と帯の TS）
- [x] テスト（駆動役・イベント名の一致）
- [x] ADR-061
- [x] cargo test / clippy / tsc / npm test（lib 1,655 passed・clippy -D warnings 緑・tsc 緑・test:handmark 71 passed）
- [x] /cross-review（Codex を加える・2 巡・判断 5・6）
- [x] 研究者に確かめて push（feature/s1-v050・1a486e66）・CI の check（Windows・macOS）と frontend-check 緑
- [x] 候補版の枝へ merge（3465608e）・版 0.1.57（2e6944b7）・注釈つきタグ v0.1.57。tag の release で build-macos が自前ランナーの空きの不足（7.1 GiB・この Mac の cargo の作業領域 3.3 GB が残っていた）で途中で止まり、Windows の資産だけで Latest になった → すぐプレリリースにし Latest を v0.1.52 に戻した。作業領域を消して落ちたジョブを回し直し、緑。release がやり直しでプレリリースのまま・Latest は v0.1.52 のまま
- [x] 中身: exe 12,002,816 B・SHA-256 57f38943…・dmg 11,131,436 B・SHA-256 40218272…。exe と app の実体: `s1-n3-2` 1・`s1-self-trial-1` 0・`s1-n3-1` 0・`handmark-freeze` あり。版 0.1.57・app の署名 OK
- [x] G-GEAR の確かめ直しの引き継ぎ（`release/s1-n3-2-rc` の `.steering/_handoff/next-session-ggear-s1-v0157-recheck.md`・737c63ba）
- [x] 研究者が実機で 3 つを確かめた（草が無い・一時停止の間の帯と背景・ended）・判断 7
