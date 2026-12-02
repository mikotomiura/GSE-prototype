"""本人の記録での M7（系の判断）・M8（止まってからの経過）の集計（conditions.md 版 3・判断 16〜18）。

入力: `gse-replay --handmark-windows ... --mirror-points <path>` の点の表（NDJSON・repo の外）。
出力: 集計だけの JSON（点ごとの値・予測は書き出さない。Claude が読むのは集計だけ）。

予測器（回帰・λ の選び方・標準化・1 日抜き・日の引き直しは手跡の漏れの机上の stats.py をそのまま使う）:
  A      = 量だけ（22）
  face   = 60 秒の面の記号の特徴（段の割合・移り・末尾の 0 の長さ・最後の 0 でない記号）
  A_face = A ＋ face
使い方: python records.py POINTS OUT_JSON SEED MAX_DAY [JOBS]
"""
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261115-handmark-leak-desk", "scripts"))
import stats as S  # noqa: E402

N_CLASSES = 5
CLASS_NAMES = ["<10s", "10-30s", "30-60s", "60-180s", ">=180s"]
R = 2000


def groups_of(levels):
    """移りに使う段の群（L ≤ 4 は段そのもの。L ≥ 8 は 0 と、打鍵のある段を連続した 3 組に分けた 4 群）。"""
    if levels <= 4:
        return np.arange(levels), levels
    g = np.zeros(levels, dtype=int)
    for k, part in enumerate(np.array_split(np.arange(1, levels), 3)):
        g[part] = k + 1
    return g, 4


def face_features(syms, levels, window_ms):
    """1 つの点の見た窓の記号から特徴を作る（conditions.md 版 3 の M7）。"""
    s = np.asarray(syms, dtype=int)
    n = len(s)
    prop = np.zeros(levels)
    gmap, ng = groups_of(levels)
    trans = np.zeros((ng, ng))
    last_nz = np.zeros(levels)
    if n:
        prop = np.bincount(s, minlength=levels) / n
        if n >= 2:
            g = gmap[s]
            np.add.at(trans, (g[:-1], g[1:]), 1.0)
            trans /= n - 1
        nz = np.nonzero(s)[0]
        if len(nz):
            last_nz[s[nz[-1]]] = 1.0
            tail = n - 1 - nz[-1]
        else:
            tail = n
    else:
        tail = 0
    return np.concatenate([prop, trans.ravel(), [tail * window_ms / 1000.0], last_nz])


def load(path, max_day):
    header, rows, summary = None, [], None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            if r.get("kind") == "header":
                header = r
            elif r.get("kind") == "summary":
                summary = r
            else:
                rows.append(r)
    if header is None or summary is None or header.get("mode") != "mirror_points":
        raise SystemExit("点の表の形が違う（ヘッダか要約が無い）")
    dropped_today = sum(1 for r in rows if r["day"] > max_day)
    rows = [r for r in rows if r["day"] <= max_day]
    return header, rows, summary, dropped_today


def run_target(task):
    """1 つの (対象・予測器) の 1 日抜きの予測（一対他の列ごと）。"""
    name, X, ys, groups = task
    S.NONCONV[0] = 0
    des = S.Design(X)
    cols, lams, consts = [], [], 0
    for yy in ys:
        p, ls, c = S.lodo(des, yy, groups)
        cols.append(p)
        lams.append(S.mode_lambda(ls))
        consts += c
    return name, cols, lams, consts, S.NONCONV[0]


def per_class_auc(preds, ys):
    return [S.auc(p, y) for p, y in zip(preds, ys)]


def boot(pa, pb, ys, groups, seed_key, seed):
    rng = np.random.default_rng([seed, *seed_key])
    diffs, _, dropped = S.fixed_bootstrap(pa, pb, ys, groups, R, rng)
    if len(diffs) == 0:
        return {"lo": None, "hi": None, "dropped": dropped}
    lo, hi = S.interval(diffs)
    return {"lo": lo, "hi": hi, "dropped": dropped}


def main(argv):
    path, out_path, seed, max_day = argv[1], argv[2], int(argv[3]), int(argv[4])
    jobs = int(argv[5]) if len(argv) > 5 else 4
    t_start = time.time()
    header, rows, summary, dropped_today = load(path, max_day)
    conds = header["conditions"]
    A = np.array([r["a"] for r in rows], dtype=float)
    days = np.array([r["day"] for r in rows])
    faces = []
    for ci, c in enumerate(conds):
        L = 1 << c["bits"]
        faces.append(np.array([face_features(r["sym"][ci], L, c["window_ms"]) for r in rows]))
    i7 = np.array([i for i, r in enumerate(rows) if r["t1"] is not None], dtype=int)
    i8 = np.array([i for i, r in enumerate(rows) if r["elapsed_class"] is not None], dtype=int)
    y7 = [np.array([rows[i]["t1"] for i in i7], dtype=float)]
    c8 = np.array([rows[i]["elapsed_class"] for i in i8])
    y8 = [(c8 == k).astype(float) for k in range(N_CLASSES)]
    targets = {"M7": (i7, y7), "M8": (i8, y8)}

    def day_info(idx):
        g = days[idx]
        u, cnt = np.unique(g, return_counts=True)
        return {"n": int(len(idx)), "days": int(len(u)), "days_with_20": int((cnt >= S.MIN_DAY_WINDOWS).sum())}

    tasks = []
    for tname, (idx, ys) in targets.items():
        g = days[idx]
        tasks.append(((tname, "A", None), A[idx], ys, g))
        for ci in range(len(conds)):
            tasks.append(((tname, "face", ci), faces[ci][idx], ys, g))
            tasks.append(((tname, "A_face", ci), np.hstack([A[idx], faces[ci][idx]]), ys, g))
    preds, lams, consts, nonconv = {}, {}, {}, 0
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        for name, cols, ls, c, nc in ex.map(run_target, tasks, chunksize=1):
            preds[name], lams[name], consts[name] = cols, ls, c
            nonconv += nc

    out = {
        "conditions_version": 3,
        "points_version": header["points_version"],
        "max_day": max_day,
        "dropped_after_max_day": dropped_today,
        "replay_summary": {k: summary[k] for k in ("points", "m7_points", "m8_points", "segments",
                                                   "skipped_pause", "skipped_few_feats", "skipped_unknown")},
        "seed_mismatch_days": len(summary["seed_mismatch_days"]),
        "overflow_days": len(summary["overflow_days"]),
        "R": R,
        "targets": {},
    }
    for ti, (tname, (idx, ys)) in enumerate(targets.items()):
        g = days[idx]
        ok, counts = S.class_check(ys, g)
        res = {"sample": day_info(idx), "class_counts": counts, "class_minimum_met": ok}
        pa = preds[(tname, "A", None)]
        res["A"] = {"auc": S.target_auc(pa, ys, None), "lambda": lams[(tname, "A", None)],
                    "const_folds": consts[(tname, "A", None)]}
        if tname == "M8":
            res["A"]["per_class"] = per_class_auc(pa, ys)
            res["class_names"] = CLASS_NAMES
        res["conditions"] = []
        for ci, c in enumerate(conds):
            row = {"bits": c["bits"], "window_ms": c["window_ms"]}
            for dn in ("face", "A_face"):
                p = preds[(tname, dn, ci)]
                info = {"auc": S.target_auc(p, ys, None), "lambda": lams[(tname, dn, ci)],
                        "const_folds": consts[(tname, dn, ci)]}
                if tname == "M8":
                    info["per_class"] = per_class_auc(p, ys)
                info["diff_vs_A"] = info["auc"] - res["A"]["auc"]
                info["diff_interval_90"] = boot(pa, p, ys, g, (ti, ci, 0 if dn == "face" else 1), seed)
                row[dn] = info
            if tname == "M8":
                # 副: 見た面がすべて 0 の点で 180 秒以上 対 60〜180 秒（面だけ・予測は 1 日抜きの M8 のもの）
                sub = [k for k, i in enumerate(idx) if c8[k] >= 3 and not any(rows[i]["sym"][ci])]
                if sub:
                    yy = (c8[sub] == 4).astype(float)
                    score = preds[(tname, "face", ci)][4][sub]
                    fx = faces[ci][idx[sub]]
                    row["all_zero_far"] = {"n": len(sub), "share_180": float(yy.mean()),
                                           "auc_face": S.auc(score, yy),
                                           "face_features_identical": bool((fx == fx[0]).all())}
            res["conditions"].append(row)
        out["targets"][tname] = res
    out["newton_nonconverged"] = nonconv
    out["seconds"] = round(time.time() - t_start, 1)

    def clean(o):
        if isinstance(o, float) and math.isnan(o):
            return None
        if isinstance(o, dict):
            return {k: clean(v) for k, v in o.items()}
        if isinstance(o, list):
            return [clean(v) for v in o]
        if isinstance(o, (np.floating,)):
            return clean(float(o))
        if isinstance(o, (np.integer,)):
            return int(o)
        return o

    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(clean(out), fh, ensure_ascii=False, indent=1)
        fh.write("\n")


if __name__ == "__main__":
    main(sys.argv)
