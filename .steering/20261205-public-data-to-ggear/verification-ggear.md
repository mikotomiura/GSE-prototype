# G-GEAR での受け取りと照合（2026-12-05）

実行したマシン: G-GEAR（Windows 11）。データの中身は開いていない。ここに書いたのはパス・件数・ハッシュ・大きさだけ。解析は回していない。

## 結論

- 14,778 件のうち 14,774 件が OK、4 件が不一致。受け入れ条件（全件 OK）はまだ満たしていない。
- 不一致の 4 件は、どれも Drive の側で 0 バイトになっている。G-GEAR に写したものも Drive の側と同じ（0 バイト）。写しの誤りではなく、Mac から Drive への同期がまだ済んでいないと見ている。
- 次の手: Mac の側で、この 4 件が Drive に上がったことを確かめる。そのあと G-GEAR で 4 件だけを取り直して、もう一度 `sha256sum -c` を回す。

## 1. 置き場と空き

- 置き場: `C:\gse-public-data`。OneDrive・Google ドライブ・Dropbox の同期の対象の外。
- 写す前の空き（`df -h`）:
  - C: 953G のうち空き 302G。
  - G: は Drive for desktop がつないでいるドライブ（ここが取り元）。置き場にはしていない。
- 写した後の C: の空きは 272G（`gse-replay` のビルド先 1.6G を含む）。
- 置いたものの大きさは 14,790,229,422 バイト（一覧ファイルを含む 14,779 ファイル）。
- ランナー（`C:\actions-runner`）も C: にある。disk-guard の threshold は 15 GiB、floor は 8 GiB。これを大きく上回っている。

## 2. 取り方

- Drive for desktop の `G:\その他のパソコン\マイ Mac\gse-public-data` から、`MANIFEST-20261205.sha256` に載っているパスだけを `cp -p` で写した。
- このため、一覧の外のもの（`venv-*`・`klicke/bin/gse-replay`・`.tmp.drive*`・`.DS_Store`）は写していない。
- 最初は 1 本で回したが、小さいファイルは Drive からの取り寄せの待ちで 1 分に約 66 件しか進まなかった。途中から、大きさが同じものは飛ばす形にして 8 本並行（`xargs -P 8`）に切り替え、1 分に約 490 件になった。
- 1 本目の処理は止め損ねて、並行の写しが終わった後まで同じ中身の上書きを続けていた。手で止めた。止めたことで切れたファイルが出ていないかは、下の照合で確かめた（不一致は 4 件で、どれも Drive の側が 0 バイト。途中切れは無い）。
- かかった時間: 22:05 から 22:48 まで。

## 3. 照合

- `MANIFEST-20261205.sha256` そのものの SHA-256 は `9ca363f0e7be206d37bc97df8db08be257a255e01d43ef80f0dfe8f3dfbebe62`。引き継ぎの値と一致した（Drive の側で測った）。行数は 14,778。
- `C:\gse-public-data` で `sha256sum -c MANIFEST-20261205.sha256` を回した結果: OK が 14,774、FAILED が 4。「無い」ファイルは 0。

| パス | 一覧の行 | 一覧の SHA-256（先頭） | Drive の側 | G-GEAR の側 | 理由 |
|---|---|---|---|---|---|
| `./mirror-desk/seg10.jsonl` | 14484 | `c1c618af89ac` | 0 バイト・更新 12-02 17:14:16 | 0 バイト（同じ） | Drive の同期の遅れ（中身がまだ上がっていない） |
| `./mirror-desk/seg62.jsonl` | 14485 | `1afa567d4678` | 0 バイト・更新 12-02 17:32:18 | 0 バイト（同じ） | 同上 |
| `./mirror-desk/states10.jsonl` | 14486 | `d08f5b8b37eb` | 0 バイト・更新 12-02 17:14:17 | 0 バイト（同じ） | 同上 |
| `./mirror-desk/states62.jsonl` | 14487 | `0197acea5bca` | 0 バイト・更新 12-02 17:15:45 | 0 バイト（同じ） | 同上 |

- `mirror-desk/` の残りの 2 件（`index.json`・`pairs.json`）は OK だった。
- 0 バイトのハッシュは `e3b0c442…`（空のファイルの値）。

## 4. 道具（読むだけ）

| 道具 | G-GEAR にあるか |
|---|---|
| Python 3.9 | 無い（`py -3.9` は見つからない。uv の管理の分にも無い） |
| Python 3.11 | ある。3.11.9（`py -3.11`）と、uv の管理の 3.11.15 |
| Python 3.14 | 無い（uv の管理の分にあるのは 3.12.13 と 3.13.13 だけ） |
| `uv` | ある（0.11.7） |
| git-bash の `bash` | ある（GNU bash 5.2.37） |
| `sha256sum` | ある（coreutils 8.32） |
| `tar` | ある（GNU tar 1.35） |
| `cargo` / `rustc` | 1.98.1（`rust-toolchain.toml` の固定と同じ） |

- `inventory.md` の C の表と照らすと、3.9（`venv-mozannar`）と 3.14（`venv-findings1`・`venv-paper2`・`venv-tutortrace`）は、venv を作るときに入れる必要がある。venv はまだ作っていない。
- `gse-replay` のビルド: `src-tauri` から `cargo build --release --bin gse-replay` が通った（7 分 37 秒）。
  - ソースはこの枝の 9da4a283。
  - `CARGO_TARGET_DIR=C:\cargo-target\public-data-ggear`。ランナーの `_work` とは別の場所。
  - 出来たもの: `C:\cargo-target\public-data-ggear\release\gse-replay.exe`（2,156,032 バイト・SHA-256 `f7312f75771787bda79f22d0425dff6709d7e31b86998a335f37deea7c74a449`）。

## 守ったこと

- CS1・ASSISTments 2017 は、研究者の機械（G-GEAR）のローカルのディスクにだけ置いた。共有のフォルダ・クラウドの場所には置いていない。
- どのファイルの中身も開いていない。Codex にも外部の LLM にも渡していない。
- 照合の生の出力は repo の外の `C:\wt\_public-data-ggear-check.txt` に置いた（パスと OK/FAILED だけ）。

## 2 回目（4 件の取り直し・2026-12-06）

実行したマシン: G-GEAR。手順は `next-session-ggear-20261206.md` の作業 1（`release/s1-n3-2-rc`）。中身は開いていない。

- `G:\マイドライブ\` の 3 個の大きさは引き継ぎと一致した: part-a 9,000,000・part-b 9,000,000・part-c 2,154,738 バイト。
- a・b・c の順につないだもの: 20,154,738 バイト・SHA-256 `da874d16ee7fe200bb5e85b2afa1ab50a5a5731dbd24588bf6c3645791385ad3`（引き継ぎの値と一致）。つないだものは `/tmp` でなくセッションの一時フォルダに置いた。
- tar の目録は、4 件（`mirror-desk/seg10.jsonl`・`seg62.jsonl`・`states10.jsonl`・`states62.jsonl`）と、それぞれの macOS の AppleDouble（`mirror-desk/._*.jsonl`）の 8 項目だった。引き継ぎの手順は AppleDouble に触れていない。一覧の外のファイルを置き場に増やさないよう、`--exclude='._*'` を付けて展開した（4 件だけが出た）。拡張属性の警告（`LIBARCHIVE.xattr.com.apple.provenance`）は出たが、中身とは関係ない。
- 展開の前は 4 件とも 0 バイト。展開の後は seg10 9,535,286・seg62 25,651,329・states10 28,528,639・states62 58,755,970 バイト（Mac の手元の値と一致）。`mirror-desk/` に `._` のファイルは無い。
- `C:\gse-public-data` で `sha256sum -c MANIFEST-20261205.sha256` を回した: 14,778 件のうち OK が 14,778、FAILED が 0、無いファイルが 0（終了コード 0）。

結論: 受け入れ条件（全件 OK）を満たした。つないだ tar は消した。Drive の 3 個は消していない（後始末は Mac の側で研究者が決める）。
