"""Re-run Q1-Q19 restricted to works published/submitted on or after 2026-11-30.

Queries are parsed verbatim from the existing records (not retyped).
Outputs JSON per query plus a summary TSV.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

WT = "C:/wt/per-person-power-paper"
OUT = sys.argv[1]
SINCE = "2026-11-30"
UA = {"User-Agent": "literature-search-script/1.0"}

rows = {}
card = open(f"{WT}/docs/literature/20261130-identifiability-vs-personalization-recorded-search.md", encoding="utf-8").read()
for m in re.finditer(r"^\| (Q\d+) \| (OpenAlex|arXiv) \| `(.+?)` \| ([^|]+) \|", card, re.M):
    rows[m.group(1)] = (m.group(2), m.group(3), m.group(4).strip())
dec = open(f"{WT}/.steering/20261215-per-person-power-paper/decisions.md", encoding="utf-8").read()
for m in re.finditer(r"^\| (Q\d+) \| `(.+?)` \| ([^|]+) \|", dec, re.M):
    rows[m.group(1)] = ("OpenAlex", m.group(2), m.group(3).strip())

assert sorted(rows, key=lambda k: int(k[1:])) == [f"Q{i}" for i in range(1, 20)], sorted(rows)


def get(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print("retry", attempt, e, file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(url)


def abstract(inv):
    if not inv:
        return ""
    pos = {}
    for w, idx in inv.items():
        for i in idx:
            pos[i] = w
    return " ".join(pos[i] for i in sorted(pos))


summary = []
ONLY = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else None
for q in sorted(rows, key=lambda k: int(k[1:])):
    if ONLY and q not in ONLY:
        continue
    src, expr, old = rows[q]
    if src == "OpenAlex":
        base = "https://api.openalex.org/works?"
        total = json.loads(get(base + urllib.parse.urlencode({"filter": f"title_and_abstract.search:{expr}", "per-page": 1})))["meta"]["count"]
        time.sleep(1)
        params = {"filter": f"title_and_abstract.search:{expr},from_publication_date:{SINCE}", "per-page": 50}
        d = json.loads(get(base + urllib.parse.urlencode(params)))
        new = d["meta"]["count"]
        items = [{"id": w["id"], "doi": w.get("doi"), "title": w.get("title"), "date": w.get("publication_date"),
                  "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
                  "abstract": abstract(w.get("abstract_inverted_index"))} for w in d["results"]]
    else:
        base = "http://export.arxiv.org/api/query?"
        def arx(sq):
            x = get(base + urllib.parse.urlencode({"search_query": sq, "start": 0, "max_results": 50, "sortBy": "submittedDate", "sortOrder": "descending"}))
            return ET.fromstring(x)
        ns = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}
        t = arx(expr)
        total = int(t.find("o:totalResults", ns).text)
        time.sleep(3)
        t2 = arx(f"({expr}) AND submittedDate:[202611300000 TO 202612312359]")
        new = int(t2.find("o:totalResults", ns).text)
        items = [{"id": e.find("a:id", ns).text, "title": " ".join(e.find("a:title", ns).text.split()),
                  "date": e.find("a:published", ns).text[:10],
                  "abstract": " ".join(e.find("a:summary", ns).text.split())} for e in t2.findall("a:entry", ns)]
        time.sleep(3)
    json.dump({"q": q, "source": src, "expr": expr, "old_count": old, "count_now": total, "count_since": new, "items": items},
              open(f"{OUT}/{q}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    summary.append(f"{q}\t{src}\t{old}\t{total}\t{new}\t{len(items)}")
    print(summary[-1], flush=True)
    time.sleep(1)

open(f"{OUT}/summary.tsv", "a", encoding="utf-8").write("q\tsource\told\tnow\tsince\tfetched\n" + "\n".join(summary) + "\n")
