"""venue-fit-v3 の基準 B2（OpenAlex）を数える。式は venue-fit-v3.md 第 4 節（774471eb で固定）。

使い方: python count_c3.py <出力dir>
- C1・C2 は v2 の count_c.py の式をそのまま使う（import する）。C3 を足す。
- C3 は全誌の group_by も引き、打鍵と書く過程の論文が集まる誌を母集団の漏れの確かめに使う。
- 検索語は一般の語だけ。原稿の文と数値は入れない。鍵は count_c.py の api_key() が読む（表示しない）。
"""
import json
import sys
from datetime import datetime

import count_c as v2

C3 = '("keystroke" OR "keystroke logging" OR "keylogging" OR "typing behavior" OR "typing behaviour" OR "writing process" OR "writing processes")'

# (名, OpenAlex の source 検索語)
JOURNALS = [
    ("TMLR", "Transactions on Machine Learning Research"),
    ("Machine Learning", "Machine Learning"),
    ("JAIR", "Journal of Artificial Intelligence Research"),
    ("Statistics and Computing", "Statistics and Computing"),
    ("Journal of Data Science", "Journal of Data Science"),
    ("ADAC", "Advances in Data Analysis and Classification"),
    ("BRM", "Behavior Research Methods"),
    ("Psychological Methods", "Psychological Methods"),
    ("BJMSP", "British Journal of Mathematical and Statistical Psychology"),
    ("Meta-Psychology", "Meta-Psychology"),
    ("JBDS", "Journal of Behavioral Data Science"),
    ("JEDM", "Journal of Educational Data Mining"),
    ("JoWR", "Journal of Writing Research"),
    ("CHB", "Computers in Human Behavior"),
    ("JWA", "Journal of Writing Analytics"),
    ("IEEE TLT", "IEEE Transactions on Learning Technologies"),
    ("IEEE TAC", "IEEE Transactions on Affective Computing"),
    ("IEEE TBIOM", "IEEE Transactions on Biometrics Behavior and Identity Science"),
    ("IwC", "Interacting with Computers"),
    ("BIT", "Behaviour and Information Technology"),
    ("Pervasive and Mobile Computing", "Pervasive and Mobile Computing"),
    ("Computers & Security", "Computers & Security"),
    ("JEBS", "Journal of Educational and Behavioral Statistics"),
    ("Written Communication", "Written Communication"),
    ("Reading and Writing", "Reading and Writing"),
    ("JEM", "Journal of Educational Measurement"),
    ("LSAE", "Large-scale Assessments in Education"),
    ("Behaviormetrika", "Behaviormetrika"),
    ("JLA", "Journal of Learning Analytics"),
    ("IJHCI", "International Journal of Human-Computer Interaction"),
    ("IJHCS", "International Journal of Human-Computer Studies"),
    ("Methodology", "Methodology European Journal of Research Methods for the Behavioral and Social Sciences"),
    ("MBR", "Multivariate Behavioral Research"),
    ("UMUAI", "User Modeling and User-Adapted Interaction"),
]


def main():
    outdir = sys.argv[1]
    started = datetime.now().isoformat()
    rows = []
    for name, q in JOURNALS:
        cands = v2.find_source(q)
        src = cands[0] if cands else None
        row = {"journal": name, "query": q, "source": src, "candidates": cands}
        if src:
            row["total"] = v2.count(src["id"])["n"]
            row["C1"] = v2.count(src["id"], v2.C1, titles=True)
            row["C2"] = v2.count(src["id"], v2.C2, titles=True)
            row["C3"] = v2.count(src["id"], C3, titles=True)
        rows.append(row)
        print(name, "|", src and src["name"], "|", src and src["issn_l"], "|", row.get("total"),
              row.get("C1", {}).get("n"), row.get("C2", {}).get("n"), row.get("C3", {}).get("n"), flush=True)
    groups = {}
    for label, expr in (("C3", C3), ("C3_and_person", f"{C3} AND {v2.PERSON}")):
        f = f"type:article,from_publication_date:{v2.FROM},to_publication_date:{v2.TO},title_and_abstract.search:{expr}"
        g = v2.get("/works", {"filter": f, "group_by": "primary_location.source.id"})
        groups[label] = {"count": g["meta"]["count"], "top": g["group_by"][:60]}
    result = {"started": started, "finished": datetime.now().isoformat(), "C1": v2.C1, "C2": v2.C2, "C3": C3,
              "range": [v2.FROM, v2.TO], "journals": rows, "groups": groups}
    with open(f"{outdir}/count_c3.json", "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
