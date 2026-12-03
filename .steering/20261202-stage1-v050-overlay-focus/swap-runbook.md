# 本人の版の入れ替えの手順（v0.1.49 → v0.1.51・12-08 の後）

2026-12-03 に v0.1.51 へ読み替えた（引き継ぎ `next-session-gse-s1-v051-push-and-tag.md` §2-4。研究者の決定・2026-12-02 は「鏡と Windows の問いのカードの焦点の直しを一緒に 0.1.51 で出す」）。v0.1.50 の版で入れ替えるなら、下の 0.1.51 を 0.1.50 に読み替える。v0.1.51 は v0.1.50 の上に、鏡（ADR-060 D6）と Windows のカードの焦点の直しと、回収で閉じた記録の読み手・調停器の時計の飛びの直し（判断 21〜23）を足した版。

v0.1.49 の入れ替え（`.steering/20261130-s1-shiori/tasklist.md`・2026-11-30 22:40）と同じ型。凍結の前なので、入れ替えは日時の記録だけで逸脱にならない（ADR-060 D8）。

## 入れ替えの前（Mac で・本人の版に触らない）

1. 版 0.1.51 のコミット（`Cargo.toml`・`tauri.conf.json`・`Cargo.lock`）を `feature/s1-v050` に積む（18cccfc0）。
2. 研究者の確認の後に、タグ `v0.1.51` を push する（CI の release が dmg と Windows の zip を作る）。
3. release が緑なら、dmg を落として中身を確かめる:
   - `gse-next.app` の版が 0.1.51。
   - 実体に段 1 の文字列（`check-s1-release-readiness.sh` の [4]）。
   - 同意の版の印が `s1-self-trial-1` のまま（`S1_PROBE_CONSENT_VERSION` は v0.1.49 から変わっていない・2026-12-02 に `git diff v0.1.49`、2026-12-03 に `git diff v0.1.49 18cccfc0 -- src-tauri/src/submission.rs` で確かめた）。
4. `bash scripts/check-s1-release-readiness.sh --audience self --os-only macos --dist <入れ替えた後のフォルダを模したもの>` で、未達が次の 2 件だけ（2026-12-02 に確かめた）。
   - 模し方: 本人のフォルダの残す 9 つを写し、新しい `gse-next.app` を置き、`s1-release-tag.txt` を新しいタグにする（app だけを渡すと、印とファイルが無いと出る）。
   - 既知の 2 件: [2] のリリースタグと、[4] の `s1-release-tag.txt` が v0.1.44 でない。スクリプトが main の祖先のタグしかリリースと数えないためで、枝の版では構造的に通らない（研究者の選択で記録だけにする）。

## 入れ替え（12-08 の後・研究者が立ち会う）

1. 研究者がトレイから GSE を終了する（記録の終わりの行が書かれる）。
2. 前の版を退避する: `~/Desktop/S1_実施用_macOS/gse-next.app` を `~/GSE-app-backups/gse-next-v0.1.49-<日時>/` へ移す。
3. 残すファイル 9 つの SHA-256 を、入れ替えの前に控える。
   - 対象: `README_先に読む.txt`・`g1-submit.json`・`handmark_assignment.json`・`handmark_assignment.sha256`・`handmark_seed.txt`・`o1.autostart`・`o1.mode`・`s1.mode`・`初回セットアップ_mac.sh`
4. 新しい `gse-next.app` を置き、`s1-release-tag.txt` を `v0.1.51` にする。
5. 残すファイル 9 つの SHA-256 が、控えと一致することを確かめる。
6. 起動する（自動起動でもよい）。同意の画面が出ないこと（同意の印は `~/.gse/s1_probe_consent` のまま・版を上げていない）。
7. 研究者が画面で確かめる:
   - 右の縁のタブが出る。押すとしおりを挟む／戻す。
   - 問いのカードを押しても、書いていたアプリが前面のまま。
   - 鏡の課題は、日の終わりの問いが閉じた直後に 1 日 1 回出る（6 試行・「今日はやめる」で残りを飛ばせる）。入れ替えた日の終わりに、課題が出ること・欄に打っても書いていたアプリが前面のままであることを見る。
8. 入れ替えの日時を記録する（この作業記録と、ADR-060 の本人の段の記録）。

## 戻し方

GSE を終了し、`gse-next.app` を退避した v0.1.49 に戻して、`s1-release-tag.txt` を `v0.1.49` にする。腕・タブの行（`probe_invite`・`s1_tab` など）は v0.1.49 の記録には出ない。解析では版の境（日時）で分ける。
