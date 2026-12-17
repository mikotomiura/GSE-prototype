"""基準 C（同じ種類の論文の数）を OpenAlex で数える（venue-fit-v2.md 第 4 節の式・5630a038 で固定）。

使い方: python -I count_c.py <出力dir> [--wait-until HH:MM]
- --wait-until を付けると、日本時間のその時刻まで待ってから引く（無料の枠が 9 時に戻るため）。
- 429 なら 10 分おきに 6 回まで引き直す。
- 検索語は一般の語だけ。原稿の文と数値は入れない。
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))
KEY_FILES = ["C:/openalex/key.txt", "C:/openalex/key.txt.txt"]  # 研究者が作った無料の鍵（表示しない・記録に残さない）


def api_key():
    for path in KEY_FILES:
        try:
            with open(path, encoding="utf-8-sig") as fh:
                return fh.read().strip() or None
        except FileNotFoundError:
            continue
    return None
BASE = "https://api.openalex.org"
FROM, TO = "2022-01-01", "2026-12-31"

PERSON = '("personalized" OR "personalised" OR "person-specific" OR "individualized" OR "idiographic" OR "user-specific" OR "subject-specific" OR "per-user")'
COMPARE = '("pooled" OR "population model" OR "general model" OR "generic model" OR "shared model" OR "nomothetic" OR "one-size-fits-all")'
C1 = f"{PERSON} AND {COMPARE}"
MARKOV = '("hidden Markov" OR "Markov chain")'
LOGS = '("keystroke" OR "typing" OR "log data" OR "clickstream" OR "behavioral sequence" OR "behavioural sequence" OR "intensive longitudinal" OR "experience sampling" OR "ecological momentary")'
C2 = f"{MARKOV} AND {LOGS}"

# (名, OpenAlex の source 検索語, 1 次の篩いの状態)
JOURNALS = [
    ("TMLR", "Transactions on Machine Learning Research", "passed"),
    ("Machine Learning", "Machine Learning", "passed"),
    ("DMLR", "Journal of Data-centric Machine Learning Research", "passed"),
    ("JAIR", "Journal of Artificial Intelligence Research", "passed"),
    ("Statistics and Computing", "Statistics and Computing", "passed"),
    ("Journal of Data Science", "Journal of Data Science", "passed"),
    ("ADAC", "Advances in Data Analysis and Classification", "passed"),
    ("BRM", "Behavior Research Methods", "passed"),
    ("MBR", "Multivariate Behavioral Research", "passed"),
    ("Psychological Methods", "Psychological Methods", "passed"),
    ("BJMSP", "British Journal of Mathematical and Statistical Psychology", "passed"),
    ("Meta-Psychology", "Meta-Psychology", "passed"),
    ("JBDS", "Journal of Behavioral Data Science", "passed"),
    ("JEDM", "Journal of Educational Data Mining", "passed"),
    ("JoWR", "Journal of Writing Research", "passed"),
    ("UMUAI", "User Modeling and User-Adapted Interaction", "reference"),
    ("CHB", "Computers in Human Behavior", "unverified"),
    ("JWA", "Journal of Writing Analytics", "unverified"),
    ("IEEE TLT", "IEEE Transactions on Learning Technologies", "unverified"),
    ("IMWUT", "Proceedings of the ACM on Interactive Mobile Wearable and Ubiquitous Technologies", "unverified"),
    ("TOCHI", "ACM Transactions on Computer-Human Interaction", "unverified"),
    ("IwC", "Interacting with Computers", "unverified"),
    ("BIT", "Behaviour and Information Technology", "unverified"),
    ("IEEE TAC", "IEEE Transactions on Affective Computing", "unverified"),
    ("IEEE TBIOM", "IEEE Transactions on Biometrics Behavior and Identity Science", "unverified"),
    ("Pattern Recognition", "Pattern Recognition", "unverified"),
    ("Pervasive and Mobile Computing", "Pervasive and Mobile Computing", "unverified"),
    ("CSDA", "Computational Statistics & Data Analysis", "unverified"),
    ("SAM", "Statistical Analysis and Data Mining", "unverified"),
    ("JEBS", "Journal of Educational and Behavioral Statistics", "unverified"),
    ("AOAS", "Annals of Applied Statistics", "unverified"),
    ("Computers & Security", "Computers & Security", "unverified"),
    ("Computer Speech & Language", "Computer Speech & Language", "unverified"),
    ("Information Sciences", "Information Sciences", "unverified"),
    ("Stat", "Stat", "unverified"),
    ("RSOS", "Royal Society Open Science", "unverified"),
]


def get(path, params):
    url = f"{BASE}{path}?{urllib.parse.urlencode(params)}"
    headers = {"User-Agent": "venue-count/1.0"}
    key = api_key()
    if key:
        headers["Authorization"] = f"Bearer {key}"
    for attempt in range(7):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 6:
                print(f"429; wait 600s ({attempt + 1}/6)", flush=True)
                time.sleep(600)
                continue
            raise
        except Exception:
            if attempt < 6:
                time.sleep(30)
                continue
            raise


def find_source(query):
    res = get("/sources", {"search": query, "per-page": 5})["results"]
    return [{"id": s["id"].rsplit("/", 1)[-1], "name": s["display_name"], "issn_l": s.get("issn_l"), "works": s.get("works_count")} for s in res]


def count(source_id, search=None, titles=False):
    f = f"primary_location.source.id:{source_id},type:article,from_publication_date:{FROM},to_publication_date:{TO}"
    if search:
        f += f",title_and_abstract.search:{search}"
    params = {"filter": f, "per-page": 50 if titles else 1, "select": "id,title,publication_year,doi"}
    d = get("/works", params)
    out = {"n": d["meta"]["count"]}
    if titles:
        out["items"] = [{"title": w["title"], "year": w["publication_year"], "doi": w.get("doi")} for w in d["results"]]
    return out


def main():
    outdir = sys.argv[1]
    if "--wait-until" in sys.argv:
        hh, mm = map(int, sys.argv[sys.argv.index("--wait-until") + 1].split(":"))
        now = datetime.now(JST)
        target = now.replace(hour=hh, minute=mm, second=0, microsecond=0)
        if target <= now:
            target += timedelta(days=1)
        print(f"waiting until {target.isoformat()}", flush=True)
        time.sleep((target - now).total_seconds())
    started = datetime.now(JST).isoformat()
    rows = []
    for name, q, status in JOURNALS:
        cands = find_source(q)
        src = cands[0] if cands else None
        row = {"journal": name, "status": status, "query": q, "source": src, "candidates": cands}
        if src:
            row["total"] = count(src["id"])["n"]
            row["C1"] = count(src["id"], C1, titles=True)
            row["C2"] = count(src["id"], C2, titles=True)
        rows.append(row)
        print(name, src and src["name"], row.get("total"), row.get("C1", {}).get("n"), row.get("C2", {}).get("n"), flush=True)
    f = f"type:article,from_publication_date:{FROM},to_publication_date:{TO},title_and_abstract.search:{C1}"
    groups = get("/works", {"filter": f, "group_by": "primary_location.source.id"})
    result = {"started_jst": started, "finished_jst": datetime.now(JST).isoformat(), "C1": C1, "C2": C2,
              "range": [FROM, TO], "journals": rows,
              "C1_all_sources_top": groups["group_by"][:60], "C1_all_count": groups["meta"]["count"]}
    with open(f"{outdir}/count_c.json", "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
