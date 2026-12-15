#!/usr/bin/env python3
"""Check that the release holds no raw data, no per-writer values of real writers, no secrets and no local paths.

Usage:
  python3 -I tools/check_release.py [--root DIR] [--private DATA_DIR]

The checks are structural: they look for shapes, not for meaning, so a per-writer value written as prose would pass.
Without the options, anyone can run them:
  - files: no raw data by extension and no file over 2 MB, except the files named in ALLOWED_RAW and LARGE_OK (each
    with its reason); every file must be UTF-8 text, or gzip-compressed UTF-8 text for the two synthetic conformance
    files of the kit (their text is searched for identifiers, secrets and paths);
  - identifiers of the shapes the public datasets use for writers (CS1 2019 "S" and three digits, CS1 2021 "Student"
    and digits, CoAuthor worker ids), in any file except where ID_ALLOWED says otherwise (the per-record hashes of the
    kit are keyed by the datasets' public identifiers);
  - containers large enough to be per writer. The smallest panel in the analyses has 9 writers, so a JSON array of 9
    or more entries is reported unless its place is listed in SYNTHETIC (arrays over synthetic writers, replicate
    numbers and lists of categories, each with its reason); a JSON object is reported if it has 30 or more keys, 9 or
    more keys that look like identifiers, or 9 or more keys that count up from 0 or 1, unless listed in BIG_OBJECTS or
    CONSECUTIVE_OK; a Markdown or TeX table of 9 or more rows is reported unless its file is listed in TABLES; the
    allowed CSV files must keep their columns (ids, counts, hashes);
  - CoAuthor session ids (32 hex digits) and e-mail addresses other than the author's;
  - the same identifier and local-path shapes in the file paths;
  - secrets of common shapes (private keys, age secret keys, GitHub, Slack, Google, AWS and API tokens) and local
    paths (/Users/, /home/, C:\\, host names ending in .local);
  - in a git repository: the files are the committed ones (no uncommitted change); the author, committer and
    message of every commit and the ref names and tag messages pass the identifier, secret and local-path checks; and
    every older or deleted file reachable in the history passes the same checks as the files of the work tree.
With --private (for the author, who holds the data), it also searches for each writer identifier of the holdout list
and for the SHA-256 of each identifier (full, or any prefix of 8 or more hex digits), in the contents and names of
the files, the commit messages and the ref names and tag messages.

Exit code: 0 = nothing found / 1 = something found / 2 = usage error, missing root or nothing to check.
"""
import csv
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys

RAW_EXT = {".csv", ".tsv", ".zip", ".gz", ".bz2", ".xz", ".7z", ".zst", ".tar", ".ndjson", ".jsonl", ".parquet",
           ".feather", ".arrow", ".h5", ".hdf5", ".pkl", ".npy", ".npz", ".xls", ".xlsx", ".db", ".sqlite", ".age",
           ".rds", ".sav", ".dta"}
KIT = "papers/per-person-learning/kit/symbols/"
ALLOWED_RAW = {
    # provenance tables at the root, written by the assembly
    "source-commits.tsv", "source.tsv",
    # per-record SHA-256 of the symbol sequences, keyed by the datasets' public identifiers (no symbols, no values)
    KIT + "hashes/coauthor_sha256.csv", KIT + "hashes/cs1_2021_sha256.csv",
    # synthetic key presses (seed 20261107) and the expected symbol traces of the conformance check
    KIT + "conformance/data/inputs.json.gz", KIT + "conformance/data/expected.json.gz",
}
MAX_BYTES = 2 * 1024 * 1024
LARGE_OK = {KIT + "conformance/data/expected.json.gz"}  # the synthetic conformance traces
LARGE_MAX = 10 * 1024 * 1024
GZ_TEXT = {KIT + "conformance/data/inputs.json.gz", KIT + "conformance/data/expected.json.gz"}
PANEL_MIN = 9
BIG = 30
_S1 = r"experiments/20261130-per-person-power-stage1/"
_GAIN = r"analysis/posthoc/attainable-gain/"
SYNTHETIC = [  # (file, place in the JSON, reason); [#] stands for any index, # for any numeric key
    # base P is the parametric generator: its panel and calibration writers are synthetic
    (_S1 + r"results/p/replicates/\d+\.json", r"/values/#", "values over the 17 synthetic writers of one replicate"),
    (_S1 + r"results/p/replicates/\d+\.json", r"/mw",
     "volume multipliers drawn for the synthetic writers of one replicate of the volume null"),
    (_S1 + r"results/p/calibration\.json", r"/n_sessions/(ev|long)", "session counts of the synthetic writers"),
    (_GAIN + r"out_P\.json", r"/writers/[0-9._]+/(i|ii|a_i|grid/#)|/n_(long|eval)_sessions",
     "values over the 20 synthetic calibration writers of base P"),
    # replicate seeds, replicate numbers and grids, on either base (cell keys such as 1_0_15 are base, form and k)
    (_S1 + r"results/summary(_r)?\.json", r"/null/[0-9_]+/(eye_p|pred_median)",
     "one value per negative-control replicate (seed), not per writer"),
    (_S1 + r"results/summary(_r)?\.json", r"/plans/R/unreachable", "replicate numbers of levels not reached"),
    (_S1 + r"results/[pr]/plan\.json", r"/(kept|reused|unreachable)", "replicate numbers of the plan"),
    (_S1 + r"results/provenance_selftest\.json", r"/uncommitted", "file names changed in the work tree at run time"),
    (_GAIN + r"out_[PR]\.json", r"/agrid", "the grid of pseudo-counts"),
    (KIT + r"constants\.json", r"/key_categories/feature", "list of key categories"),
]
BIG_OBJECTS = [  # (file, place, reason)
    (_S1 + r"results/summary(_r)?\.json", r"/groups", "cells of the design (facet, structure, form and k)"),
    (_S1 + r"results/[pr]/plan\.json", r"/seconds", "run time of each replicate"),
    (_GAIN + r"out_P\.json", r"/writers/[0-9._]+/grid", "the 20 synthetic calibration writers of base P"),
]
TABLES = {  # files whose tables of 9 or more rows were read: rows are cells of the designs, settings, checks or
           # manuscript tables, not writers. A table of 9 or more rows anywhere else is reported.
    "README.md",
    "README.ja.md",
    "docs/search-record.md",
    "paper/main.tex",
    "paper/supplement.tex",
    "experiments/20261130-per-person-power-stage1/conditions.md",
    "experiments/20261130-per-person-power-stage1/notes.md",
    "preregistration/conditions-frozen-2026-11-30.md",
    "preregistration/conditions.en.md",
}
ID_ALLOWED = {KIT + "hashes/cs1_2021_sha256.csv": {"cs1-2021-subject"},
              KIT + "hashes/coauthor_sha256.csv": {"coauthor-session"}}
CSV_HEADERS = {  # the allowed CSV files must keep these columns (and only hashes, counts and flags in them)
    KIT + "hashes/coauthor_sha256.csv": "session_id,n_blocks,n_rows,sha256_symbols,sha256_rows,in_analysis",
    KIT + "hashes/cs1_2021_sha256.csv": "subject_assignment,n_blocks,n_rows,sha256_symbols,sha256_rows",
}
CONSECUTIVE_OK = [  # (file, place) of objects keyed by consecutive integers that are not writers
    (_S1 + r"results/[pr]/plan\.json", r"/seconds", "run time of each replicate"),
]
PRIVATE_LISTS = ("landscape/holdout.json",)
# Shapes are assembled at run time so that this file does not match itself.
_D = r"\d"
ID_PATTERNS = {
    "cs1-2019-subject": re.compile(r"(?<![A-Za-z0-9_])S" + _D + "{3}(?![A-Za-z0-9_])"),
    "cs1-2021-subject": re.compile(r"(?<![A-Za-z0-9_])Stu" + "dent" + _D + r"+(?![A-Za-z0-9_])"),
    "coauthor-worker": re.compile(r"(?<![A-Za-z0-9_])A[0-9A-Z]{11,20}(?![A-Za-z0-9_])"),
    "coauthor-session": re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{3" + r"2}(?![0-9a-fA-F])"),
}
ID_KEY = re.compile(r"(?i)(w|s|u|writer|session|student|subject)[_-]?\d+|[0-9a-f]{32}")
SECRET_PATTERNS = {
    "private-key": re.compile("-----BEGIN [A-Z ]*PRIV" + "ATE KEY-----"),
    "age-key": re.compile("AGE-SEC" + "RET-KEY-1[0-9A-Z]{20,}"),
    "github-token": re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{30,}|github_" + r"pat_[A-Za-z0-9_]{30,})\b"),
    "slack-token": re.compile(r"\bxo" + r"x[abprs]-[A-Za-z0-9-]{10,}"),
    "google-key": re.compile(r"\bAI" + r"za[0-9A-Za-z_-]{35}\b"),
    "aws-key": re.compile(r"\bAK" + r"IA[0-9A-Z]{16}\b"),
    "api-token": re.compile(r"\bsk-[A-Za-z0-9_-]{30,}\b"),
}
LOCAL_PATTERNS = {
    "local-path": re.compile(r"/Us" + r"ers/[A-Za-z0-9._-]+|/ho" + r"me/[a-z][a-z0-9._-]+/|[A-Z]:\\" + r"Users"),
    "local-host": re.compile(r"@[A-Za-z0-9-]+\.lo" + r"cal\b"),
    "e-mail": re.compile(r"(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]{1,64}@(?!example\.org\b)(?!" + r"[A-Za-z0-9-]+\.lo" + r"cal\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "local-volume": re.compile(r"/Vol" + r"umes/[A-Za-z0-9._ -]+|[A-Z]:\\\\" + r"Users"),
}
PUBLIC_EMAILS = ("mmiura.network" + "@gmail.com",  # the author's address, as in the manuscript
                 "noreply" + "@anthropic.com")  # the co-author line of the commit messages
TABLE_ROW = re.compile(r"^\s*\|.*\|\s*$|\\\\\s*$")
NUMERIC_KEY = re.compile(r"-?[0-9][0-9.e+-]*|inf")


def listing(root):
    """Files to check: in a git repository the tracked and the untracked-not-ignored files, otherwise all files."""
    inside = subprocess.run(["git", "-C", root, "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if inside.returncode == 0 and os.path.realpath(inside.stdout.strip()) == os.path.realpath(root):
        out = subprocess.run(["git", "-C", root, "ls-files", "-co", "--exclude-standard", "-z"],
                             capture_output=True, check=True).stdout
        return [p.decode() for p in out.split(b"\0") if p], True
    paths = []
    for d, ds, fs in os.walk(root):
        # bytecode caches written while the checks run are ignored, as .gitignore ignores them in a checkout
        ds[:] = sorted(x for x in ds if not (d == root and x == ".git") and x != "__pycache__")
        paths += [os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/") for f in sorted(fs)]
    return paths, False


def _listed(rules, rel, place):
    return any(re.fullmatch(f, rel) and re.fullmatch(p, place) for f, p, _ in rules)


def json_findings(rel, obj, path="", place=""):
    """path: the exact place in the JSON (reported); place: the same with [#] for indices and # for numeric keys."""
    out = []
    if isinstance(obj, dict):
        if len(obj) >= BIG and not _listed(BIG_OBJECTS, rel, place):
            out.append("object with %d keys at %s" % (len(obj), path or "/"))
        keys = [str(k) for k in obj]
        ints = sorted(int(k) for k in keys if re.fullmatch(r"\d+", k))
        run = max((sum(1 for j in range(i, len(ints)) if ints[j] == ints[i] + (j - i)) for i in range(len(ints))
                   if ints[i] in (0, 1)), default=0)
        if run >= PANEL_MIN and not _listed(BIG_OBJECTS + CONSECUTIVE_OK, rel, place):
            out.append("object keyed by %d consecutive numbers at %s" % (run, path or "/"))
        n_id = sum(1 for k in keys if ID_KEY.fullmatch(k))
        if n_id >= PANEL_MIN:
            out.append("object with %d identifier-like keys at %s" % (n_id, path or "/"))
        for k, v in obj.items():
            k = str(k)
            out += json_findings(rel, v, path + "/" + k, place + "/" + ("#" if NUMERIC_KEY.fullmatch(k) else k))
    elif isinstance(obj, list):
        if len(obj) >= PANEL_MIN and not _listed(SYNTHETIC, rel, place):
            out.append("array of %d entries at %s" % (len(obj), path or "/"))
        for i, v in enumerate(obj):
            out += json_findings(rel, v, "%s[%d]" % (path, i), place + "[#]")
    return out


def longest_table(text):
    best = run = 0
    for line in text.splitlines():
        run = run + 1 if TABLE_ROW.search(line) else 0
        best = max(best, run)
    return best


def private_needles(data_dir):
    """Writer identifiers of the holdout and skip lists (values and keys), and the SHA-256 of each."""
    ids, missing = set(), []
    for rel in PRIVATE_LISTS:
        p = os.path.join(data_dir, rel)
        if not os.path.exists(p):
            missing.append(rel)
            continue
        with open(p, encoding="utf-8") as fh:
            stack = [json.load(fh)]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                stack += list(x.values())
                if len(x) >= PANEL_MIN:  # a map keyed by ids; small objects are the lists' structure (dataset, year)
                    ids.update(str(k) for k in x)
            elif isinstance(x, list):
                stack += x
            elif isinstance(x, (str, int)) and not isinstance(x, bool):
                ids.add(str(x))
    if "landscape/holdout.json" in missing:
        print("landscape/holdout.json not found under %s" % data_dir, file=sys.stderr)
        sys.exit(2)
    for rel in missing:
        print("note: private list not found, not searched: %s" % rel)
    words = {i for i in ids if len(i) >= 4 and not i.isdigit()}  # numeric ids are covered by the container checks
    hashes = {hashlib.sha256(i.encode()).hexdigest() for i in ids}
    print("private lists: %d identifiers searched, with their SHA-256" % len(words))
    if not words:
        print("private lists hold no identifier", file=sys.stderr)
        sys.exit(2)
    return words, hashes


def text_findings(text, label, allowed=()):
    found = []
    for e in PUBLIC_EMAILS:
        text = text.replace(e, "")
    for name, pat in list(ID_PATTERNS.items()) + list(SECRET_PATTERNS.items()) + list(LOCAL_PATTERNS.items()):
        if name in allowed:
            continue
        n = len(pat.findall(text))
        if n:
            found.append((label, "%s x%d" % (name, n)))
    return found


def needle_findings(text, label, words, hashes):
    found = []
    if words:
        pat = re.compile(r"(?<![A-Za-z0-9])(?:%s)(?![A-Za-z0-9])"
                         % "|".join(re.escape(w) for w in sorted(words, key=len, reverse=True)))
        if pat.search(text):
            found.append((label, "listed id"))
    if hashes:
        prefixes = {h[:8] for h in hashes}
        for t in set(m.lower() for m in re.findall(r"[0-9a-fA-F]{8,64}", text)):
            if t[:8] in prefixes and any(h.startswith(t) for h in hashes):
                found.append((label, "sha256 (or prefix) of a listed id"))
                break
    return found


def csv_findings(rel, text):
    lines = text.splitlines()
    if rel in CSV_HEADERS:
        if not lines or lines[0] != CSV_HEADERS[rel]:
            return ["unexpected columns"]
        n = len(lines[0].split(","))
        bad = [j for j, l in enumerate(lines[1:], 2) if not re.fullmatch(
            r'("[^"]*"|[0-9a-f]{32}),\d+,\d+,[0-9a-f]{64},[0-9a-f]{64}(,[01])?', l) or len(next(csv.reader([l]))) != n]
        return ["row %d is not an id, counts and hashes" % bad[0]] if bad else []
    return []


def check_file(rel, b, words, hashes):
    """Findings for the content b of the file at rel (used for the work tree and for every blob in the history)."""
    found = [("(path) " + rel, w) for _, w in text_findings(rel, rel)]
    found += [("(path) " + rel, w) for _, w in needle_findings(rel, rel, words, hashes)]
    ext = os.path.splitext(rel)[1].lower()
    if ext in RAW_EXT and rel not in ALLOWED_RAW:
        found.append((rel, "raw data extension " + ext))
    cap = LARGE_MAX if rel in LARGE_OK else MAX_BYTES
    if len(b) > cap:
        found.append((rel, "file over %d MB" % (cap // 2 ** 20)))
    if rel in GZ_TEXT:
        try:
            b = gzip.decompress(b)
        except OSError:
            return found + [(rel, "not gzip (content not checkable)")]
    try:
        text = b.decode("utf-8")
    except UnicodeDecodeError:
        return found + [(rel, "not UTF-8 text (content not checkable)")]
    found += text_findings(text, rel, ID_ALLOWED.get(rel, ()))
    found += needle_findings(text, rel, words, hashes)
    if rel in GZ_TEXT:
        return found  # synthetic traces with large arrays by design; tools/verify.sh regenerates and checks them
    if ext == ".csv":
        found += [(rel, w) for w in csv_findings(rel, text)]
    if ext == ".json":
        try:
            found += [(rel, f) for f in json_findings(rel, json.loads(text))]
        except ValueError:
            found.append((rel, "unparsable JSON"))
    if ext in (".md", ".tex") and rel not in TABLES and longest_table(text) >= PANEL_MIN:
        found.append((rel, "table of %d rows" % longest_table(text)))
    return found


def history_findings(root, words, hashes):
    """Every (path, blob) pair of every commit reachable from any ref that is not a file of the work tree: deleted or
    older versions, and older names of a file (a blob whose content is current but whose path was different has its
    path checked)."""
    head = subprocess.run(["git", "-C", root, "ls-files", "-s", "-z"], capture_output=True, check=True).stdout
    current_pairs, current_oids = set(), set()
    for e in head.split(b"\0"):
        if e:
            meta, _, path = e.partition(b"\t")
            oid = meta.split(b" ")[1].decode()
            current_pairs.add((path.decode(), oid))
            current_oids.add(oid)
    commits = subprocess.run(["git", "-C", root, "rev-list", "--all"], capture_output=True, text=True,
                             check=True).stdout.split()
    pairs = set()
    for c in commits:
        tree = subprocess.run(["git", "-C", root, "ls-tree", "-r", "-z", c], capture_output=True, check=True).stdout
        for e in tree.split(b"\0"):
            if not e:
                continue
            meta, _, path = e.partition(b"\t")
            mode, kind, oid = meta.decode().split(" ")
            if kind == "blob":
                pairs.add((path.decode(), oid))
    # every (path, blob) pair is checked as a whole file: the rules depend on the path (extensions, allowed places), so
    # a blob whose content is current is checked again under each older name
    found, n, cache = [], 0, {}
    for path, oid in sorted(pairs - current_pairs):
        n += 1
        if oid not in cache:
            cache[oid] = subprocess.run(["git", "-C", root, "cat-file", "blob", oid], capture_output=True,
                                        check=True).stdout
        label = "(history path) " if oid in current_oids else "(history) "
        found += [(label + rel, w) for rel, w in check_file(path, cache[oid], words, hashes)]
    return found, n


def main(argv):
    root, data_dir = ".", None
    while argv:
        a = argv.pop(0)
        if a == "--root" and argv:
            root = argv.pop(0)
        elif a == "--private" and argv:
            data_dir = argv.pop(0)
        else:
            print(__doc__, file=sys.stderr)
            return 2
    root = os.path.abspath(root)
    if not os.path.isdir(root):
        print("root is not a directory: %s" % root, file=sys.stderr)
        return 2
    words, hashes = private_needles(data_dir) if data_dir else (set(), set())
    paths, in_git = listing(root)
    if not paths:
        print("nothing to check under %s" % root, file=sys.stderr)
        return 2
    found = []
    for rel in paths:
        p = os.path.join(root, rel)
        if os.path.islink(p):
            found.append((rel, "symbolic link"))
            continue
        with open(p, "rb") as fh:
            found += check_file(rel, fh.read(), words, hashes)
    n_hist = 0
    if in_git:
        st = subprocess.run(["git", "-C", root, "status", "--porcelain"], capture_output=True, text=True, check=True)
        if st.stdout.strip():
            found.append(("(git)", "uncommitted changes: the checked files are not the committed ones"))
        log = subprocess.run(["git", "-C", root, "log", "--all", "--format=%an <%ae>%n%cn <%ce>%n%B%n----"],
                             capture_output=True, text=True, check=True).stdout
        found += [(l.replace("(log)", "(git log)"), w) for l, w in text_findings(log, "(log)")]
        found += needle_findings(log, "(git log)", words, hashes)
        refs = subprocess.run(["git", "-C", root, "for-each-ref", "--format=%(refname)%0a%(contents)"],
                              capture_output=True, text=True, check=True).stdout
        found += [("(git refs)", w) for _, w in text_findings(refs, "(refs)")]
        found += [("(git refs)", w) for _, w in needle_findings(refs, "(refs)", words, hashes)]
        hist, n_hist = history_findings(root, words, hashes)
        found += hist
    for rel, what in found:
        print("FOUND %s: %s" % (rel, what))
    print("checked %d files%s%s; %d findings" % (
        len(paths), " and the git history (%d older blobs)" % n_hist if in_git else "",
        " (with the private lists)" if data_dir else "", len(found)))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
