#!/usr/bin/env python3
"""TMLR の補足に付ける匿名の ZIP を、公開 repo のタグ（git の履歴なし）から作る（判断 12・2026-12-04）。

使い方: python3 -I make_anon_zip.py <公開 repo の checkout> <タグ> <出力の zip>
  1. git archive <タグ> を頂のフォルダ code/ に展開する（repo の名は GitHub で検索できるので使わない）。
  2. 外す: README.ja.md・CITATION.cff・.zenodo.json（著者名・ORCID・URL）、paper/ の原稿（main.tex・supplement.tex・
     build.sh・BUILD.md。著者欄があり、原稿は投稿の PDF で出す。図の値 paper/figdata/ と references.bib は残す）。
  3. 書き換える（どれもちょうど 1 回当たること）: README.md（著者名・DOI と URL・別の公開物へのリンク・引用の段・
     原稿の版の呼び名）、LICENSE-MIT と LICENSE-docs の著作権者、tools/check_release.py の著者のアドレス、
     ロゴの <title> と、それを描く tools/readme_media.py の同じ文字列。
  4. 残りに著者を示す語が無いことを確かめてから zip にする（100 MB 未満）。
GSE・gse-replay の名と SHA-256 は残す（研究者の選択・2026-12-04）。
v1.3.0（2026-12-25）: README の引用の段の DOI を v1.3.0 の 25628972 に替え、著者を示す語に 25628972 を足した（判断 49）。
終了コード: 0 = 作った / 1 = 置き換えの前提が違う・語が残った / 2 = 使い方
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

if len(sys.argv) != 4:
    print(__doc__, file=sys.stderr)
    sys.exit(2)
repo, tag, out_zip = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3])

tmp = tempfile.mkdtemp()
root = os.path.join(tmp, "code")
os.makedirs(root)
tar = subprocess.run(["git", "-C", repo, "archive", "--format=tar", tag], capture_output=True, check=True).stdout
subprocess.run(["tar", "-x", "-C", root], input=tar, check=True)

for rel in ("README.ja.md", "CITATION.cff", ".zenodo.json", "paper/main.tex", "paper/supplement.tex",
            "paper/build.sh", "paper/BUILD.md"):
    os.remove(os.path.join(root, rel))


def edit(rel, pairs):
    p = os.path.join(root, rel)
    s = open(p, encoding="utf-8").read()
    for a, b in pairs:
        if s.count(a) != 1:
            sys.exit("[anon] %s: expected once (%d): %s" % (rel, s.count(a), a[:70]))
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)


DOI_BADGE = re.compile(r'  <a href="https://doi\.org/10\.5281/zenodo\.\d+"><img alt="DOI [^"]+" src="[^"]+"></a>\n')
p = os.path.join(root, "README.md")
s = open(p, encoding="utf-8").read()
s, n = DOI_BADGE.subn("", s)
if n != 1:
    sys.exit("[anon] README.md: DOI badge not found once")
s = s.replace("Online Resource 1, S8", "appendix, S8").replace("Online Resource 1 (S3)", "appendix (S3)")
open(p, "w", encoding="utf-8").write(s)
edit("README.md", [
    ('<p align="center"><b>English</b> | <a href="README.ja.md">日本語</a></p>\n',
     "> **Anonymized copy for review.** Author names, links to the public repository and its archive, the citation "
     "files, the Japanese README and the LaTeX sources of the manuscript are removed, and the git history is not "
     "included. Everything else is the released code and records, file for file, except the license holders, the "
     "author's address in `tools/check_release.py` and the title of `docs/media/logo.svg` (and of the script that "
     "draws it). `tools/verify.sh` needs a git repository: run `git init -q && git add -A && git commit -qm copy` "
     "in this directory first.\n"),
    ("against stronger comparisons* (Mikoto Miura). It holds", "against stronger comparisons*. It holds"),
    ("and the LaTeX sources of the manuscript and its supplement (Online Resource 1).",
     "and the figure data of the manuscript."),
    ("paper/                LaTeX sources of the manuscript and Online Resource 1, figure data (paper/BUILD.md)",
     "paper/                figure data of the manuscript and the bibliography"),
    ("""tool `gse-replay` (SHA-256 `26cae610…33bb3`), whose source is released with the estimator in
[stall-runup-equivalence](https://github.com/mikotomiura/stall-runup-equivalence)
(doi:[10.5281/zenodo.24026278](https://doi.org/10.5281/zenodo.24026278)); the run scripts expect it at""",
     """tool `gse-replay` (SHA-256 `26cae610…33bb3`), whose source is released with the estimator in a separate public
archive (link withheld for anonymous review); the run scripts expect it at"""),
    ("""Please cite the archive (doi:[10.5281/zenodo.25628972](https://doi.org/10.5281/zenodo.25628972); `CITATION.cff`) and
the manuscript. Code""", """The citation of the archive is withheld for anonymous review. Code"""),
    ("- **Files that differ from the development copy:** in `paper/supplement.tex` two header comment lines are shortened\n"
     "  and an empty header line is left in place; in the self-tests",
     "- **Files that differ from the development copy:** in the self-tests"),
])
edit("LICENSE-MIT", [("Copyright (c) 2026 Mikoto Miura", "Copyright (c) 2026 the authors (anonymized for review)")])
edit("LICENSE-docs", [("Copyright (c) 2026 Mikoto Miura", "Copyright (c) 2026 the authors (anonymized for review)"),
                      ("README.md, README.ja.md, CITATION.cff, .zenodo.json, gse-commits.tsv,", "README.md, gse-commits.tsv,"),
                      ("paper/ (the manuscript sources and\npaper/figdata/)", "paper/ (paper/figdata/ and the\nbibliography)")])
edit("tools/check_release.py", [('PUBLIC_EMAILS = ("mmiura.network" + "@gmail.com",  # the author\'s address, as in the manuscript\n'
                                  '                 "noreply" + "@anthropic.com")  # the co-author line of the commit messages\n',
                                  'PUBLIC_EMAILS = ("noreply" + "@anthropic.com",)  # the co-author line of the commit messages\n')])
# 書き換えの後もタプルであること（1 要素の括弧式は文字列になり、検査が 1 文字ずつ消してしまう）
_ns = {}
exec(re.search(r"^PUBLIC_EMAILS = .*$", open(os.path.join(root, "tools/check_release.py"), encoding="utf-8").read(), re.M).group(0), _ns)
assert isinstance(_ns["PUBLIC_EMAILS"], tuple), "PUBLIC_EMAILS must stay a tuple"
edit("tools/readme_media.py", [("'<title>per-person-keystroke-models</title>'", "'<title>logo</title>'")])
edit("docs/media/logo.svg", [("<title>per-person-keystroke-models</title>", "<title>logo</title>")])

# 著者を示す語が残っていないこと
BAD = re.compile(r"Miura|mikotomiura|三浦|尊統|Mikoto|0009-0000-4196-0508|mmiura|Hiroshima|広島|Independent Researcher|"
                 r"stall-runup-equivalence|24026278|24395569|24395568|24817852|25333608|25628972|per-person-keystroke-models|github\.com|"
                 r"zenodo\.org|johnd|SDS02|MacBook", re.I)
hits = []
for d, _, fs in os.walk(root):
    for f in fs:
        fp = os.path.join(d, f)
        b = open(fp, "rb").read()
        if f.endswith((".gz", ".gif")):
            continue
        t = b.decode("utf-8", "replace")
        for m in BAD.finditer(t):
            hits.append("%s: %s" % (os.path.relpath(fp, root), m.group(0)))
if hits:
    print("\n".join(hits[:50]), file=sys.stderr)
    sys.exit("[anon] identifying words remain: %d" % len(hits))

if os.path.exists(out_zip):
    os.remove(out_zip)
with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
    for d, ds, fs in os.walk(tmp):
        ds.sort()
        for f in sorted(fs):
            fp = os.path.join(d, f)
            zi = zipfile.ZipInfo(os.path.relpath(fp, tmp), date_time=(2026, 12, 4, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = (0o755 if os.access(fp, os.X_OK) else 0o644) << 16
            z.writestr(zi, open(fp, "rb").read())
size = os.path.getsize(out_zip)
assert size < 100 * 1024 * 1024
n = sum(len(fs) for _, _, fs in os.walk(root))
shutil.rmtree(tmp)
print("[anon] wrote %s: %d files, %.1f MB" % (out_zip, n, size / 1e6))
