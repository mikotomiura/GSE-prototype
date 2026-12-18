"""Criterion (b): precedent counts per journal, 2024-01-01..2026-12-31, via OpenAlex.
The API key is read from a file and never printed."""
import json, sys, time, urllib.parse, urllib.request

KEY = open("C:/openalex/key.txt.txt", encoding="utf-8").read().strip()
BASE = "https://api.openalex.org"

JOURNALS = {
    "IST": "Information and Software Technology",
    "SCP": "Science of Computer Programming",
    "IJHCS": "International Journal of Human-Computer Studies",
    "SQJ": "Software Quality Journal",
    "JSEP": "Journal of Software: Evolution and Process",
    "SPE": "Software: Practice and Experience",
    "TSE": "IEEE Transactions on Software Engineering",
    "TOSEM": "ACM Transactions on Software Engineering and Methodology",
    "IEEESW": "IEEE Software",
    "JSERD": "Journal of Software Engineering Research and Development",
    "IwC": "Interacting with Computers",
    "BIT": "Behaviour & Information Technology",
    "ASE": "Automated Software Engineering",
    "Prog": "The Art, Science, and Engineering of Programming",
    "EMSE(ref)": "Empirical Software Engineering",
    "JSS(ref)": "Journal of Systems and Software",
}

# title.search queries (OpenAlex boolean syntax inside title.search)
QUERIES = {
    "debug": "debugging",
    "help": "(help OR \"help-seeking\" OR \"information seeking\" OR \"information needs\")",
    "dev_obs": "developers AND (observational OR observe OR \"think-aloud\" OR \"field study\" OR \"eye tracking\" OR behavior OR behaviour)",
    "replic": "(replication OR reanalysis OR \"re-analysis\" OR reproduction OR \"secondary analysis\")",
    "validity": "(\"construct validity\" OR measurement OR \"threats to validity\" OR \"research methods\" OR metascience)",
}
DATE = "from_publication_date:2024-01-01,to_publication_date:2026-12-31,type:article"


def get(path, params):
    params = dict(params, api_key=KEY)
    url = f"{BASE}{path}?{urllib.parse.urlencode(params)}"
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            err = str(e).replace(KEY, "***")
            time.sleep(2 + attempt * 3)
    raise RuntimeError(f"failed {path}: {err}")


def source_id(name):
    js = get("/sources", {"search": name, "per-page": 5})
    for s in js["results"]:
        if s["display_name"].lower().replace("&", "and") == name.lower().replace("&", "and"):
            return s["id"].rsplit("/", 1)[1], s["display_name"], s.get("issn_l")
    s = js["results"][0]
    return s["id"].rsplit("/", 1)[1], s["display_name"] + " (FIRST HIT, not exact)", s.get("issn_l")


out = {}
for key, name in JOURNALS.items():
    sid, disp, issn = source_id(name)
    base_filter = f"primary_location.source.id:{sid},{DATE}"
    total = get("/works", {"filter": base_filter, "per-page": 1})["meta"]["count"]
    row = {"source_id": sid, "display_name": disp, "issn_l": issn, "total_articles": total, "q": {}}
    for qk, q in QUERIES.items():
        js = get("/works", {"filter": f"{base_filter},title.search:{q}", "per-page": 4,
                            "select": "title,doi,publication_year"})
        row["q"][qk] = {"count": js["meta"]["count"],
                        "examples": [(w["publication_year"], w["title"], w["doi"]) for w in js["results"]]}
    out[key] = row
    print(key, disp, total, {k: v["count"] for k, v in row["q"].items()}, flush=True)

json.dump({"queries": QUERIES, "date_filter": DATE, "results": out},
          open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
