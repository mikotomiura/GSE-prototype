"""Publish the two Zenodo drafts filled on 2026-12-16 (irreversible: files cannot be replaced).

Order: the replication package 25247257, then the preprint 25247276.
Before publishing each, checks that it is still an unpublished draft holding exactly the
expected file with the expected MD5. Stops at the first problem.

The token is read inside this process only and is never printed or written.
All responses (without the token) are saved to zen_publish_out.json next to this script.
Run once. To look at the result again, read zen_publish_out.json; do not run this again.
"""
import json
import pathlib
import sys
import time
import urllib.request

HERE = pathlib.Path(__file__).parent
TOKEN_PATH = pathlib.Path(r"C:\zenodo\zenodo_token.txt")
API = "https://zenodo.org/api"
OUT = HERE / "zen_publish_out.json"

TARGETS = [
    ("package", 25247257, "self-resolution-measure-submission-jss-2026-12-16b.zip",
     "01301d6d75e108788553d7301b554c31"),
    ("preprint", 25247276, "miura-2026-no-help-is-not-solved-preprint.pdf",
     "3e0e6ce09c050a96257034990181ab81"),
]


def _call(method, url, token):
    req = urllib.request.Request(url, data=b"" if method == "POST" else None, method=method)
    req.add_unredirected_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            txt = r.read()
            return r.status, (json.loads(txt) if txt else None)
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode(errors="replace")[:2000]}


def get(url, token):
    for i in range(4):
        st, res = _call("GET", url, token)
        if st not in (502, 503, 504):
            return st, res
        time.sleep(15 * (i + 1))
    return st, res


def main():
    if OUT.exists():
        sys.exit(f"{OUT} already exists: this script was already run. Read that file instead.")
    token = TOKEN_PATH.read_text(encoding="utf-8").strip()
    log = {}
    for key, dep_id, fname, md5 in TARGETS:
        e = log.setdefault(key, {})
        st, dep = get(f"{API}/deposit/depositions/{dep_id}", token)
        files = [(f.get("filename"), f.get("checksum")) for f in (dep or {}).get("files", [])]
        e["check"] = {"status": st, "submitted": (dep or {}).get("submitted"), "files": files}
        OUT.write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")
        if st != 200 or dep.get("submitted") or files != [(fname, md5)]:
            sys.exit(f"{key}: check failed (HTTP {st}); nothing published for this one.")
        st, pub = _call("POST", f"{API}/deposit/depositions/{dep_id}/actions/publish", token)
        e["publish"] = {"status": st, "state": (pub or {}).get("state"),
                        "submitted": (pub or {}).get("submitted"), "doi": (pub or {}).get("doi"),
                        "record_url": ((pub or {}).get("links") or {}).get("record_html")}
        if st != 202:
            e["publish"]["body"] = pub
        OUT.write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")
        if st != 202:
            sys.exit(f"{key}: publish returned HTTP {st}. Check the draft before doing anything else.")
    print(json.dumps(log, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
