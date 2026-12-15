"""Reserve two Zenodo DOIs as drafts (nothing is published).

1. A new version draft of the replication package record 23029603 (concept 23029602).
2. A new draft for the preprint (publication / preprint).

The token is read inside this process only and is never printed or written.
All responses (without the token) are saved to zen_reserve_out.json next to this script.
Run once. To look at the result again, read zen_reserve_out.json; do not run this again.
"""
import json
import pathlib
import sys
import urllib.request

TOKEN_PATH = pathlib.Path(r"C:\zenodo\zenodo_token.txt")
API = "https://zenodo.org/api"
OLD_RECORD = 23029603
CONCEPT = "23029602"
OUT = pathlib.Path(__file__).with_name("zen_reserve_out.json")

TITLE = ('When "no help" is not "solved": unconsulted shares and unaided resolution '
         'in two public debugging datasets')
CREATOR = {"name": "Miura, Mikoto", "affiliation": "Independent Researcher",
           "orcid": "0009-0000-4196-0508"}


def call(method, url, token, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method=method)
    req.add_unredirected_header("Authorization", f"Bearer {token}")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode(errors="replace")[:2000]}


def main():
    if OUT.exists():
        sys.exit(f"{OUT} already exists: this script was already run. Read that file instead.")
    token = TOKEN_PATH.read_text(encoding="utf-8").strip()
    log = {}

    # Read-only check: no unpublished draft of this concept may exist already.
    st, deps = call("GET", f"{API}/deposit/depositions?status=draft&size=100", token)
    log["check_drafts"] = {"status": st}
    if st != 200:
        OUT.write_text(json.dumps(log, indent=2), encoding="utf-8")
        sys.exit(f"draft listing failed: HTTP {st}")
    same = [d for d in deps if str(d.get("conceptrecid")) == CONCEPT]
    log["check_drafts"]["same_concept"] = [
        {"id": d["id"], "state": d.get("state"), "submitted": d.get("submitted")} for d in same]
    # The listing also returns published records (run 1, 2026-12-16): count unpublished ones only.
    existing = [d["id"] for d in same if not d.get("submitted")]
    log["check_drafts"]["existing_concept_drafts"] = existing
    if existing:
        OUT.write_text(json.dumps(log, indent=2), encoding="utf-8")
        sys.exit(f"a draft of concept {CONCEPT} already exists: {existing}. Nothing created.")

    # 1. New version of the replication package.
    st, nv = call("POST", f"{API}/deposit/depositions/{OLD_RECORD}/actions/newversion", token)
    log["newversion"] = {"status": st}
    if st not in (200, 201):
        log["newversion"]["body"] = nv
        OUT.write_text(json.dumps(log, indent=2), encoding="utf-8")
        sys.exit(f"newversion failed: HTTP {st}")
    draft_url = nv["links"]["latest_draft"]
    st, draft = call("GET", draft_url, token)
    log["package_draft"] = {
        "status": st, "id": draft.get("id"), "conceptrecid": draft.get("conceptrecid"),
        "state": draft.get("state"), "submitted": draft.get("submitted"),
        "prereserve_doi": draft.get("metadata", {}).get("prereserve_doi"),
        "files": [(f.get("filename"), f.get("filesize")) for f in draft.get("files", [])],
        "version": draft.get("metadata", {}).get("version"),
        "publication_date": draft.get("metadata", {}).get("publication_date"),
    }
    OUT.write_text(json.dumps(log, indent=2), encoding="utf-8")

    # 2. Preprint draft.
    body = {"metadata": {
        "upload_type": "publication", "publication_type": "preprint",
        "title": TITLE, "creators": [CREATOR],
        "description": "Preprint. Description to be completed before publication.",
        "access_right": "open", "license": "cc-by-4.0", "prereserve_doi": True,
    }}
    st, pp = call("POST", f"{API}/deposit/depositions", token, body)
    log["preprint_draft"] = {
        "status": st, "id": pp.get("id"), "state": pp.get("state"),
        "submitted": pp.get("submitted"),
        "prereserve_doi": pp.get("metadata", {}).get("prereserve_doi"),
    }
    if st not in (200, 201):
        log["preprint_draft"]["body"] = pp
    OUT.write_text(json.dumps(log, indent=2), encoding="utf-8")
    print(json.dumps(log, indent=2))


if __name__ == "__main__":
    main()
