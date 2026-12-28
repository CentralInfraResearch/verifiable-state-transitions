# CIR-04 manuscript and audit

`manuscript.md` is the English source for CIR-04 manuscript v0.13. The
repository's `manuscript-en.pdf` is the English PDF included in the archived
v0.13 publication package at DOI
[10.5281/zenodo.25687641](https://doi.org/10.5281/zenodo.25687641). Its SHA-256
is recorded in `manuscript-en.pdf.sha256` and checked by the Research Integrity
workflow.

`osaudit.toml` maps manuscript and PDF number occurrences to their documented
sources. The CI checks use osaudit from the reviewed, exact upstream commit
recorded in `.github/workflows/research-integrity.yml`; the audit is a
traceability check and does not constitute scientific review or validate the
truth of the cited evidence.
