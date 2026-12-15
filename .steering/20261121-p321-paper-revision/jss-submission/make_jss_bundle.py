"""Make the JSS submission bundle from the tagged manuscript (flat folder, one .tex).

Reads paper/ of the extracted tag submission-jss-2026-12-16b (zipcheck2), inlines the
\\input files into main.tex, copies refs.bib, writes highlights.docx with the numbers
expanded, and leaves the build (main.bbl, main.pdf) to Tectonic.
"""
import pathlib
import re
import shutil
import sys

HERE = pathlib.Path(__file__).parent
SRC = HERE / "zipcheck2" / "self-resolution-measure" / "paper"
OUT = HERE / "jss-submission"

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()

main = (SRC / "main-jss.tex").read_text(encoding="utf-8")


def inline(m):
    name = m.group(1)
    body = (SRC / f"{name}.tex").read_text(encoding="utf-8").rstrip("\n")
    return f"%% ---- begin {name}.tex (inlined for submission) ----\n{body}\n%% ---- end {name}.tex ----"


flat, n = re.subn(r"^\\input\{(results|abstract|body|declarations)\}", inline, main, flags=re.M)
left = "\\input{" in flat
if n != 4 or left:
    sys.exit(f"expected 4 inputs, inlined {n}; remaining input present: {left}")
(OUT / "main.tex").write_text(flat, encoding="utf-8", newline="\n")
shutil.copy(SRC / "refs.bib", OUT / "refs.bib")

# Highlights with the numbers expanded (check_frontmatter's own expansion).
sys.path.insert(0, str(SRC))
import check_frontmatter as cf  # noqa: E402

res = cf.results((SRC / "results.tex").read_text(encoding="utf-8"))
items = cf.highlights((SRC / "highlights.tex").read_text(encoding="utf-8"))
plain = [cf.plain(i, res) for i in items]
for p in plain:
    if len(p) > 85:
        sys.exit(f"highlight too long: {len(p)} {p}")
import docx  # noqa: E402

d = docx.Document()
d.add_heading("Highlights", level=1)
for p in plain:
    d.add_paragraph(p, style="List Bullet")
d.save(OUT / "highlights.docx")
(OUT / "highlights.txt").write_text("\n".join(plain) + "\n", encoding="utf-8")
print("ok")
for p in plain:
    print(len(p), p)
