"""取り置きの人数の数え（conditions.md D9・判断 2）。Mac か HP Z2 で、この数えをコミットした後に回す。

使い方: python3 -I count_holdout.py <holdout.json> <coauthor.zip> <out.json> <metadata.csv>...
読むもの: 取り置きの一覧の coauthor（worker_id の列）・アーカイブの .jsonl の名前（中身は開かない）・メタデータの
session_id と worker_id の列。出すもの: 取り置きの書き手の総数・20 セッション以上の書き手の人数・一覧の SHA-256・
このコードの SHA-256。ID・書き手ごとの数・その分布は出さない。
"""
import csv
import hashlib
import json
import os
import sys
import zipfile

MIN_SESSIONS = 20


def main():
    hold_p, czip, out = sys.argv[1:4]
    metas = sys.argv[4:]
    rec = json.load(open(hold_p, encoding="utf-8"))
    blob = json.dumps(rec, sort_keys=True).encode()  # landscape の make_holdout.py と同じ作り
    hold = set(rec["coauthor"])
    with zipfile.ZipFile(czip) as z:
        sids = {os.path.basename(m)[:-len(".jsonl")] for m in z.namelist() if m.endswith(".jsonl")}
    n = {}
    for p in metas:
        for r in csv.DictReader(open(p, encoding="utf-8")):
            if r["session_id"] in sids and r["worker_id"] in hold:
                n.setdefault(r["worker_id"], set()).add(r["session_id"])
    res = dict(holdout_writers=len(hold), writers_ge_20_sessions=sum(1 for v in n.values() if len(v) >= MIN_SESSIONS),
               holdout_sha256=hashlib.sha256(blob).hexdigest(),
               code_sha256=hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest())
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res))


if __name__ == "__main__":
    main()
