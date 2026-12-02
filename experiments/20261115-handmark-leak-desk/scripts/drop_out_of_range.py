"""写しのうち、最初の meta の session_start が 2020〜2100 年の外の記録を消す（時計の確かめの走行など）。

読むのは最初の meta の行だけ。消した写しの名前（r000.ndjson の形）を JSON で標準出力に出す。
手跡の漏れの机上の条件の版 2（C2 の追記）と、鏡の机上の版 3 の追記で使う。
使い方: python drop_out_of_range.py REC_DIR
"""
import json
import os
import sys

LO, HI = 1_577_836_800_000, 4_102_444_800_000


def main(d):
    out = []
    for n in sorted(os.listdir(d)):
        with open(os.path.join(d, n), encoding="utf-8") as fh:
            for line in fh:
                r = json.loads(line)
                if r.get("type") == "meta" and "session_start" in r:
                    if not LO <= r["session_start"] <= HI:
                        out.append(n)
                    break
    for n in out:
        os.remove(os.path.join(d, n))
    print(json.dumps({"excluded_out_of_range": out}))


if __name__ == "__main__":
    main(sys.argv[1])
