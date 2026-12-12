# Building the manuscript (JEDM)

This directory holds the version of the manuscript for the Journal of Educational Data Mining. It was copied from
`../manuscript` (the version for PoPETs 2027), which is kept unchanged. `main.tex` uses the JEDM LaTeX package (class
`jedm`, BibTeX style `acmtrans`, author-year citations). The package is not part of this directory.

## Obtaining the template

1. Download `2024_08_02_jedm-latex.zip` from the formatting section of the JEDM submission guidelines
   (<https://jedm.educationaldatamining.org/index.php/JEDM/about/submissions>, a Google Drive link).
   The build was checked with the file downloaded on 12 December 2026, with the SHA-256
   `2ee69df4f6835cf223c8c4e368ed1015ed2b6f20d650a838c76b5cab7a7ab043`.
2. Unpack it outside this directory. It holds the directory `2024_08_02_jedm-latex`.

## Building

A TeX distribution with pdfLaTeX and BibTeX is needed. The build was checked with MacTeX on macOS.

    bash build.sh <path to 2024_08_02_jedm-latex> <output directory>

The script writes two PDFs and their logs to the output directory, which must lie outside the directory of the
article: `main.pdf`, the article, and `supplement.pdf`, the supplementary material that holds Appendices A to H
(`supplement.tex`). Each reads the labels of the other (package `xr-hyper`), so references between them carry the
numbers of the other file; tables and figures of the supplement are numbered S1, S2, ... . LaTeX runs without shell escape. The script ends by printing the number of errors, undefined references,
undefined citations and overfull boxes, and the number of BibTeX warnings. References to sections that are not
written yet are reported as undefined.

The manuscript is anonymous for review. To build a version with the authors' names, give a third argument, a file
that holds the author block (one `\author{...}` in the form of the JEDM instructions: name, affiliation, city and
e-mail separated by `\\`), kept outside the repository. Its path may not contain the characters
`% # { } ~ \` or a space. This version is written as `main-authors.pdf` and `supplement-authors.pdf`, so that it does not replace the
anonymous files:

    bash build.sh <path to 2024_08_02_jedm-latex> <output directory> <author file>

## The preprint version

`preprint.tex` holds the same sections as `main.tex` in a plain two-column article layout that needs no template of
a venue and names none (the class `article` and the BibTeX style `abbrvnat` of the TeX distribution). The abstract is
kept in `sections/abstract.tex` and shared by both versions. The preprint carries the authors' names, which are not
part of the repository: give a file kept outside the repository that defines `\ppauthor`, `\ppaffiliation`,
`\ppemail` and `\pporcid`. Its path may not contain the characters `% # { } ~ \` or a space.

    bash build-preprint.sh <output directory> <author file>

The script writes `preprint.pdf` to the output directory, which must lie outside the directory of the article.
