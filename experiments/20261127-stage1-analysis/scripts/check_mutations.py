"""変異で自己検査が赤になるか。どれか 1 つでも緑のままなら終了コード 1。

usage: python3 -I check_mutations.py
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MUTANTS = ("q2thr", "delibmissing", "wilsonlo", "h2each", "h2refutefirst", "noties", "h3floor", "poolall", "h4bwide",
           "cardafter0", "nocarddrop", "e1persist0", "e1anyresume", "cutoff0", "endpoint", "meanloss", "nocommitcheck", "prehandspan",
           # 判断 69
           "h1floor", "h1nonote", "h2poolall", "h3poolall", "readh1", "cfgseed", "a7nohalf", "cardbefore0", "cardwhole",
           "cardnoclose", "segmax",
           # 判断 72〜76（2026-11-30）
           "progneg", "awaynone", "oldpos", "h2floorall", "h2one", "h3floorall", "h3one", "h3focus", "e8inb",
           "nofloorgate", "j1floor0")


def main():
    bad = []
    for m in MUTANTS:
        env = dict(os.environ, S1_ANALYSIS_MUTATE=m)
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "selftest.py")], env=env,
                           capture_output=True, text=True)
        red = r.returncode != 0 and "SELFTEST FAIL" in r.stdout
        fails = [ln[5:] for ln in r.stdout.splitlines() if ln.startswith("FAIL ")]
        print(("red   " if red else "GREEN ") + m + ("  <- " + " / ".join(fails[:3]) if fails else ""), flush=True)
        if not red:
            bad.append(m)
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "selftest.py")], capture_output=True, text=True,
                       env={k: v for k, v in os.environ.items() if k != "S1_ANALYSIS_MUTATE"})
    base_ok = r.returncode == 0 and "SELFTEST PASS" in r.stdout
    print(("green " if base_ok else "RED   ") + "(変異なし)")
    print("MUTATIONS", "PASS" if not bad and base_ok else "FAIL")
    return 0 if not bad and base_ok else 1


if __name__ == "__main__":
    sys.exit(main())
