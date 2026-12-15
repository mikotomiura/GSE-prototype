<p align="center"><a href="README.md">English</a> | <b>日本語</b></p>

# 2 つの検定は、それぞれどれだけの記録を要するか

打鍵の記録の書き手の違いを調べる 2 つの検定を、同じ模擬のパネルの上で比べた、事前登録のシミュレーション研究のコード・事前登録・集計の結果です。

- **見分けの検定**: 書き手の前の記録と後の記録が、ほかの書き手の記録より互いに近いかを問う（打鍵の記号の遷移の表を縮めて比べる置換検定）。
- **予測の検定**: 書き手ごとの系列のモデルが、その書き手の後の記録で共有のモデルに勝つかを問う（ほかの書き手で選んだ強い共有のモデルに対する書き手ごとの得を、固定した検出の規則で読む）。

書き手の違いは、合成のセッション（土台 P・パラメトリックな生成器）と、書き手の名札を混ぜた実際のセッション（土台 R・公開の CoAuthor のデータ）の押下に仕込みました。書き手ごとの記録の長さ（5・15・50・110 セッション、約 1〜20 時間）、仕込んだ差の大きさ、土台 R では差の種類（打鍵の 3 つの面と 4 つの時間の構造）を変えています。原稿（*How much record does each of two tests need? Telling writers apart and detecting per-writer predictive gain in a preregistered simulation of keystroke records*、Mikoto Miura）の LaTeX は `paper/` にあります。

この研究は実際の書き手の違いの大きさを推定しません。決まった大きさの仕込んだ差を、それぞれの検定がその規則でどこまで検出するかの地図を作ったものです。CoAuthor のデータそのものと、実際の書き手ひとりひとりの値は入っていません。

## 中身

| パス | 中身 |
|---|---|
| `preregistration/` | 凍結した条件（日本語・バイト単位で同じ）・英訳・来歴の記録と照らす方法（[README](preregistration/README.md)） |
| `experiments/20261130-per-person-power-stage1/` | 凍結したコード（`scripts/`・`run.sh`・`SEED`）・追記 1 までの条件（`conditions.md`）・回した記録（`notes.md`）・結果（`results/`: 土台 P と R の複製ごとの集計・較正・門・変異の検査・来歴） |
| `experiments/20261104-timeseries-tau-extend/`・`20261110-per-person-sensitivity/`・`20261112-sensitivity-ten-seeds/`・`20261126-per-person-weight-eye-v2/` | 前の研究の 2 つの検定と生成器のコード。`scripts/pinned7.py` が変えずに読み込み、読み込むファイルの SHA-256 が条件の値と違えば止まる |
| `papers/per-person-learning/kit/symbols/` | 押下を 1 秒に 1 つの記号にする記号化のキット（`pinned7.py` が固定するパスのまま） |
| `analysis/posthoc/attainable-gain/` | 事後の計算（各記録の長さで、縮めた書き手ごとの連鎖が得られる得）: 回す前にコミットした計画（`plan.md`）・コード・両方の土台の出力・セルの分け |
| `analysis/posthoc/tables/` | 凍結した集計から補足資料の表を書くスクリプトと、事後の読み・境い目の印 |
| `paper/` | 原稿と補足資料の LaTeX（[BUILD.md](paper/BUILD.md)） |
| `docs/search-record.md` | 補足資料 S1 にまとめた文献の検索の全記録（英語。すべての検索式・情報源・日付・件数・読んだ題と抄録の数） |
| `tools/` | この公開物の検査（`verify.sh` が全部を回す） |
| `source-commits.tsv`・`source.tsv` | 各ファイルを著者の開発の repo に最初と最後に入れたコミット |

コードと記録は日本語で書いたものをそのまま出しています。どの計算も読むファイルの SHA-256 を固定して来歴に記録しているので、1 バイトでも変えると結果を出したコードと別物になるためです。英語の文書はこの README の英語版・条件の英訳・原稿です。

## 検査

```
bash tools/verify.sh
```

Python 3（NumPy と SciPy）と git が要ります。キットの自己検査と適合の検査、計算と固定のモジュールが記録した SHA-256 が公開物のファイルと一致すること、事前登録と来歴の記録の照合、補足資料の表と事後の分けを公開の集計から作り直してバイト単位で比べること、公開物に生のデータ・実際の書き手の識別子・秘密・ローカルのパスが無いこと、各検査の陽性対照を回します。CoAuthor のアーカイブを置いたディレクトリ（下の配置）を渡すと、キットのレコードごとのハッシュもデータと照らします。

## 研究を回す

計算は Windows の Python 3.11.9 で、土台 P は NumPy 2.4.6（16 並列）、土台 R は NumPy 2.4.4（32 並列）で回しました。各段の機械・版・コミットは来歴のファイルにあります。`run.sh` は repo の git のコミットを記録するので、git の checkout の中で回してください（アーカイブなら、先に `git init` してファイルを足してコミットします）。

```
bash experiments/20261130-per-person-power-stage1/run.sh selftest      # 門と変異の検査（合成だけ）
bash experiments/20261130-per-person-power-stage1/run.sh calibrate-p   # 土台 P: 大きさの軸の較正
bash experiments/20261130-per-person-power-stage1/run.sh pnull         # 土台 P: 見分けの検定の帰無の門
bash experiments/20261130-per-person-power-stage1/run.sh plan-p        # 土台 P: 全部の複製
```

土台 P は生成器と種だけから作るので、そのまま作り直せます。土台 R は CoAuthor のアーカイブとメタデータ（Lee, Liang & Yang, 2022・公開・ここでは再配布しない）を読みます。`run.sh` は `$DATA_DIR/coauthor/raw/`（`coauthor.zip`・`metadata_creative.csv`・`metadata_argumentative.csv`）を見て、使う前に SHA-256 を照らします。土台 R には後の研究のために取り置いた書き手の一覧も要り、これは公開しません。そのため土台 R のセッションの袋はそのままには作り直せません。土台 R の出力は repo の外に書き、`results/` には集計だけを写しました。

## この公開のために変えたもの

すべてのファイルは著者の開発の repo からバイト単位で写しています。次の 2 つだけ変えました。

- `analysis/posthoc/attainable-gain/out_R.json`: 土台 R の実際の較正の書き手 20 人ごとのセッションの数（`n_long_sessions`・`n_eval_sessions`）を、人数・中央値・合計に置き換えた。ほかの値は変えていない。`classify.py` はこの 2 つを読まない。
- `experiments/20261130-per-person-power-stage1/notes.md`: 計算の機械のローカルのフォルダのパス（利用者名を含む）1 か所を `<local folder>` に置き換えた。

事後のスクリプトと原稿は上のパスに移しました。`attain.py` は自分の 3 つ上から凍結したスクリプトを読むので、3 段の深さに置いています。

## 引用とライセンス

原稿とこのアーカイブを引用してください（`CITATION.cff`）。コードは MIT か Apache License 2.0 の選べる形、記録・結果・文書は CC BY 4.0 です（どのファイルがどちらかは `LICENSE-docs`）。2 つの検定のコードと記号化のキットは、Miura (2026), *Per-person sequence models of keystroke behaviour: Code and aggregated results*（https://doi.org/10.5281/zenodo.24817852）で最初に公開したものです。
