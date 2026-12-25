# JoWR の添え状（下書き・2026-12-24・判断 41 の後。2026-12-25 に UB と判断 48 に合わせて直した）

送るのは研究者（投稿と同意は研究者の明示の許可の後）。2026-12-25 に `@@` の 3 つを判断 49 の答えで埋めた。版の DOI は 2026-12-25 に予約した 10.5281/zenodo.25628972（下書き 25628972・公開は研究者の許可の後）。
規程の要件（jowr-format.md）: 所属を確かめられる形 / 量的な研究では匿名の生データへの入り方 / 既に報告したデータの再分析ならその文献 / 他所で出版・審査中でない旨 / 出版の権利と共著者の承認 / 8,000 語を大きく超えるなら理由。
プレプリントの段落は、編集室への問い合わせ（jowr-preprint-inquiry.md）の返事しだいで直す。

---

Dear Editor,

Please consider the enclosed manuscript, "Per-writer sequence models of keystroke behavior: What remains of the gain against stronger comparisons," for publication in the Journal of Writing Research as a research methods article.

Keystroke logs are used to model writers individually, to describe their writing processes or to tailor support. The manuscript asks what a natural test of such models shows: whether a model fitted to one writer predicts the writer's later sessions better than a model fitted to other writers. Using public keystroke logs of writers composing with a language-model assistant (CoAuthor) and of students writing program code (CS1), it shows that this test can be passed by a wide margin without showing stable differences between writers; a post hoc check on a third dataset, records of the same participants about 28 days apart (UB), repeats the comparison. It gives a procedure for a stronger comparison: the writer's own first-order Markov chain as a cheap check, a shared model whose structure, shrinkage and smoothing are chosen on other writers, and synthetic writers that state what the comparison can detect. Following the journal's description of research methods articles, the introduction and related work state which question of writing research the method serves, the methods section describes the procedure with its default values, and the results illustrate it.

Length and appendix. The main text has about 7,700 words (excluding tables, references and the abstract). The appendix is long (Appendix S1 to S18, 28 pages) because the analyses were exploratory and designed one after another: it keeps the full record of each check, the ledger of decisions made after seeing results, and the construction of the synthetic writers, so that every number in the main text can be traced. The main text is written to be read without the appendix.

Data and code. CoAuthor and CS1 are public (CoAuthor: the public release archive; CS1: the 2021 release, Harvard Dataverse, doi:10.7910/DVN/BVOF7S); the manuscript reports archive hashes and versions in Appendix S3. The UB keystroke dataset (Sun, Çeker & Upadhyaya, 2016) was shared by its authors under a data-use agreement that does not permit redistribution; I therefore cannot make it public, and only aggregate values computed from it are released. Readers can request the dataset from its authors. The analysis code, the symbolization kit, the hashes of the symbol sequences and the aggregate values, including those computed from the UB dataset, are in a public repository: https://github.com/mikotomiura/per-person-keystroke-models (release 1.3.0, archived at https://doi.org/10.5281/zenodo.25628972). These links identify the author and are therefore withheld from the manuscript; for blind review, an anonymized copy of the code made from the same release is enclosed as supplementary files (four zip parts, because of the journal's 5 MB file limit). The manuscript is a reanalysis of these published datasets (Lee et al., 2022; Edwards et al., 2023; Sun et al., 2016); no new data were collected.

An earlier version of this work is available as a preprint (doi:10.5281/zenodo.24402361), which has not been peer reviewed. The manuscript is not published or under consideration elsewhere. I am the sole author and hold the right to publish it. No funding was received and there are no competing interests. The use of generative AI tools is declared in the author note.

Sincerely,
Mikoto Miura
Independent researcher, Hiroshima, Japan
ORCID: https://orcid.org/0009-0000-4196-0508
Email: mmiura.network@gmail.com
