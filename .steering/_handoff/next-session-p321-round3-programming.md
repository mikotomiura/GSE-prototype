# 次セッション — p321: attack-me の round 3（Programming 誌の立場）→ 直し → 2027-02-01 に投稿

> **不要（2026-12-19・判断 40）**: 研究者の決定で論文としては止めた。このメモは実行しない。

> 作成: 2026-12-18（G-GEAR）。このメモを一次資料にしない。着手するときに状態を測り直す（Gmail・git・論文用リポジトリ・Programming 誌の頁）。
> 前提: 投稿先の判定は済んだ（判断 38 の基準・`venue-judgement.md`・判断 39 で研究者が Programming 誌に確定）。前の引き継ぎ `next-session-p321-round3-ist.md` の §1・§1.5 は済み。§2 以降をこのメモで置き換える。

## §0 打ち込む用

```
git fetch origin してから MSYS_NO_PATHCONV=1 git show origin/docs/p321-emse-desk-reject:.steering/_handoff/next-session-p321-round3-programming.md を読んで進めてください。
worktree は C:/GSE-wt/p321-desk-reject（ブランチ docs/p321-emse-desk-reject）。タスクは .steering/20261121-p321-paper-revision/（判断 1〜39）。
論文用リポジトリは C:/self-resolution-measure（JSS に出した版はタグ submission-jss-2026-12-16b = 0da13db）。
```

## §1 まず測る

1. Gmail で原著者の照会の返事（`from:gmu.edu OR alaboudi OR latoza`）。来ていれば `next-session-p321-inquiry-reply.md`。
2. Programming 誌の締切が 2027-02-01 のままか（https://programming-journal.org/timeline/）。雛形の版（/submission の template package）。
3. Elsevier の移送の提案が残っているか（journalfinder の頁。SCP の予備として。'Decline all' は押さない）。

## §2 attack-me の round 3

- `attack-me` Skill に従う。round 2 の記録は `attack-me/manuscript-jss/round-2/`（panel・verdict・carryover）。round 3 は `attack-me/manuscript-programming/round-3/` に置く。
- **編集者の役（E）**: Programming 誌の Associate Editor。本文だけを読み、次で判定させる: 査読なしで落とす条件（英語の水準・要旨が Context/Inquiry/Approach/Knowledge/Grounding/Importance の形か）、選定の基準（"Novelty and Importance"・"Scholarship and Clarity"）、Science の論文の基準（"describe the methods or formalisms in detail, as well as any data and scripts used to analyze it"）、"Papers whose length is incommensurate with their contribution will be rejected"。逐語は判断 39・`venue-judgement.md`。
- **査読者 3 人**: Programming 誌の読者層（言語・道具・開発環境寄り）を入れる。round 2 の R1（測定の妥当性）・R2（debugging の人的要因）・R3（方法論と再現性）を引き継ぐか、R2 を Programming 誌に載った開発者の研究（例: 2025 "Dynamic Program Slices Change How Developers Diagnose Gradual Run-Time Type Errors"・2024 "Does Task Complexity Moderate the Benefits of Liveness? A Controlled Experiment"）で接地し直すかを panel で決める（本文が無料で取れるかを先に確かめる。arXiv の版がある）。
- **監査役**: 2 回続けて事前の選別で落ちたことを踏まえ、貢献の見え方・2 つの公開データの再解析だけであること・単著・長さ（本体 22 頁に絞ったとき何を付録へ移すか）を見させる。IST の編集者ノート（"validated solely on static datasets"・"new empirical studies or new methods"）の目も、別の誌の目として渡してよい。
- 指摘は一次で裏取りし、対応の採否は研究者が決める（査読の結果は研究の証拠ではない）。round 2 の未消化（verdict.md §2・§3）が直っているかも carryover で照合する。

## §3 直しと出す前

- 直しは論文用リポジトリの新しいブランチ。Programming 誌の LaTeX の雛形へ移す（本体 22 頁・参考文献と付録は無制限・ACM の分類）。要旨を 500 語以内の 6 項目へ組み替える。`paper-write`（足すより移す）→ `make_results.py` の検査と変異 → `bash run.sh` → `TECTONIC=<path> bash paper/build.sh`（雛形が変わるので build.sh の直しが要る）→ `/cross-review` 2 巡。
- 新しいタグ・Zenodo の新しい版（再現一式とプレプリント）・Data availability の DOI を差し替えるかを研究者と決める（Zenodo は研究者が `!` で実行・前例 `zenodo-runs/`）。
- 投稿の欄で Zenodo のプレプリントと JSS・EMSE の経緯を開示するかは研究者が決める。
- 投稿は研究者がする（または研究者の確認の後に私が Chrome で入力まで）。締切 2027-02-01 AoE。

## §4 守ること

- 返答は日本語。★ や ⚠️ を多用しない。公開物には GSE への言及を入れない（学術的な英語）。
- 外に出る行為（push・タグ・Zenodo・投稿・メール）は研究者がするか、研究者の確認の後に。
- git は明示のパスで add。steering だけの変更は push だけ。状態を変える呼び出しの出力はファイルに保存して 1 回だけ。
- OpenAlex は共有の枠が早く尽きる（12-18 は朝の時点で 0）→ 鍵は C:/openalex/key.txt.txt（表示しない・サブエージェントには渡さず、OpenAlex の数え上げはメインがする）。
