# Licensing scope and rights review

Repository: `CentralInfraResearch/verifiable-state-transitions`
Audited base revision: `6f3f3abc9c3cffb2745056ecbb33bfd3758e4536`

## Grants

1. CC-BY-4.0: original research manuscripts and original research writing/data/figures under `paper/`, `experiments/`, `evidence/`, `claims/`, `decisions/`, `limitations/`, `literature/`, and `reviews/`; also original project documentation and repository metadata. This applies only to original expression and data that the project has authority to license. It does not relicense quoted, adapted, or source-owned material.
2. Apache-2.0: original implementation code, tests, schemas, and workflow/configuration code under `tools/`, `tests/`, `schemas/`, `mcp/`, `.github/workflows/`, and `governance/`, where present and where rights are clear.
3. `CITATION.cff` (topic repositories only) identifies the cited manuscript's CC-BY-4.0 license; it does not purport to license all repository contents.

The path groups above are subject to the exact exclusions below. All external content keeps its original terms. No historic commit is rewritten.

## LICENSE-REVIEW-REQUIRED exclusions

- claims/CIR-04-C002.json, claims/CIR-04-C003.json, evidence/CIR-04-E002.json, artifacts/CIR-04-E002-source-pointer.json, evidence/CIR-04-E003.json, artifacts/CIR-04-E003-source-pointer.json, decisions/CIR-04-SUBCLAIM-REVIEW-CRITERIA-001.md — source-derived WP4 results and harness description; LICENSE-REVIEW-REQUIRED pending rights review of mixed-source archive.
- Current files with remaining lines attributed to the unresolved Git identity `Your Name <you@example.com>`; listed exactly below. The commit identity alone does not establish a licensor:
- `.github/workflows/research-integrity.yml` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `.gitignore` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `AI_DISCLOSURE.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `CITATION.cff` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `README.md` pre-existing content: LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed. The new `## Licensing` section appended by this PR is separately authored by the project and falls under CC-BY-4.0.
- `artifacts/README.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `claims/CIR-04-C001.json` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `counterexamples/README.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `decisions/README.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `evidence/README.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `experiments/README.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `limitations/README.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `literature/README.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `paper/README.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `research.json` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `reviews/README.md` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `schemas/claims.schema.json` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `schemas/evidence.schema.json` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `schemas/reviews.schema.json` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `tests/test_gate.py` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.
- `tools/validate.py` — LICENSE-REVIEW-REQUIRED until the historical author identity/rights are confirmed.

## Source and trust boundary

The project licenses only its own eligible contribution. Upstream code/data, platform output, citations, repository pins, and generated artifacts are not treated as first-party merely because they are referenced or processed here. Exact source pins and known licenses are recorded in `THIRD_PARTY_NOTICES.md`. Where the exact historical source tree has no license declaration, the status remains `LICENSE-REVIEW-REQUIRED`.
