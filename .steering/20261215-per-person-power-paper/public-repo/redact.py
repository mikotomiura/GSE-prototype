"""公開 repo の写しで、書き換える 2 ファイルを書き換える（assemble.sh から呼ぶ・判断 14）。

使い方: python -I redact.py <出力先の根>
1. analysis/posthoc/attainable-gain/out_R.json: 土台 R の較正の書き手 20 人ごとのセッションの数（n_long_sessions・
   n_eval_sessions の 20 個の配列）を、人数・中央値・合計に置き換える（実際の書き手ごとの値を出さない）。
   ほかの鍵と値は変えない。classify.py はこの 2 つを読まない。
2. experiments/20261130-per-person-power-stage1/notes.md: HP Z2 の利用者名を含むローカルのパス 1 か所（形で探す）を
   `<local folder>` に置き換える（ほかのバイトは変えない）。
どちらも、書き換えの前提（鍵がある・文字列がちょうど 1 回ある）が違えば止める。
"""
import json
import os
import re
import statistics
import sys

root = sys.argv[1]

p = os.path.join(root, "analysis", "posthoc", "attainable-gain", "out_R.json")
with open(p, encoding="utf-8") as fh:
    o = json.load(fh)
for k in ("n_long_sessions", "n_eval_sessions"):
    v = o[k]
    assert isinstance(v, list) and len(v) == o["n_writers"] == 20 and all(isinstance(x, int) for x in v), k
    o[k] = {"n_writers": len(v), "median": statistics.median(v), "total": sum(v),
            "note": "per-writer counts of real writers are not released"}
with open(p, "w", encoding="utf-8", newline="\n") as fh:
    json.dump(o, fh, indent=1)  # the same layout as attain.py writes

p = os.path.join(root, "experiments", "20261130-per-person-power-stage1", "notes.md")
with open(p, "rb") as fh:
    b = fh.read()
# the user folder is matched by its shape, so that the user name is not written here either
pat = re.compile(rb"C:\\Users\\[^\\`\s]+\\z2-plan-r\\")
assert len(pat.findall(b)) == 1, "local path not found once in notes.md"
b = pat.sub(lambda m: b"<local folder>\\z2-plan-r\\", b)
assert not re.search(rb"[A-Za-z]:\\Users\\", b), "another local path remains in notes.md"
with open(p, "wb") as fh:
    fh.write(b)
print("redacted 2 files")
