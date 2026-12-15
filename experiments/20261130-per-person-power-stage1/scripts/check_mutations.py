"""変異（conditions.md V1）: 各変異で selftest（--quick）を回し、名指しの門が赤で、ほかに赤になる門が
確かめた一覧（ALSO）と完全に一致することを確かめる（全部を赤にする変異を素通りさせない）。

使い方: python3 -I check_mutations.py <out_dir> <jobs>
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_plan as RPL  # noqa: E402
NAMED = dict(x1="P-NODUP", x2="P-DIFF", x3="P-DRIFT", x4="P-ORACLE", x5="P-VOL", x6="P-MATCH", x7="P-ID",
             x8="P-SPLIT", x9="P-RULE", x10="P-CRN", x11="P-BAGSPLIT", x12="P-BAGSPLIT")
# 名指しの門のほかに赤になる門（変異を一度回して確かめ、理由を添えた一覧）
ALSO = dict(
    x1=[],
    x2=[],
    x3=[],
    x4=[],
    x5=[],
    x6=[],
    x7=["P-PLANT0"],   # λ = 0 の書き手の記号が土台と変わる
    x8=["P-MATCH"],    # 学習に評価の単位が漏れ、m6 を渡さない sens の run_rep と値が変わる
    x9=[],
    x10=[],
    x11=["P-NODUP"],   # 評価の単位を池から外さないので、同じ書き手の学習の単位と同じ袋のセッションになりうる
    x12=[],
)


def main():
    out, jobs = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    res, ok = {}, True
    for m, gate in NAMED.items():
        p = os.path.join(out, "mut_%s.json" % m)
        cmd = [sys.executable, "-I", "-X", "utf8", os.path.join(HERE, "selftest.py"), p, jobs, "--mut", m, "--quick"]
        subprocess.run(cmd, check=False)
        d = json.load(open(p, encoding="utf-8"))
        red = set(d["red"])
        good = gate in red and red - {gate} == set(ALSO[m])
        ok = ok and good
        res[m] = dict(named=gate, red=sorted(red), expected_also=ALSO[m], ok=good, code_hash=d.get("code_hash"))
        print("%s: %s（赤 %s）" % (m, "通った" if good else "外れた", sorted(red)), flush=True)
    with open(os.path.join(out, "mutations.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(dict(ok=ok, code_hash=RPL.code_hash(), git_head=os.environ.get("GSE_GIT_HEAD"),
                       git_dirty=os.environ.get("GSE_GIT_DIRTY"), mutations=res), f, indent=1)
    print("変異: %s" % ("すべて通った" if ok else "外れたものがある"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
