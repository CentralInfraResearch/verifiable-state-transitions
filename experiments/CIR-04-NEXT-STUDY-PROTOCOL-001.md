# CIR-04 — EVIDENCE-INTEGRATION-001: next-study protocol draft

**State:** draft for review; not preregistered; no experiment authorized or executed.

## Historical evidence and claim boundary

This is stronger than function-level serialization characterization: it is an integrated, bounded acceptance result. It does not prove the full intent-to-observation claim under real-world trust or hostile executor conditions.

## Minimum future study

Freeze threat actors, trusted components and verifier-visible inputs per claim. Replay the retained bundle with an independently implemented verifier, add signer-key compromise/consistent rewrite and observation-forgery controls, then separately test real provider and PKI trust. Do not count the 2026-12-05 run and its artifact/package files as separate trials.

## Required record before execution

- Exact repository, source commit, workflow/run and artifact IDs; preserve raw artifacts and compute SHA-256 from downloaded bytes.
- Freeze eligibility, exclusions, unit of analysis, grouping/deduplication, outcomes and stopping/adjudication rules before seeing new outcomes.
- Separate implementation and integration checks from empirical outcomes and generalization claims.
- Record failed, skipped, timeout, unavailable and UNVERIFIABLE observations; do not silently remove them.
- Treat reruns/retries over the same source population as repeated executions, not new independent units.
- Keep the existing claim status proposed until a separate scientific review and owner decision.

## Open decisions

- Two schemas and four mapped fields only
- Offline acceptance means completeness/consistency of the proof package, not that a DRIFT verdict is conformant
- Does not establish execution truth or observation truth
- No live OCI, production PKI, external verifier or third-party reproduction
- An actor holding the record signing key can consistently rewrite the record accepted by the verifier

Sample size, candidate selection and success thresholds remain unfrozen. This draft must be reviewed and version-pinned before any confirmatory data collection.
