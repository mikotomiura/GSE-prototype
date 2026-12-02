# 次のセッション（Mac）: HP Z2 の本計算の後の notes・/cross-review・論文 3 への持ち込み

> 作成: 2026-12-02（Mac のセッション）。枝 `exp/gse-per-person-gain-source`・worktree `~/GSE-prototype-gain-source`。始めるのは HP Z2 の本計算（`handoff-hpz2-run.md`）が終わり、結果のコミットが push された後。一次は `experiments/20261130-gain-source/conditions.md`（第 6 版・凍結 df786b59）と `decisions.md`（判断 1〜8）。

## 入口の文

```
~/GSE-prototype-gain-source の .steering/20261130-gse-paper3-gain-source/handoff-after-hpz2.md を読んで、その手順を行って。
```

## ここまで

- コード・Mac の門 15 本・変異 n1〜n12・/cross-review を済ませ、300fe1f1 で push した（判断 7・8）。HP Z2 の本計算は研究者が `handoff-hpz2-run.md` で回す。機械は HP Z2 のまま（2026-12-01 に研究者が選んだ。G-GEAR は CPU が違い、P-REPRO-W の 1e-12 が外れるおそれがあるため）。
- HP Z2 のセッションが研究者に返すもの: 結果の commit の番号、`provenance.json` の `run_id`・`git_head`・`git_dirty_paths`、`plan.json` の `seeds`・`first_rep_seconds`。止まった場合は `repro_w.json`・`f_status.json`・`plan.json` の `failed`、または出力の最後の 30 行。
- 凍結の時の語数のうち第 3 段落の最長の場合は、コードで組むと 179 語で記録の 182 語と 3 語ずれる（判断 7）。語数の規則は本計算で組み立てた文に当てるので、読みには効かない。

## 手順

1. Skill `reproducibility-discipline`・`verify-before-claiming`・`subagent-delegation`・`paper-write`・`attack-me` を読む。
2. 結果を取り込んで照らす（値はまだ解釈しない）:
   ```bash
   cd ~/GSE-prototype-gain-source && git pull --ff-only && git log --oneline -3
   ```
   - 研究者から聞いた commit が先頭にあること。`results/provenance.json` の `git_head` が 300fe1f1 以降のコードの commit で、`git_dirty_paths` が `results/` の下だけであること。`summary.json` と `provenance.json` の `run_id` が同じであること。
   - `provenance.json` のスクリプトの SHA-256 が今の `scripts/*.py`・`run.sh` と一致すること。Python 3.11.9・numpy 2.4.4・機械が HP Z2（Windows-10-10.0.26200）であること。
   - `summary.json` の `s_ok` と `f_ok` が true であること。門の中身は `gates` にある: `P-REPRO-W`（`passed`）・`P-NULL`（`passed`）・`S_load`（S が読めなかった理由・通ったときは無い）・`F`（`f_status.json` の写し。`stopped` が null で、`P-REPRO`・`P-G3`・`P-TILTRUN` を含む）。P-PIN と入力の照合は `run.sh` が外れたら止めるので、最後が「済んだ: <run_id>」であれば通っている。止まった門があれば、conditions の D6 の表（「外れたとき」「直して回し直してよい原因」）に従う。回し直しが要るなら研究者に聞く（AskUserQuestion・推奨と理由を添える）。止まったまま進める場合、本文は D5 の「門で止まったとき」の文になる。
   - `readings.json` が無い（HP Z2 に texcount が無かった）ときは、Mac で組み立ててコミットする:
     ```bash
     cd experiments/20261130-gain-source
     python3 -I -X utf8 scripts/analyze.py read results --run-id <run_id>
     ```
     `summary.json` だけを読む。Mac の Python と numpy の版は読みの段では照らさない（集計は HP Z2 で済んでいる）。組み立てた日時と機械を notes に書く。
3. notes を書く（`experiments/20261130-gain-source/notes.md`。形は `~/GSE-prototype-window-overlap/experiments/20261127-window-overlap-dose/notes.md` に倣う）:
   - 冒頭: 読みの語・型・英文は `readings.json` を逐語で写したもので、結果を見た後に選んだ語・文は無いこと。条件の版と凍結の commit、コードの commit（4dc17ff1・300fe1f1・本計算の commit）。
   - 「読まないこと」: conditions の「読まないこと」の再掲（要点）。
   - 「実行と門」: 機械・版・`run_id`・時間（`plan.json` の `first_rep_seconds`・削ったか・種）・門の表（Mac の門と変異の結果も含める）。
   - 「結果」: `tables.md` と `readings.json` から。F の値（GF・φ・本人の得 − 傾けた得）と S の値（U_W・U_P・N の M）を k = 5 / 15 で。読みの語は機械の語をそのまま書く。
   - 「条件で決めていなかった所見」: 結果を見た後に気づいたことを分けて書く。
   - 「逸脱」: あれば（門の止まり・回し直し・readings を Mac で組んだこと）。
   - 書き手ごとの実データの値（`$DATA_DIR/landscape/gain_source_writer_values.json`）は開かない。notes には集計だけを書く。
4. /cross-review（Codex を加える・研究者の既定）。送るのは notes・`summary.json`・`readings.json`・`tables.md`・conditions（基準として）だけ。直して判断 9 として `decisions.md` に採否を書く。コミットして push（PR は開かない）。
5. 論文 3 に要約を入れる（枝 `docs/gse-paper3-per-person-learning`・worktree `~/GSE-prototype-paper3`・原稿 `papers/per-person-learning/manuscript/`）:
   - conditions の D5 のとおりに入れる。結果に依らず変える所（貢献 (1)・考察の第 1 文・節 3.5・補足 S8・限界 2 か所・Code availability・補足の節の一覧と注・要旨の 1 文）と、節 4.6 の後の新しい小節（見出し・label `sec:res-source`・第 1 段落は節 4.6 から 2 文を移す・第 2 段落は固定の文・第 3 段落は `readings.json` の組み立てた文を逐語で）。補足 S16 を新しく書く（D5 の最後の項目の中身）。
   - 語数は texcount で数え、第 2・第 3 段落の合計 400 語以下・その他の増分 70 語以下を確かめる（`readings.json` の語数と一致すること）。超えたときの括弧の移し方は D5 の「長さ」のとおり（組み立ての段で済んでいるはず）。増えた語数を `.steering/20261125-paper3-next-venue/paper-write/length-log.md` に書く（paper-write Step 4）。
   - 窓の歩みの比べ（第 8 版）と S14 の英文・数は変えない。
   - PDF を組んで見る（MacTeX）。コミットして push。
6. attack-me round 3（論文 3 の `.steering/20261125-paper3-next-venue/attack-me/revision-integrated/round-3/`・同じ立場・同じ文献・round 2 からの carryover・Codex を加え、既知の未決を渡す）。判定の推移を見て、minor が続いたら閉じる。
7. venue-fit の当て直し（`.steering/20261125-paper3-next-venue/paper-write/venue-fit.md`・論文 3 の判断 4 と手順 7）。
8. 論文 3 の `decisions.md` の判断 8 の 2 を閉じる（どの commit で入れたか・結果の要約・attack-me round 3 の判定）。両方の枝の `tasklist.md` を更新する。

## してはいけないこと

- 凍結した条件の読み・区切り・英文を変えない。結果を見た後に変えるのは門の失敗とコードの誤りを直すときだけで、変えても本文は第 6 版の語と文で書く（conditions の「計算の前に決めたことから外れるときの扱い」）。
- 窓の歩みの比べ（第 8 版）と S14 の英文・数を変えない。
- 実データの書き手ごとの値・打鍵の中身・m0 を開かない・repo に入れない・外部の LLM（Codex を含む）に送らない。外部へ送るのは条件・コードの diff・集計値・原稿の tex だけ。
- PR を開かない（push まで）。
