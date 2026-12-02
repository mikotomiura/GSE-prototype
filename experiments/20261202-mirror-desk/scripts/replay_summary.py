"""窓の表の最後の行（要約）から、repo に残す数だけを取り出す（日の番号のリストは数に落とす）。

使い方: python replay_summary.py W_NDJSON
"""
import json
import sys

NUM_KEYS = ("points", "m7_points", "m8_points", "segments", "skipped_pause", "skipped_few_feats", "skipped_unknown")


def main(path):
    with open(path, encoding="utf-8") as fh:
        s = json.loads(fh.readlines()[-1])
    mp = s.get("mirror_points") or {}
    out = {
        "windows": s.get("windows"),
        "excluded": s.get("excluded"),
        "segments": s.get("segments"),
        "seed_mismatch_days": len(s.get("seed_mismatch_days") or []),
        "overflow_days": len(s.get("overflow_days") or []),
        "label_check": s.get("label_check"),
        "clipped_overlaps": s.get("clipped_overlaps"),
        "mirror_points": {k: mp.get(k) for k in NUM_KEYS}
        | {"seed_mismatch_days": len(mp.get("seed_mismatch_days") or []),
           "overflow_days": len(mp.get("overflow_days") or [])},
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
