# CIR-04-SERIALIZATION-CHARACTERIZATION-001

**Status:** bounded source characterization; no security impact established  
**CIR-Relay source pin:** `42c1b2b510028ccc1e286071ff584c0ae639fa75`  
**CIR-04-C001:** `proposed`  
**Core repository modified:** no

## Method

The draft PR stores three small Go test sources as `.go.txt`. Its pinned-source workflow copies them into an ephemeral checkout of the exact Relay commit, verifies that checkout SHA, and runs them alongside the three existing package suites. The copied test files are untracked CI-only overlays; no file or commit in CentralInfraCore/CIC_Relay is changed.

The tests characterize function-level behavior. Each includes a positive control where a non-ambiguous committed value changes the digest/root. They do not submit an object to a production service, exercise an external target, or establish that a higher-level contract accepts every test string.

## Observations

| Hypothesis | Exact pinned implementation behavior | Targeted control result | What remains unknown |
|---|---|---|---|
| NUL-delimited ProofTrace tuple | `ComputeChainHashV1` writes source digest, workflow ID, then step fields with raw NUL separators; this function performs no input validation. | **PASS, characterization observed:** tuples `(source="source", workflow="flow\\0step")` and `(source="source\\0flow", workflow="step")` produce the same exact serialized bytes and SHA-256 chain hash `de1b1a33f79a43e829f5f690c3b57fa560969900e0fe7c03ea5439851a4ba5c5`. Ordinary workflow change control changes the hash. | Whether those values can enter an accepted ProofTrace through the actual constructors/verifier and whether tuple identity is security-relevant under the contract. The source-digest test value is deliberately not a valid Git SHA; accepted-object reachability was not tested. |
| Manifest version absent from root | `VerificationManifest.Version` exists, but `BuildVerificationRoot` does not read it. | **PASS, characterization observed:** Version 1 and Version 2 with the same `source_ref` yield root `1bcf248aa1766073bfd629d31545423acf7928fdb61fa15541d649f2a565e83c`. Changing `source_ref` changes the root. | Whether a consumer validates/binds the version separately, and whether version changes can cause an unacceptable semantic reinterpretation. No downstream acceptance path was tested. |
| Empty string aliases literal null marker | `LeafHash` substitutes `NullMarker` for the empty string; the literal marker follows the same byte encoding. | **PASS, characterization observed:** empty and literal `∅` runtime-input values yield root `0cf4262e814fb33eed2532e7a54d4e56e7fc7d61c4210507371c43f9a89402e6`. An ordinary digest value changes the root. | Whether empty and literal marker have distinct meanings in an accepted manifest contract and whether any consumer relies on distinguishing them. |

The NUL control calculates both preimage byte strings from the exact layout in the pinned source and checks that the production function returns SHA-256 of those bytes. This distinguishes equal serialization from a hypothetical SHA-256 collision.

## Execution evidence

The pinned workflow ran at [GitHub Actions run 49168934482](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168934482), job [151254949073](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168934482/job/151254949073), for draft PR #5. It verified the Relay checkout at `42c1b2b510028ccc1e286071ff584c0ae639fa75`, then passed:

- Existing package suites: `./core/cabinet`, `./cmd/relay`, `./pkg/merkle`.
- `TestCIR04NULTupleSerializationCharacterization`.
- `TestCIR04ManifestVersionRootBindingCharacterization`.
- `TestCIR04EmptyVsLiteralNullMarkerCharacterization`.

All three characterization tests and their positive controls passed. They are expected-observation tests, not controls that are expected to fail. The earlier local attempt remains unsuccessful because Go was unavailable locally; the CI run is the executed evidence.

## Execution-attempt history

The first workflow attempt after introducing the test commands, [run 49168819534](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168819534), was cancelled while the command selectors were being corrected; it produced no test result and is not counted as a failure or pass. The corrected controls passed at runs [49168934482](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168934482) and [49169179991](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49169179991). Both verify the same pinned Relay revision and run the same three characterization tests.

## Interpretation boundary

The tests confirm three encoding/root-binding behaviors in the pinned functions. They do **not** by themselves confirm a vulnerability or any security impact. An impact claim would require a source-backed field contract, an accepted end-to-end object or consumer path, and a control showing an unacceptable outcome. None is established here.

No production code was changed. No claim was promoted. The three security hypotheses remain open as impact questions, with their function-level behavior now characterized.
