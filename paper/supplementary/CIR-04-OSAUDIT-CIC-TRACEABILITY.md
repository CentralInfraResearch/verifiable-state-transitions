# CIR-04 osaudit and CIC traceability boundary

This note records what the two validation layers establish for the current
repository state. It does not claim that either layer independently reproduces
the historical WP4 experiment.

## osaudit layer

- `numbers.derive` binds the scoped manuscript/PDF occurrences for the WP4
  reported check count and archive metrics to named fields in
  `results/wp4-acceptance-summary.json`.
- `results --inputs` checks the digests of the committed summary manifest and
  C002 claim used by the projection.
- `results --rerun` reruns the deterministic projection and compares its output
  with the committed result file.
- These checks establish consistency among those committed records. They do
  not verify the unavailable raw ZIP bytes in a clean public clone or establish
  the truth of the historical run.

## CIC layer

- `tools/validate.py` verifies claim/evidence references, local artifact
  presence, schemas, and the digest declared in each evidence record.
- This validates repository-local integrity and reference resolution. It does
  not interpret a prose rationale or prove that every paper number semantically
  matches the underlying evidence.

## Combined interpretation

The two layers are complementary: osaudit checks document-to-summary numeric
consistency and result provenance; CIC checks its own research-record and local
artifact integrity. The public summary retains the exact historical source
revision, run/artifact IDs, archive digest, claim digest, harness digest, and
verification-log member digest. The raw acceptance archive remains outside the
repository. Therefore no original experiment rerun or public raw-artifact
reproduction is claimed.

The 17 value means 17 required-package checks passed; it does not mean all 17
packages were accepted. The retained summary reports 15 `ACCEPTED` and 2
expected `NOT_ACCEPTED` verdicts. Four full-acceptance packages cover the
two-schema-family by two-verdict matrix.

## Gate 4 thresholds

The Monperrus protocol's empirical correspondence threshold and the project’s
internal 100% traceability target are separate criteria. The osaudit mappings
cover all numeric WP4 assertions currently configured in the English PDF and
Markdown. This is a document-to-summary mapping, not a clean-clone rerun of the
raw historical acceptance artifact. The internal target must therefore be
reported separately from the protocol's minimum and must not be inferred from
an osaudit exit code alone.
