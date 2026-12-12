#!/usr/bin/env bash
# Build the manuscript with pdfLaTeX and BibTeX.
#
#   bash build.sh <template-dir> <out-dir> [<author-file>]
#
# Two PDFs are written: the article (main.pdf) and the supplementary material with the appendices (supplement.pdf),
# each reading the labels of the other.
#
# <template-dir> is the directory 2024_08_02_jedm-latex of the JEDM LaTeX package (it holds jedm.cls and
# acmtrans.bst); see BUILD.md for where to obtain it. The template is not part
# of this directory. <out-dir> receives main.pdf and the logs; it must lie outside the directory of the article.
# <author-file>, if given, holds the author block (\author, \affiliation and so on) and builds a version with the
# authors' names in place of the anonymous version for review, written as main-authors.pdf. It must lie outside the
# repository (outside the directory of the article when git is not available).
set -euo pipefail

if [ "$#" -ne 2 ] && [ "$#" -ne 3 ]; then
  echo "usage: bash build.sh <template-dir> <out-dir> [<author-file>]" >&2
  exit 2
fi
absolute() { (cd "$1" && pwd -P); }
here=$(absolute "$(dirname "$0")")
root=$(absolute "$here/..")
template=$1
out=$2
authors=${3:-}
if [ -n "$authors" ] && [ ! -f "$authors" ]; then
  echo "build.sh: $authors is not a file" >&2
  exit 2
fi

for f in jedm.cls acmtrans.bst; do
  if [ ! -f "$template/$f" ]; then
    echo "build.sh: $template does not hold $f" >&2
    exit 2
  fi
done
created=0
if [ ! -d "$out" ]; then
  mkdir -p "$out"
  created=1
fi
template=$(absolute "$template")
out=$(absolute "$out")
case "$out/" in
  "$root"/*)
    if [ "$created" = 1 ]; then rmdir "$out"; fi
    echo "build.sh: $out lies inside $root; give an output directory outside it" >&2
    exit 2 ;;
esac

# The directory of the manuscript comes first, before the template directory.
export TEXINPUTS="${here}:${template}:"
export BSTINPUTS="${template}:"
export BIBINPUTS="${here}:"

# The manuscript is read with \input{$here/main.tex}, so its path must not hold characters that TeX reads specially.
case "$here" in
  *[%#{}~\\\ ]*)
    echo "build.sh: the path of the manuscript may not contain % # { } ~ \\ or a space" >&2
    exit 2 ;;
esac

# The output directory is passed to TeX (for the labels of the other file), so it is checked in the same way.
case "$out" in
  *[%#{}~\\\ ]*)
    echo "build.sh: the output directory may not contain % # { } ~ \\ or a space" >&2
    exit 2 ;;
esac

suffix=
authordef=
if [ -n "$authors" ]; then
  authors=$(realpath "$authors")
  repo=$(git -C "$here" rev-parse --show-toplevel 2>/dev/null || echo "$root")
  repo=$(absolute "$repo")
  case "$authors" in
    "$repo"/*)
      echo "build.sh: $authors lies inside $repo; keep the author file outside it" >&2
      exit 2 ;;
    *[%#{}~\\\ ]*)
      echo "build.sh: the path of the author file may not contain % # { } ~ \\ or a space" >&2
      exit 2 ;;
  esac
  suffix=-authors
  authordef="\\def\\authorfile{$authors}"
fi
mainjob=main$suffix
suppjob=supplement$suffix

# latex <job> <file>: one pass. Keep the local paths of included files (such as the licence logo of the template) out
# of the PDF: pdfTeX writes them as PTEX.FileName, which would show the build directory in the anonymous version.
latex() {
  local job=$1 file=$2
  local src="\\pdfsuppressptexinfo=-1 $authordef\\def\\mainaux{$out/$mainjob}\\def\\supplementaux{$out/$suppjob}\\input{$here/$file}"
  if ! pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -jobname="$job" -output-directory="$out" \
      "$src" > "$out/$job.run.log"; then
    echo "build.sh: pdflatex failed; see $out/$job.run.log" >&2
    exit 1
  fi
}
bib() {
  (cd "$out" && bibtex "$1" > "$1.bibtex.log") || [ $? -eq 1 ] || {
    echo "build.sh: bibtex failed; see $out/$1.blg" >&2
    exit 1
  }
}

# One pass of each to write the citations and labels, BibTeX for each, then alternating passes so that each file
# reads the final labels of the other. BibTeX exits with 1 when it only warns; the warnings are counted below.
cd "$here"
rm -f "$out/$mainjob.aux" "$out/$suppjob.aux"
latex "$mainjob" main.tex
latex "$suppjob" supplement.tex
bib "$mainjob"
bib "$suppjob"
for _ in 1 2; do
  latex "$mainjob" main.tex
  latex "$suppjob" supplement.tex
done

for job in "$mainjob" "$suppjob"; do
  log="$out/$job.log"
  echo "$job: $(grep -c '^!' "$log" || true) errors, $(grep -c 'LaTeX Warning: Reference' "$log" || true) undefined references, $(grep -c 'Warning: Citation' "$log" || true) undefined citations, $(grep -c '^Overfull' "$log" || true) overfull boxes"
  echo "bibtex ($job): $(grep -c '^Warning--' "$out/$job.blg" || true) warnings"
done

# The PDFs must not carry local paths (PTEX.FileName or the directories of the build), which would identify the
# authors in the anonymous version. Compressed streams are expanded before searching.
for job in "$mainjob" "$suppjob"; do
python3 -I - "$out/$job.pdf" "$here" "$template" "$out" <<'PY' || exit 1
import re, sys, zlib
pdf, *dirs = sys.argv[1:]
data = open(pdf, "rb").read()
parts = [data]
for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", data, re.S):
    try:
        parts.append(zlib.decompress(m.group(1)))
    except zlib.error:
        pass
needles = [b"PTEX.FileName", b"PTEX.InfoDict"] + [d.encode() for d in dirs]
found = sorted({n.decode() for n in needles for p in parts if n in p})
if found:
    print("build.sh: " + pdf.rsplit("/", 1)[-1] + " holds local information: " + ", ".join(found), file=sys.stderr)
    sys.exit(1)
print("pdf (" + pdf.rsplit("/", 1)[-1] + "): no local paths")
PY
done
