# 回 20261209T051521Z_56059（後期）の画素の段の分け方

`run.sh` と `scripts/` は cc6dcbc3 のまま回した（runs.txt の dirty_files 0）。`node scripts/pixels.mjs` の呼び出しだけを、PATH の先頭に置いた `node_shim.sh`（名前は node）で差し替えた。

- 理由: `@napi-rs/canvas` 1.0.13 の `getImageData` が 1 コマごとに約 280 KB を手放さない（GC を呼んでも戻らない）。後期はコマが約 30 万枚あり、1 本のプロセスでは 42 GB を超えて OS に止められた（Killed: 9）。
- 分け方: `frames.bin` を窓の境目で 400 窓ずつに分け（`split_frames.mjs`・バイトは変えない）、`pixels.mjs` を別のプロセスで順に回し、出力を同じ並びと同じヘッダの形に戻す（`merge_pixels.mjs`）。
- 等しさ: 同じ回の最初の 600 窓を、1 本で回した出力と 100 窓ずつに分けた出力とで比べ、バイト単位で一致した（SHA-256 の先頭 8d98eae21009346b）。
- 2 つの `.mjs` は実験のディレクトリ（`experiments/20261115-handmark-leak-desk/`）に置いて回した（`split_frames.mjs` の import はそこからの相対）。
