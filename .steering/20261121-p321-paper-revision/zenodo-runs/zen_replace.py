"""Replace the files of the two Zenodo drafts with the version that has Fig. 1 (nothing is published).

Same procedure as zen_fill.py (run once on 2026-12-16): deletes the files in each draft,
uploads the new ones and sets the metadata again.

- 25247257: new version of the replication package. Removes the files inherited from the
  previous version, uploads the zip of tag submission-jss-2026-12-16, sets the metadata.
- 25247276: preprint. Uploads the PDF, sets the metadata.

The token is read inside this process only and is never printed or written.
All responses (without the token) are saved to zen_fill_out.json next to this script.
Run once. To look at the result again, read zen_fill_out.json; do not run this again.
"""
import hashlib
import json
import pathlib
import sys
import urllib.request

HERE = pathlib.Path(__file__).parent
TOKEN_PATH = pathlib.Path(r"C:\zenodo\zenodo_token.txt")
API = "https://zenodo.org/api"
OUT = HERE / "zen_replace_out.json"

TAG = "submission-jss-2026-12-16b"
PKG_ID, PKG_DOI = 25247257, "10.5281/zenodo.25247257"
PRE_ID, PRE_DOI = 25247276, "10.5281/zenodo.25247276"
ZIP = HERE / "v2" / f"self-resolution-measure-{TAG}.zip"
ZIP_SHA256 = "445678d62b881542fcd7a376bf7f61041ac65090b4f32bca795b90cfe36c5f7e"
PDF = HERE / "v2" / "miura-2026-no-help-is-not-solved-preprint.pdf"
PDF_SHA256 = "defc76c48f353c882f33825e7d4c3b095626b5199345be37aba0bfb684576f9f"
DATE = "2026-12-16"
REPO = "https://github.com/mikotomiura/self-resolution-measure"

TITLE = ('When "no help" is not "solved": unconsulted shares and unaided resolution '
         'in two public debugging datasets')
CREATORS = [{"name": "Miura, Mikoto", "affiliation": "Independent Researcher",
             "orcid": "0009-0000-4196-0508"}]
KEYWORDS = ["Debugging", "Help seeking", "Measurement", "Construct validity",
            "Reanalysis", "Reproducibility"]

PKG_DESC = (
    f"<p>Replication package for the manuscript <em>{TITLE}</em> (revised version, "
    "submitted to the Journal of Systems and Software). The preprint is at "
    f'<a href="https://doi.org/{PRE_DOI}">https://doi.org/{PRE_DOI}</a>.</p>'
    "<p>The package contains the analysis code, the analysis configuration (first committed "
    "before the analysis code and the results; <code>NOTES.md</code> lists which estimates were "
    "known before and the later changes to the analysis), the transcriptions of the tables of "
    "Li and Coblenz (2026) used here, the results (<code>results/metrics.json</code>, "
    "<code>results/report.md</code>), an episode-level table derived from the coding of "
    "Alaboudi and LaToza (<code>results/d1_episodes.csv</code>, CC BY 4.0 with attribution; no "
    "names and no video or repository addresses), a second implementation of the counts "
    "(<code>audit/</code>), the record of the literature search "
    "(<code>supplement/literature-search/</code>) and the LaTeX source of the manuscript. The "
    "coded data of Alaboudi and LaToza (2021, 2023) themselves are not included; "
    "<code>DATA.md</code> lists where to obtain them and their SHA-256 hashes. Once those data "
    "are in place, <code>bash run.sh</code> checks the inputs and reproduces all results, and "
    "<code>bash paper/build.sh</code> rebuilds the manuscript from them.</p>"
    "<p>The earlier version (tag <code>submission-2026-09-29</code>) remains at "
    '<a href="https://doi.org/10.5281/zenodo.23029603">https://doi.org/10.5281/zenodo.23029603</a>.</p>'
    "<p>Licences: the code is released under the Apache License 2.0; the data derived here, "
    "the results, the documentation and the manuscript are released under CC BY 4.0. See "
    "<code>README.md</code>, <code>LICENSE</code> and <code>LICENSE-DATA</code>.</p>"
)

ABSTRACT = "Observational studies of debugging report how often developers consult documentation, the web or other people. The complement of this rate could be read as problems resolved without help. In two public, human-coded datasets of professional debugging, a unit ends not only when fixed but also when the developer stops or postpones, and in one when observation ends. We distinguish an unconsulted share U, an unaided-resolution share A (units resolved during observation without recorded consultation, over all) and an unaided-resolution rate A|R among resolved units. The difference U − A equals the unresolved share times the unconsulted share among unresolved units. In 89 episodes from 11 developers, U exceeded A by 11.2 percentage points (7.9 to 11.2 across eight definitions). Most of the difference is episodes ended with the intention to return later: a shortfall in resolution within the episodes, and the width of a range for eventual unaided resolution. In 17 tasks from 12 developers it was 11.8 points from the tables and 5.9 points with text-described consultations, resting on 2 and 1 tasks not resolved within the study period. In the first dataset, A|R exceeded U by only 3.5 points: two opposite differences largely cancelled. The journal version's consultation figures could not all be reproduced from its shared coding. Our searches found one published instance, outside debugging, reading unrecorded help as no help. We recommend that observational studies, reanalyses and tool evaluations report outcome by consultation, why units ended, and the rule and coding behind each figure."
PRE_DESC = (
    f"<p>{ABSTRACT}</p>"
    "<p>Preprint of a manuscript submitted to the Journal of Systems and Software. Replication "
    f'package: <a href="https://doi.org/{PKG_DOI}">https://doi.org/{PKG_DOI}</a>.</p>'
)


def call(method, url, token, body=None, raw=None, ctype=None):
    # GET is idempotent: retry on gateway errors (run 1 on 2026-12-16 got HTTP 504 on the first GET).
    if method == "GET":
        import time
        for i in range(4):
            st, res = _call(method, url, token, body, raw, ctype)
            if st not in (502, 503, 504):
                return st, res
            time.sleep(15 * (i + 1))
        return st, res
    return _call(method, url, token, body, raw, ctype)


def _call(method, url, token, body=None, raw=None, ctype=None):
    data = raw if raw is not None else (None if body is None else json.dumps(body).encode())
    req = urllib.request.Request(url, data=data, method=method)
    req.add_unredirected_header("Authorization", f"Bearer {token}")
    if data is not None:
        req.add_header("Content-Type", ctype or "application/json")
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            txt = r.read()
            return r.status, (json.loads(txt) if txt else None)
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode(errors="replace")[:2000]}


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def save(log):
    OUT.write_text(json.dumps(log, indent=2, ensure_ascii=False), encoding="utf-8")


def fill(token, dep_id, path, meta_update, log, key):
    entry = log.setdefault(key, {})
    st, dep = call("GET", f"{API}/deposit/depositions/{dep_id}", token)
    entry["get"] = {"status": st, "state": (dep or {}).get("state"),
                    "submitted": (dep or {}).get("submitted")}
    if st != 200 or dep.get("submitted"):
        save(log)
        sys.exit(f"{key}: draft {dep_id} not available as an unpublished draft (HTTP {st})")
    # Remove inherited / earlier files.
    entry["deleted"] = []
    for f in dep.get("files", []):
        st, _ = call("DELETE", f"{API}/deposit/depositions/{dep_id}/files/{f['id']}", token)
        entry["deleted"].append({"filename": f.get("filename"), "status": st})
        if st not in (200, 204):
            save(log)
            sys.exit(f"{key}: deleting {f.get('filename')} failed: HTTP {st}")
    # Upload.
    bucket = dep["links"]["bucket"]
    st, up = call("PUT", f"{bucket}/{path.name}", token, raw=path.read_bytes(),
                  ctype="application/octet-stream")
    entry["upload"] = {"status": st, "key": (up or {}).get("key"), "size": (up or {}).get("size"),
                       "checksum": (up or {}).get("checksum")}
    save(log)
    if st not in (200, 201):
        sys.exit(f"{key}: upload failed: HTTP {st}")
    # Metadata: start from the current metadata so the reserved DOI is kept.
    meta = dict(dep["metadata"])
    meta.update(meta_update)
    st, upd = call("PUT", f"{API}/deposit/depositions/{dep_id}", token, body={"metadata": meta})
    m = (upd or {}).get("metadata", {})
    entry["metadata"] = {"status": st, "title": m.get("title"), "version": m.get("version"),
                         "publication_date": m.get("publication_date"),
                         "upload_type": m.get("upload_type"),
                         "publication_type": m.get("publication_type"),
                         "prereserve_doi": m.get("prereserve_doi"),
                         "related_identifiers": m.get("related_identifiers")}
    if st != 200:
        entry["metadata"]["body"] = upd
    save(log)
    if st != 200:
        sys.exit(f"{key}: metadata update failed: HTTP {st}")


def main():
    if OUT.exists():
        sys.exit(f"{OUT} already exists: this script was already run. Read that file instead.")
    for p, h in ((ZIP, ZIP_SHA256), (PDF, PDF_SHA256)):
        if sha256(p) != h:
            sys.exit(f"{p.name}: SHA-256 differs from the verified file. Nothing done.")
    token = TOKEN_PATH.read_text(encoding="utf-8").strip()
    log = {}

    fill(token, PKG_ID, ZIP, {
        "upload_type": "dataset", "title": f'Replication package for "{TITLE}"',
        "creators": CREATORS, "description": PKG_DESC, "version": TAG,
        "publication_date": DATE, "access_right": "open", "license": "cc-by-4.0",
        "keywords": KEYWORDS,
        "related_identifiers": [
            {"identifier": REPO, "relation": "isSupplementTo", "resource_type": "software",
             "scheme": "url"},
            {"identifier": f"{REPO}/tree/{TAG}", "relation": "isSupplementTo",
             "resource_type": "software", "scheme": "url"},
            {"identifier": PRE_DOI, "relation": "isSupplementTo",
             "resource_type": "publication-preprint", "scheme": "doi"},
        ],
    }, log, "package")

    fill(token, PRE_ID, PDF, {
        "upload_type": "publication", "publication_type": "preprint", "title": TITLE,
        "creators": CREATORS, "description": PRE_DESC, "version": "1",
        "publication_date": DATE, "access_right": "open", "license": "cc-by-4.0",
        "keywords": KEYWORDS,
        "related_identifiers": [
            {"identifier": PKG_DOI, "relation": "isSupplementedBy", "resource_type": "dataset",
             "scheme": "doi"},
        ],
    }, log, "preprint")

    print(json.dumps(log, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
