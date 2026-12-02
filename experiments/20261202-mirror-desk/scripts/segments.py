"""M2・M5・M6 の区間を作る（conditions.md）。打鍵の時刻だけを使い、キーの種類は読まない。

使い方: python segments.py <klicke_work> <cs1_work> <out_dir> <seed>

出力（<out_dir>・repo の外）:
  seg10.jsonl   10 秒の区間（課題と同じ打鍵の条件）。id は k{書き手}_{n}（KLiCKe）・c{書き手}_{課題}_{n}（CS1）
  seg62.jsonl   62 秒の観測（打鍵の条件なし・常時の手跡を途中から 60 秒 = 31 窓）。KLiCKe と CS1
  pairs.json    M2 の組 [[今の面の id, 再生の面の id, 書き手], ...]
  index.json    書き手・課題ごとの区間の id（M5・M6 の候補と重心に使う）
"""
import bisect
import glob
import json
import os
import sys

import numpy as np

TRIAL_MS = 10_000
BLOCK_MS = 2_000
STEP_MS = 1_000
MIN_BLOCKS_WITH_PRESS = 3  # 判断 14（conditions.md M2 の版 2）
OBS_MS = 62_000
GRID_OBS = 2_000
PAIRS_PER_WRITER = 20
KLICKE_SEG_PER_WRITER = 5
OBS_PER_UNIT = 5


def qualifying_10s(ts, intervals):
    out = []
    for a, b in intervals:
        s = -(-a // STEP_MS) * STEP_MS
        while s + TRIAL_MS <= b:
            hit = 0
            for k in range(TRIAL_MS // BLOCK_MS):
                f = s + k * BLOCK_MS
                i = bisect.bisect_left(ts, f)
                if i < len(ts) and ts[i] < f + BLOCK_MS:
                    hit += 1
            if hit >= MIN_BLOCKS_WITH_PRESS:
                out.append(s)
            s += STEP_MS
    return out


def obs_starts(intervals):
    out = []
    for a, b in intervals:
        s = -(-a // GRID_OBS) * GRID_OBS
        while s + OBS_MS <= b:
            out.append(s)
            s += GRID_OBS
    return out


def pick_nonoverlap(cands, n, length, rng):
    pool = list(cands)
    rng.shuffle(pool)
    got = []
    for s in pool:
        if all(abs(s - o) >= length for o in got):
            got.append(s)
            if len(got) == n:
                break
    return got


def offsets(ts, s, length):
    i = bisect.bisect_left(ts, s)
    j = bisect.bisect_left(ts, s + length)
    return [t - s for t in ts[i:j]]


def main():
    kl, cs, out_dir, seed = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    rng = np.random.default_rng(seed)
    os.makedirs(out_dir, exist_ok=True)
    f10 = open(os.path.join(out_dir, "seg10.jsonl"), "w")
    f62 = open(os.path.join(out_dir, "seg62.jsonl"), "w")
    index = {"klicke10": {}, "klicke62": {}, "cs1_10": {}, "cs1_62": {}}

    def emit(f, sid, ts, s, length):
        f.write(json.dumps({"id": sid, "offsets": offsets(ts, s, length), "len_ms": length}) + "\n")

    for wi, p in enumerate(sorted(glob.glob(os.path.join(kl, "w*.json")))):
        d = json.load(open(p))
        ts = sorted(k[0] for k in d["keys"])
        iv = d["observed_intervals"]
        for n, s in enumerate(pick_nonoverlap(qualifying_10s(ts, iv), KLICKE_SEG_PER_WRITER, TRIAL_MS, rng)):
            sid = f"k{wi}_{n}"
            emit(f10, sid, ts, s, TRIAL_MS)
            index["klicke10"].setdefault(str(wi), []).append(sid)
        for n, s in enumerate(pick_nonoverlap(obs_starts(iv), KLICKE_SEG_PER_WRITER, OBS_MS, rng)):
            sid = f"kobs{wi}_{n}"
            emit(f62, sid, ts, s, OBS_MS)
            index["klicke62"].setdefault(str(wi), []).append(sid)

    units = json.load(open(os.path.join(cs, "units.json")))
    for p in sorted(glob.glob(os.path.join(cs, "u*.json"))):
        uid = os.path.basename(p)[1:-5]
        if uid not in units:
            continue
        wr = str(units[uid])
        d = json.load(open(p))
        ts = sorted(k[0] for k in d["keys"])
        iv = d["blocks"]
        segs = pick_nonoverlap(qualifying_10s(ts, iv), PAIRS_PER_WRITER, TRIAL_MS, rng)
        for n, s in enumerate(segs):
            sid = f"c{wr}_{uid}_{n}"
            emit(f10, sid, ts, s, TRIAL_MS)
            index["cs1_10"].setdefault(wr, {}).setdefault(uid, []).append(sid)
        for n, s in enumerate(pick_nonoverlap(obs_starts(iv), OBS_PER_UNIT, OBS_MS, rng)):
            sid = f"cobs{wr}_{uid}_{n}"
            emit(f62, sid, ts, s, OBS_MS)
            index["cs1_62"].setdefault(wr, {}).setdefault(uid, []).append(sid)
    f10.close()
    f62.close()

    # M2 の組: 同じ書き手の別の課題の区間
    pairs = []
    for wr in sorted(index["cs1_10"], key=int):
        byu = index["cs1_10"][wr]
        us = sorted(byu)
        if len(us) < 2:
            continue
        cand = [(a, b) for a in us for b in us if a != b]
        for _ in range(PAIRS_PER_WRITER):
            a, b = cand[rng.integers(len(cand))]
            pairs.append([byu[a][rng.integers(len(byu[a]))], byu[b][rng.integers(len(byu[b]))], wr])
    json.dump(pairs, open(os.path.join(out_dir, "pairs.json"), "w"))
    json.dump(index, open(os.path.join(out_dir, "index.json"), "w"))
    print(json.dumps({"pairs": len(pairs),
                      "klicke10_writers": len(index["klicke10"]),
                      "klicke62_writers": len(index["klicke62"]),
                      "cs1_10_writers_2plus_units": sum(1 for v in index["cs1_10"].values() if len(v) >= 2),
                      "cs1_62_writers": len(index["cs1_62"])}))


if __name__ == "__main__":
    main()
