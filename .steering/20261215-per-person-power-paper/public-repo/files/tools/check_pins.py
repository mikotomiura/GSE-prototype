#!/usr/bin/env python3
"""Check that the SHA-256 records of the experiments close inside this release.

Usage: python3 -I -B tools/check_pins.py

1. Each experiment that reuses another experiment's code loads it through a module pinned*.py, which stops when the
   SHA-256 of a loaded script or summary at its exact path differs from the value fixed in its conditions. Every
   pinned*.py is imported here in a fresh process (no data is read; the environment variables that let a pinned
   module only report, or load from elsewhere, are removed); it must import without stopping.
2. Every results/provenance*.json, and each output out_*.json of the post hoc computation under
   analysis/posthoc/attainable-gain/, records the SHA-256 of the files that a computation used, under keys that name
   them in several ways (a path, a path relative to another experiment, a bare file name). For each record:
   - if a file of that name exists in the release, some file of that name must have the recorded SHA-256, either as
     released or with CRLF line ends (the computations run on Windows saw CRLF files), unless KNOWN_LATER lists it;
     provenance files in subdirectories of results/ (other machines, earlier versions) are read too;
   - if no file of that name exists, the name must be listed in OUTSIDE (the data, the holdout list and the pool
     of real sessions kept by the author). Any other missing file fails.
   Records are matched by content, not by path: check 1 is the check of exact paths for the reused code.
3. The preregistration: the frozen conditions (preregistration/conditions-frozen-2026-11-30.md) have the SHA-256 of
   the freezing commit and begin the released conditions.md, and every SHA-256 of the conditions in a provenance file
   is that of an earlier version of the same file (the conditions were only ever extended at the end).
4. Exact paths for the study's own code: every script, run.sh and SEED recorded by a provenance file of the study, and
   the code recorded by each output of the post hoc computation, must match the file at its own path (run.sh as
   released, or the frozen run.sh in preregistration/ for the stages run before addendum 1 added a stage to it).

Needs Python 3 and NumPy (the pinned modules import the fitting code). Exit code 0 only if every check passes.
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KNOWN_LATER = {}  # (provenance file, file name) -> why the released file differs from the recorded SHA-256
OUTSIDE = {  # file name -> why it is not in the release
    "holdout.json": "list of held-out writers (kept by the author, not released)",
    "coauthor.zip": "CoAuthor raw data (public, not redistributed)",
    "bag.pkl": "pool of real sessions built from the CoAuthor data (kept by the author, not released)",
}
OUTSIDE_RE = re.compile(r"metadata_(creative|argumentative)\.csv")  # CoAuthor metadata (public, not redistributed)
UNSAFE_ENV = ("PIN_REPORT_ONLY", "TAU_SCRIPTS", "PYTHONPATH")  # removed before importing (only PYTHONPATH matters here)
HEX = re.compile(r"[0-9a-fA-F]{64}")
FILELIKE = re.compile(r".*\.[A-Za-z0-9]{1,5}$|.*SEED$")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check_imports():
    mods = sorted(glob.glob(os.path.join(ROOT, "experiments", "*", "scripts", "pinned*.py")))
    ok = bool(mods)
    if not mods:
        print("FAIL no pinned*.py found")
    env = {k: v for k, v in os.environ.items() if k not in UNSAFE_ENV}
    for p in mods:
        d, m = os.path.dirname(p), os.path.splitext(os.path.basename(p))[0]
        r = subprocess.run([sys.executable, "-I", "-B", "-c", "import sys; sys.path.insert(0, sys.argv[1]); import " + m, d],
                           capture_output=True, text=True, env=env)
        rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
        if r.returncode == 0:
            print("ok   import %s" % rel)
        else:
            ok = False
            print("FAIL import %s: %s" % (rel, (r.stderr.strip().splitlines() or ["exit %d" % r.returncode])[-1]))
    return ok, len(mods)


def release_files():
    """Released files by name, with the SHA-256 of their bytes as released and with CRLF line ends."""
    by_name = {}
    for d, ds, fs in os.walk(ROOT):
        ds[:] = [x for x in ds if x not in (".git", "__pycache__")]
        for f in fs:
            p = os.path.join(d, f)
            with open(p, "rb") as fh:
                b = fh.read()
            lf = b.replace(b"\r\n", b"\n")
            crlf = lf.replace(b"\n", b"\r\n")
            by_name.setdefault(f, []).append((os.path.relpath(p, ROOT).replace(os.sep, "/"), sha(b), sha(crlf)))
            by_name[f].append((os.path.relpath(p, ROOT).replace(os.sep, "/"), sha(lf), sha(crlf)))
    return by_name


def check_provenance():
    by_name = release_files()
    counts = {"match": 0, "match_crlf": 0, "known_later": 0, "outside": 0}
    bad = []
    provs = sorted(os.path.relpath(p, ROOT).replace(os.sep, "/") for p in glob.glob(os.path.join(ROOT, "experiments", "*", "results", "**",
                                                                            "provenance*.json"), recursive=True))
    # the post hoc computation of the attainable gain records the SHA-256 of its code in its outputs
    provs += sorted(os.path.relpath(p, ROOT).replace(os.sep, "/") for p in glob.glob(os.path.join(ROOT, "analysis", "posthoc",
                                                                             "attainable-gain", "out_*.json")))

    def record(prov, key, v):
        name = re.split(r"[\\/:]", key)[-1]
        v = v.lower()
        files = by_name.get(name)
        if not files:
            if name in OUTSIDE or OUTSIDE_RE.fullmatch(name):
                counts["outside"] += 1
            else:
                bad.append((prov, key, "no file of this name in the release, and the name is not listed as outside"))
            return
        if any(v == h for _, h, _ in files):
            counts["match"] += 1
        elif any(v == c for _, _, c in files):
            counts["match_crlf"] += 1
        elif (prov, name) in KNOWN_LATER:
            counts["known_later"] += 1
            print("note %s: %s was edited later: %s" % (prov, name, KNOWN_LATER[(prov, name)]))
        else:
            bad.append((prov, key, "no released file of this name has the recorded SHA-256 (%s)"
                        % ", ".join(p for p, _, _ in files)))

    def walk(o, prov):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, str) and HEX.fullmatch(v) and FILELIKE.fullmatch(k):
                    record(prov, k, v)
                walk(v, prov)
        elif isinstance(o, list):
            for v in o:
                walk(v, prov)

    for prov in provs:
        with open(os.path.join(ROOT, prov), encoding="utf-8") as fh:
            walk(json.load(fh), prov)
    for prov, k, why in bad:
        print("FAIL %s records %s: %s" % (prov, k, why))
    print("provenance: %d files, %s, failures %d"
          % (len(provs), ", ".join("%s %d" % kv for kv in counts.items()), len(bad)))
    return not bad and counts["match"] > 0 and len(provs) > 0


STAGE1 = os.path.join(ROOT, "experiments", "20261130-per-person-power-stage1")
FROZEN = os.path.join(ROOT, "preregistration", "conditions-frozen-2026-11-30.md")
FROZEN_SHA256 = "9ec43d1a6585e1b84e6be9ea3bbd0dc8f2a03a0e6fea831ac644c9bdf8bc85cb"  # commit 0ed30750 of the development repository


# The self-test and the mutation tests were run, by design, before the freeze (the freezing commit appended their
# results to the conditions). Every other stage must have run under the frozen conditions or a later version.
BEFORE_FREEZE = {"provenance_selftest.json"}


def check_conditions():
    """The conditions were only ever extended at the end. The frozen version must have its recorded SHA-256 and be a
    byte prefix of the released conditions.md; every SHA-256 of the conditions recorded in a provenance file must be
    that of a prefix of the released file that ends at a line end (an earlier version)."""
    with open(os.path.join(STAGE1, "conditions.md"), "rb") as fh:
        final = fh.read()
    with open(FROZEN, "rb") as fh:
        frozen = fh.read()
    ok = True
    if sha(frozen) != FROZEN_SHA256:
        print("FAIL the frozen conditions do not have the SHA-256 of commit 0ed30750")
        ok = False
    if not final.startswith(frozen):
        print("FAIL the released conditions.md does not begin with the frozen conditions")
        ok = False
    versions = {sha(final[:i + 1]): i + 1 for i, c in enumerate(final) if c == 0x0A}
    versions[sha(final)] = len(final)
    provs = sorted(glob.glob(os.path.join(STAGE1, "results", "**", "provenance*.json"), recursive=True))
    n = 0
    for p in provs:
        with open(p, encoding="utf-8") as fh:
            v = json.load(fh).get("conditions")
        if v is None:
            continue
        v = v.lower()
        n += 1
        rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
        if v not in versions:
            print("FAIL %s records conditions %s..., which is no earlier version of conditions.md" % (rel, v[:12]))
            ok = False
        else:
            L = versions[v]
            if L < len(frozen) and os.path.basename(p) not in BEFORE_FREEZE:
                print("FAIL %s ran under a version of the conditions before the freeze (first %d bytes)" % (rel, L))
                ok = False
                continue
            what = ("the frozen version" if L == len(frozen) else "the released version" if L == len(final) else
                    "a version before the freeze (first %d bytes), allowed for this stage" % L if L < len(frozen) else
                    "a version after the freeze (first %d bytes)" % L)
            print("ok   %s: conditions = %s" % (rel, what))
    if n == 0:
        print("FAIL no provenance file records the conditions")
        ok = False
    return ok


GAIN = os.path.join(ROOT, "analysis", "posthoc", "attainable-gain")


def check_exact_paths():
    """Check 2 matches records by file name anywhere in the release. For the study's own code the place is known, so
    each record must also match the file at that exact path: the scripts, run.sh and SEED recorded by every provenance
    file of the study, and the code recorded by each output of the post hoc computation (attain.py next to it, the
    other scripts in the study's scripts/)."""
    def same(path, v):
        if not os.path.isfile(path):
            return False
        with open(path, "rb") as fh:
            b = fh.read()
        lf = b.replace(b"\r\n", b"\n")
        return v.lower() in (sha(b), sha(lf), sha(lf.replace(b"\n", b"\r\n")))

    def plain(name):  # a record names a file, not a path: no separator, no parent, not absolute
        return bool(name) and "/" not in name and "\\" not in name and name not in (".", "..") and ":" not in name

    ok, n = True, 0
    checks = []
    for p in sorted(glob.glob(os.path.join(STAGE1, "results", "**", "provenance*.json"), recursive=True)):
        with open(p, encoding="utf-8") as fh:
            d = json.load(fh)
        rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
        for name, v in (d.get("scripts") or {}).items():
            if not plain(name):
                print("FAIL %s records a script by a path, not a file name: %r" % (rel, name))
                ok = False
                continue
            checks.append((rel, os.path.join(STAGE1, "scripts", name), v))
        if d.get("run_sh"):
            # addendum 1 added the stage plan-r-v2 to run.sh; the stages run before it recorded the frozen run.sh
            frozen_run = os.path.join(ROOT, "preregistration", "run-frozen-2026-11-30.sh")
            checks.append((rel, os.path.join(STAGE1, "run.sh") if same(os.path.join(STAGE1, "run.sh"), d["run_sh"])
                           else frozen_run, d["run_sh"]))
        if d.get("seed_file"):
            checks.append((rel, os.path.join(STAGE1, "SEED"), d["seed_file"]))
    for p in sorted(glob.glob(os.path.join(GAIN, "out_*.json"))):
        with open(p, encoding="utf-8") as fh:
            d = json.load(fh)
        rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
        for name, v in (d.get("code_sha256") or {}).items():
            if not plain(name):
                print("FAIL %s records code by a path, not a file name: %r" % (rel, name))
                ok = False
                continue
            where = GAIN if name == "attain.py" else os.path.join(STAGE1, "scripts")
            checks.append((rel, os.path.join(where, name), v))
    for rel, path, v in checks:
        n += 1
        if not same(path, v):
            ok = False
            print("FAIL %s records %s, which differs at that path"
                  % (rel, os.path.relpath(path, ROOT).replace(os.sep, "/")))
    print("exact paths: %d records checked" % n)
    return ok and n > 0


def main():
    ok1, n = check_imports()
    ok2a = check_provenance()
    ok2b = check_exact_paths()
    ok2 = ok2a and ok2b
    ok3 = check_conditions()
    print("pinned modules: %d imported%s" % (n, "" if ok1 else " (some failed)"))
    return 0 if ok1 and ok2 and ok3 else 1


if __name__ == "__main__":
    sys.exit(main())
