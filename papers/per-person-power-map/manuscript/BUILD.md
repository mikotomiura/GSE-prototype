# Building the manuscript

The manuscript (`main.tex`) and the supplement (`supplement.tex`) use the Springer Nature LaTeX template with the APA
reference style (class `sn-jnl`, option `sn-apa`, BibTeX style `sn-apacite`). The template is not part of this
directory: its files carry their own terms (the class file states the LaTeX Project Public License), and they are
obtained from the publisher.

## Obtaining the template

1. Download the journal article template package from the LaTeX author support page of Springer Nature
   (<https://www.springernature.com/gp/authors/campaigns/latex-author-support>, "Download the journal article
   template package"). The build was checked with the package of December 2024, a ZIP file of 901,814 bytes with
   the SHA-256 `812e76dcaa9c28dc1bff1fb6065d51729b67d4ea140552a05088317414a3ecae`.
2. Unpack it outside this directory. It holds the directory `sn-article-template`, with `sn-jnl.cls` and the
   directory `bst`.

## Building

A TeX distribution with pdfLaTeX and BibTeX is needed; the packages that the class and the preamble load (among
them `apacite`, `longtable`, `multirow`, `lmodern` and `pgfplots`) are part of the usual distributions. The build was
checked with MiKTeX 25.12 on Windows.

    bash build.sh <path to sn-article-template> <output directory>

The script writes `main.pdf`, `supplement.pdf` and the logs to the output directory and leaves the sources
untouched; both directories may be given as relative paths, and the output directory must lie outside this directory.
LaTeX runs without shell escape. The script ends by printing, for each document, the number of errors, of undefined
references and citations, of overfull boxes and of floats too large for the page, and the number of BibTeX warnings.

The tables of the supplement in `generated/` were written from the frozen replicate aggregates by the table scripts
released with the code.

## Submission

    bash build.sh <template-dir> <out-dir> --submission

also builds `main-submission.pdf` in the layout that the journal asks for (double spaced, 1-inch margins, the page
number in the upper right corner); the public `main.pdf` keeps the layout of the template. The title page with the
corresponding author's postal address and telephone number is `submission/title-page.tex`: copy it outside the
repository, fill in the two marked fields, build the copy with `pdflatex`, and upload it to the submission system
only, so that the address and the telephone number are never published with the sources.
