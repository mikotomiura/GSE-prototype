# G-GEAR のセッション: 公開データの全部を G-GEAR に置く（受け取りと照合）

作成: 2026-12-05（Mac）。実行するマシン: G-GEAR（Windows）。

## 入口の文

```
.steering/_handoff/next-session-ggear-public-data-intake.md を読んで、受け取って照合して。解析は回さないで、結果を記録して。
```

## 背景

- Mac の `~/gse-public-data`（venv を除いて約 14.9 GB・14,778 ファイル）を G-GEAR へ移す。今後の公開データの計算は G-GEAR で回し、Mac には結果の要約だけを置く（研究者の決定・2026-12-05）。
- 理由: Mac は CI の自前ランナーを兼ねていて、空きの下限が 8 GiB ある。公開データと venv で 17 GB を使い、開発版をビルドできなくなっていた。
- 項目ごとの出どころ・条件・使う実験の一覧は `.steering/20261205-public-data-to-ggear/inventory.md`。

## 送り方

- Mac の `~/gse-public-data` は、Drive for desktop の同期の対象に入っている（2026-11-11 から）。Google ドライブの「パソコン」の下に、同じ名前の非公開のフォルダ `gse-public-data` がある（id `1GuMjVJ9LbuP6kBorfmOkTpwr0HR_cOSU`）。G-GEAR はここから取る。
- 照合の基準は、同じフォルダの直下の `MANIFEST-20261205.sha256`。
  - 14,778 行で、`<SHA-256>  ./<パス>` の形（`sha256sum -c` で読める）。
  - この一覧そのものの SHA-256 は `9ca363f0e7be206d37bc97df8db08be257a255e01d43ef80f0dfe8f3dfbebe62`。
- 一覧から外したもの（取らない）:
  - `venv-*` の 6 つ。macOS 用なので Windows では動かない。
  - `klicke/bin/gse-replay`。macOS 用の実行ファイル。
  - `.tmp.drive*`。Drive の一時フォルダ。
  - `.DS_Store`。

## やること

1. **置き場を決める**。
   - ドライブごとの空きを測って記録する。G-GEAR も CI の自前ランナーなので、置いた後もランナーの空きの下限を割らないドライブを選ぶ。
   - OneDrive・Google ドライブ・Dropbox の同期の対象の中には置かない。
   - 空きが足りなければ、ここで止めて研究者に聞く。
2. **取る**。
   - Drive for desktop・ブラウザでの一括の取り込み（zip が分かれる）・rclone など、手段は G-GEAR のセッションで選んでよい。選んだ手段を記録する。
   - Drive の側は同期の途中かもしれない（Mac の側では 12-05 にも上げている途中のファイルがあった）。
3. **照合する**。
   - 最初に `MANIFEST-20261205.sha256` そのもののハッシュが上の値と合うことを確かめる。
   - 次に、置き場の直下で `sha256sum -c MANIFEST-20261205.sha256` を回す。
   - 合わない・無いファイルがあれば、パスと理由（欠け・不一致）だけを一覧にして止める。中身は開かない。Drive の同期の遅れが疑われるなら、そう書く。
4. **道具の確かめ（読むだけ）**。
   - Python のある版（3.9・3.11・3.14 系）と `uv` の有無。
   - git-bash の `bash`・`sha256sum`・`tar`。
   - `src-tauri` から `cargo build --release --bin gse-replay` が通るか。KLiCKe などの作り直しで要る。`CARGO_TARGET_DIR` はランナーと取り合わない場所にする。
   - venv はまだ作らない。版の固定は `inventory.md` の C の表にある。実験ごとに作るのは次のタスク。

## 守ること

- CS1（`cs1/`）と ASSISTments 2017（`assistments2017/`）は、研究者が条件つきで受け取ったデータ。
  - CS1 の条件: 再配布しない・`keystrokes.csv` だけ・集計だけを出す・外部の LLM に見せない。
  - ASSISTments 2017 の条件: 第三者に渡さない・学生を特定しない・商用に使わない。
  - 研究者の機械の間で動かすのはよい。共有のフォルダ・人に見えるクラウドの場所には置かない。
- どのデータも、行の中身を Codex・外部の LLM・コミット・ログに出さない。記録に書くのはパス・件数・ハッシュ・大きさだけにする。
- Mac の側の元のデータは、照合が全部合ったと Mac の側で確かめるまで消さない（これは Mac の作業）。
- 結果は、この枝（`docs/handoff-ggear-public-data`）の `.steering/20261205-public-data-to-ggear/verification-ggear.md` に書く。push は研究者に確かめてから。PR は作らない。
