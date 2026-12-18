import json, urllib.parse, urllib.request, sys
KEY=open("C:/openalex/key.txt.txt",encoding="utf-8").read().strip()
d=json.load(open("oa_precedent.json",encoding="utf-8"))["results"]
DATE="from_publication_date:2024-01-01,to_publication_date:2026-12-31,type:article"
out={}
for k,row in d.items():
    res={}
    for q in ["developers","developer","programmers","practitioners"]:
        f=f"primary_location.source.id:{row['source_id']},{DATE},title.search:{q}"
        u="https://api.openalex.org/works?"+urllib.parse.urlencode({"filter":f,"per-page":1,"api_key":KEY})
        res[q]=json.load(urllib.request.urlopen(u,timeout=60))["meta"]["count"]
    out[k]=dict(res,total=row["total_articles"])
    print(k,out[k],round(100*(res["developers"]+res["programmers"])/max(1,row["total_articles"]),1),"%",flush=True)
json.dump(out,open("oa_dev.json","w",encoding="utf-8"),indent=1)
