import sys, re, json
from pypdf import PdfReader

def words(t):
    return len(re.findall(r"\S+", t))

for p in sys.argv[1:]:
    r = PdfReader(p)
    pages = [pg.extract_text() or "" for pg in r.pages]
    full = "\n".join(pages)
    out = {"file": p.split("/")[-1], "pages": len(pages), "total_words": words(full)}
    # abstract start: first "Abstract" ; end of abstract approx at "Keywords" else after Abstract
    m_abs = re.search(r"\bAbstract\b", full)
    m_kw = re.search(r"\bKeywords?\b", full)
    start = m_kw.end() if m_kw and (not m_abs or m_kw.start() > m_abs.start()) and m_kw.start() < 8000 else (m_abs.end() if m_abs else 0)
    # References heading: last standalone line "References"
    refs = [m for m in re.finditer(r"(?m)^\s*References\s*$", full)]
    rend = refs[-1].start() if refs else len(full)
    out["start_char"] = start; out["refs_found"] = bool(refs)
    body = full[start:rend]
    out["body_words"] = words(body)
    # declarations / open practices before references
    decl = [m for m in re.finditer(r"(?m)^\s*(Declarations|Open practices statement|Open Practices Statement|Open practices|Funding|Acknowledg\w+|Author contributions|Data availability|Code availability|Conflict of interest|Competing interests)\b", body)]
    out["decl_heads"] = [(m.group(1), m.start()) for m in decl]
    if decl:
        d0 = min(m.start() for m in decl)
        out["body_words_excl_decl"] = words(body[:d0])
    out["figs"] = len(set(re.findall(r"(?m)^\s*Fig\.\s*(\d+)", full)))
    out["tables"] = len(set(re.findall(r"(?m)^\s*Table\s*(\d+)\b", full)))
    out["supp"] = [m.group(0) for m in re.finditer(r"(?i)[^.\n]*(osf\.io|github\.com|supplementary|zenodo|gitlab)[^.\n]*", full)][:6]
    # headings: numbered or short capitalised lines
    heads = [l.strip() for l in full.split("\n") if re.match(r"^(\d+(\.\d+)*\s+)?[A-Z][A-Za-z ,:&\-/]{2,60}$", l.strip()) and len(l.split()) <= 8 and l.strip() in ("Introduction","Method","Methods","Results","Discussion","Conclusion","Conclusions","Background","Related work","General discussion","Limitations","Abstract","References","Declarations","Open practices statement","Overview","Experiment 1","Experiment 2") ]
    out["heads"] = heads
    print(json.dumps(out, ensure_ascii=True))
