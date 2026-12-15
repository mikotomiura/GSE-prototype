"""条件の追記 1（版 2・判断 23）: 土台 R の plan-r を、予算の上限と削りなしで最後まで回す。

run_plan.py（コードのハッシュの対象・CORE）は変えない。run_plan.run の budget の引数だけを、ここに固定した値で渡す
（コマンドラインでは変えない）。このファイルは CORE に入らないので、較正・帰無の門・済んだ複製のコードのハッシュは
版 1 と同じで、済んだ複製はそのまま引き継ぐ（plan.json の budget_hours にこの値が残る）。
予算は「実質の上限なし」として 10,000 時間に置く（D7 の削りと停止は、この値では掛からない）。

使い方: python3 -I run_plan_r_v2.py <R_OUT> <jobs> --bag <bag.pkl> --run-id <id>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_plan as RP  # noqa: E402

BUDGET_V2_H = 10000.0


def main():
    a = sys.argv[1:]

    def opt(name):
        i = a.index(name)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    bag = opt("--bag")
    run_id = opt("--run-id")
    out, jobs = a[0], int(a[1])
    RP.run("R", out, jobs, bag, run_id, budget=BUDGET_V2_H)


if __name__ == "__main__":
    main()
