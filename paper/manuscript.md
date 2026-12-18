# Verifiable Semantic State Transitions: Claims, Trust Boundaries, and Pinned-Source Characterization

**CIR-04 · Manuscript v0.13 · 2026-12-14**  
**Research claim:** CIR-04-C001 — proposed  
**Security impact:** not established  
**Review status:** draft; not peer reviewed

## Abstract

This paper examines whether, under explicit trust assumptions, a verifier can check bindings among intent, state, decision, execution, and observation independently of the executor. It separates artifact integrity, execution linkage, signer authenticity, authorization, execution truth, and observation truth: a digest or signature can establish consistency with a commitment under stated assumptions, but does not by itself establish that an observation is accurate or an action was authorized.

The paper describes the relevant data structures at pinned CIC-Relay revision `42c1b2b510028ccc1e286071ff584c0ae639fa75` and reports three bounded, executable characterizations of serialization and root construction at that revision. The controls found (1) a NUL-delimited ProofTrace tuple encoding collision at function level, (2) a manifest version field that does not affect the verification root produced by the tested function, and (3) an empty-string/literal-`∅` alias in a runtime-input root. Positive controls showed that ordinary committed-field changes changed the corresponding hash or root. These are pinned-function observations, not demonstrated vulnerabilities: accepted-object reachability, downstream consumer behavior, and unacceptable security impact were not established. CIR-04-C001 remains proposed; there is no confirmatory security result.

## 1. Introduction and research question

Software execution evidence is useful only when its claims and trust assumptions are explicit. A chain of hashes can make changes detectable relative to committed bytes, while a signature can authenticate a statement relative to a key and trust root. Neither mechanism alone establishes the semantic truth of the statement, the trustworthiness of the observation source, or the authorization of the action being described.

CIR-04 currently characterizes only three serialization/root-construction functions in CIC's ProofTrace and verification-manifest implementation. The broader intent–state–decision–execution–observation chain is a long-term research motivation, not the scope of the present empirical result. The bounded question is:

> At the pinned CIC-Relay revision, what equalities and field-binding behaviors do the selected functions exhibit under controlled inputs, and which trust or contract assumptions remain untested?

The question is intentionally broader than whether a digest recomputes or a signature verifies. A meaningful answer must state which object relationships are checked, which keys and roots are trusted, what is supplied to an offline verifier, and what conclusions remain outside the proof.

The current work is exploratory. It combines source inspection at one pinned revision with bounded function-level serialization controls. It does not evaluate a complete threat model, claim verifier completeness, or establish a security impact.

## 2. Related work

The closest prior-work seed in the current comparison is [in-toto](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias), a software supply-chain framework that records and verifies workflow steps and materials. Its signed layout declares required steps and functionaries; signed link metadata records performed steps, and the verifier checks the observed links against that layout and its key assignments. A substantive comparison with CIC would apply both verifiers to the same artifact history and threat assumptions, then compare detection of a missing step, wrong functionary, altered material, or invalid signature.

CIC's manifest and ProofTrace are implementation-specific objects: the manifest commits to six categories of build evidence, while ProofTrace links ordered execution-step records. This structural difference is not evidence that CIC replaces or improves on in-toto. That conclusion would require a comparative protocol and executed controls.

The existing draft also identifies proof-carrying authorization and attestation formats as comparison areas. It notes that a signed-statement envelope such as DSSE concerns signature representation; the present work has not evaluated it against CIC. The bibliography and threat-model comparison remain preliminary, and no systematic literature review has been completed.

### Accountability, attestation, and authenticated computation are established

The evidence-chain claim must be bounded against systems that already bind actions, actors, and records. PeerReview uses tamper-evident per-node logs and reference-monitor assumptions to detect deviations in distributed systems; its guarantees depend on deterministic actions and trusted monitoring conditions (Haeberlen, Kouznetsov, and Druschel, SOSP 2007, [DOI 10.1145/1294261.1294279](https://doi.org/10.1145/1294261.1294279); [full paper](https://www.cs.cmu.edu/~dga/papers/peerreview-sosp2007.pdf)). in-toto specifies authorized supply-chain steps and verifies signed link metadata and artifact relationships (Torres-Arias et al., USENIX Security 2019, [paper](https://www.usenix.org/system/files/sec19-torres-arias.pdf)). These are strong counterexamples to a generic novelty claim for accountable, signed evidence chains.

RFC 9334’s RATS architecture separates an Attester’s Evidence, a Verifier’s appraisal under policies, and a Relying Party’s appraisal of the resulting Attestation Result; it explicitly relies on trust anchors and verifier/policy assumptions (2023, §§3, 6–7, [RFC 9334](https://www.rfc-editor.org/rfc/rfc9334)). Verifiable computation and authenticated data structures likewise predate CIC: Pantry verifies stateful computations through cryptographic proofs (Braun et al., SOSP 2013, [DOI 10.1145/2517349.2522733](https://doi.org/10.1145/2517349.2522733)); formal authenticated-data-structure work states its collision-resistance assumptions explicitly (Lochbihler and Marić, FMBC 2020, [DOI 10.4230/OASIcs.FMBC.2020.6](https://doi.org/10.4230/OASIcs.FMBC.2020.6)).

Thus the candidate contribution is not the invention of accountability, attestations, Merkle evidence, or verifiable execution. It is a bounded binding model for infrastructure transitions that separately names intent, state, decision, execution, and observation claims and states which verifier and trust assumptions support each link. The recovered WP4 acceptance artifact establishes only the tested integration behavior under its synthetic trust setup and pinned revisions; it does not establish external execution truth or independent trust-domain operation.


### Gap-closure finding: authenticated computation already has mechanized security and correctness proofs

The formal prior art is stronger than hash-chain characterization alone. Gregersen, Agarwal, and Tassarotti give a mechanized Rocq/Iris proof of security and correctness for a library that generates authenticated data structures, including optimized implementations and sound links between handwritten and generated code (CCS 2025, [DOI 10.1145/3719027.3744801](https://doi.org/10.1145/3719027.3744801); [full paper](https://simongregersen.com/papers/2025-authentikit.pdf)). Its verifier guarantee is conditional on collision-resistant hashes and the paper's formal semantics; it concerns proof validity for authenticated operations, not whether an external infrastructure action truly occurred or whether its observation was honest. Together with PeerReview, in-toto, and RATS, this rules out novelty for generic tamper-evident action records, authenticated transitions, or signed evidence chains. The remaining defensible contribution is a source-pinned characterization of which claims the CIC Relay evidence actually supports under explicit trust assumptions—and which claims (notably execution and observation truth) it cannot establish. Any stronger comparative or end-to-end claim requires a separate verifier and matched threat model.

## 3. Method and design

### 3.1 Claims and trust boundaries

The analysis treats the following as distinct verification claims:

1. **Content integrity:** supplied bytes reproduce the declared digests and Merkle roots.
2. **Execution linkage:** an ordered trace links declared source/workflow context with step names, modules, and input/output digests.
3. **Signer authenticity:** a signature validates against an independently supplied trust root and the relevant key assumptions.
4. **Authorization:** the governing policy and decision permit the action.
5. **Execution truth:** the named executor actually performed the represented operation and produced the represented output.
6. **Observation truth:** the recorded observation accurately represents the external state.

The first two can be characterized by recomputation and controlled byte/field mutations. Signer authenticity additionally depends on trust-root and key-custody assumptions. Authorization, execution truth, and observation truth require evidence beyond hash consistency. The study therefore does not collapse these dimensions into a single “verified” outcome.

For this paper, an **independent verifier** would be a separately implemented verification path that does not call the executor’s serialization or hashing helpers, independently obtains the exact object bytes and trust-root inputs, and runs in a separately controlled process. Administrative independence (separate operators, credentials, and infrastructure) is a stronger, distinct property. The present CI overlays are not an independent verifier by this definition: they invoke the function under test in the same pinned source tree. No independent-verifier result is claimed.

### 3.2 Per-control threat and trust assumptions

| Control | Attacker-controlled input in the test | Trusted for this characterization | Not exercised |
|---|---|---|---|
| ProofTrace tuple alias | The two function arguments, including embedded NUL bytes | Pinned function source, test harness, SHA-256 implementation | Constructor/schema acceptance, authenticated object path, consumer impact |
| Manifest version omission | `Version` field while other manifest fields are held constant | Pinned root-builder source and harness | Downstream version validation, accepted signed manifest, policy reinterpretation |
| Empty/null-marker alias | Runtime input string (`""` or literal `∅`) | Pinned leaf/root functions and harness | Schema acceptance, consumer dependence on distinction, end-to-end consequence |

The tests assume the pinned program and harness execute as reported and that SHA-256 behaves as specified; they do not model a compromised runner or key. In each case the test can choose the ambiguous input directly, but it does not establish that an external actor can submit that input to an accepted production object.

### 3.3 Bounded characterization method

Three controls were run against an ephemeral checkout of the exact CIC-Relay source pin. The workflow verified the checkout SHA, copied three test sources into that temporary checkout, and ran them with the existing package suites. The copied tests were untracked CI-only overlays; no file or commit in CentralInfraCore/CIC_Relay was changed.

Each characterization included a positive control in which an ordinary, non-ambiguous committed value changed the relevant hash or root. The tests exercise function-level behavior. They do not submit an object to a production service, exercise an external target, or establish that a higher-level contract accepts every test value.

### 3.4 Interpretation rule

A matching serialization or root is reported as an implementation observation only. To establish a security consequence, further evidence would need to show that the relevant values are accepted under the object contract, reach a consumer, and cause an unacceptable decision or outcome. Where that path is untested, reachability and impact remain unknown.

## 4. Implementation and source basis

At pinned revision `42c1b2b510028ccc1e286071ff584c0ae639fa75`, [`proof_trace.go`](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace.go) defines a ProofTrace containing workflow identity, an optional source digest, ordered step names and module identifiers, input/output hashes, a chain hash, and an injected timestamp. The `ComputeChainHashV1` construction uses a version/domain prefix and raw NUL separators for the source digest, workflow ID, and ordered step tuples `(name, module, inputHash, outputHash)`. The timestamp is caller-injected and is not included in this chain hash. The source also contains an actuation record with request/response digests rather than body contents; a Rust-side record hash is a separate anchor.

The same revision's [verification manifest](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/manifest.go) groups source, build environment, inputs, artifact, validation, and audit into six ordered Merkle subtrees. Named leaves preserve field boundaries; a final root is signed outside the tree to avoid a circular signature dependency. The implementation defines null-marker handling for absent fields and canonical WASM artifact hashing.

These source files establish the described data structures and hashing logic at that revision. They do not establish that a source reference is authentic, that an executor was uncompromised, that a recorded output is true, or that policy authorized an action. A signature authenticates a statement relative to its key and trust chain; it does not make the statement's semantic content true.

## 5. Results and evidence

### 5.1 ProofTrace tuple serialization

In `ComputeChainHashV1`, fields are concatenated with raw NUL separators, and the tested function performs no input validation. The characterization used the distinct argument tuples `(source="source", workflow="flow\\0step")` and `(source="source\\0flow", workflow="step")`. They produced identical serialized bytes and the same SHA-256 chain hash:

`de1b1a33f79a43e829f5f690c3b57fa560969900e0fe7c03ea5439851a4ba5c5`.

The test calculated both preimage byte strings from the pinned layout and checked that the production function returned the SHA-256 of those bytes. This establishes equal serialization, rather than suggesting a SHA-256 collision. An ordinary workflow-change control changed the hash.

The source-digest value in this control was deliberately not a valid Git SHA. Whether these values can enter an accepted ProofTrace through the actual constructors or verifier was not tested. Accepted-object reachability and whether tuple identity is security-relevant under the contract remain unknown.

### 5.2 Manifest version binding

`VerificationManifest.Version` exists, but the tested `BuildVerificationRoot` function does not read it. Otherwise identical Version 1 and Version 2 manifests with the same `source_ref` produced the same root:

`1bcf248aa1766073bfd629d31545423acf7928fdb61fa15541d649f2a565e83c`.

Changing `source_ref` changed the root. Whether a downstream consumer validates or binds the version separately, and whether a version change can cause an unacceptable semantic reinterpretation, were not tested.

### 5.3 Empty value and literal null marker

The pinned `LeafHash` substitutes `NullMarker` for an empty string; the literal marker follows the same byte encoding. Empty and literal-`∅` runtime-input values therefore produced the same root:

`0cf4262e814fb33eed2532e7a54d4e56e7fc7d61c4210507371c43f9a89402e6`.

An ordinary digest-value control changed the root. Whether empty and literal marker have distinct meanings in an accepted manifest contract, and whether a consumer relies on distinguishing them, remain unadjudicated.

### 5.4 Execution record

The pinned-source workflow at [run 49168934482](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168934482), job [151254949073](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168934482/job/151254949073), verified the exact Relay checkout and passed the existing package suites `./core/cabinet`, `./cmd/relay`, and `./pkg/merkle`, together with all three characterization tests and their positive controls. The same controls passed at [run 49169179991](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49169179991).

The final evidence HEAD passed the [targeted pinned-control run 49169365405](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49169365405) and [Research integrity run 49169365421](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49169365421). Manuscript run [49171983311](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49171983311) is a historical check for the preceding manuscript revision, not a CI result for the current text.

The first workflow attempt after introducing the test commands, [run 49168819534](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168819534), was cancelled while command selectors were being corrected. It produced no test result and is neither a failure nor a pass. An earlier local attempt did not run because Go was unavailable in that environment; the pinned CI runs are the executed evidence.

The evidence record contains the exact procedure, observations, hashes, controls, and interpretation boundaries: [CIR-04-SERIALIZATION-CHARACTERIZATION-001](https://github.com/CentralInfraResearch/verifiable-state-transitions/blob/77d652fd5fca7213377074b07926a74b0b83afaa/experiments/evidence/CIR-04-SERIALIZATION-CHARACTERIZATION-001.md).

## Historical evidence integration

The retained 5 December 2026 WP4 acceptance record binds Relay source `c823610fde198107c350ee094e94859bb29671c7`, Engine `109d3e2b57b7b21bef3c5e29e2f2335e422b9860`, Oracle module `a59e0fc473dbc8073dba64c5ba7caf9bf48d69c3`, run `47512320321`, and artifact `15929551250`. It reports PASS for all 17 required packages; four full-acceptance packages cover two schema families by two verdicts (`CONFORMANT` and `DRIFT`), alongside grammar-integrity, missing-evidence, and execution-identity negative controls. The harness launches each `o1verify` check through a separate subprocess call, but every call uses the same verifier implementation in one run context; process separation is not independent verification. Inputs and trust anchors are synthetic/stubbed. The WP4 workflow generated object, receipt, and element-evidence inputs using a Python reference implementation, then byte-compared them with linked Forms output; it did not generate those inputs exclusively through the Forms plus Go path end-to-end. `ACCEPTED` means that the package passed the defined completeness and consistency checks; it does not mean a `DRIFT` state is compliant or that execution/observation truth was independently established. Signatures, trust bundles, mappings, and provider replies were partly synthetic; the result covers four mapped fields and no live OCI or external reproduction. The milestone YAML has `signature: null`: its owner-attributed acceptance statement is not a separately authenticated payload.

The item-level provenance, scope, relation, source revision, deduplication family and limitations are recorded in [the historical evidence dossier](../artifacts/CIR-04-E001-dossier.json). The dossier is an evidence index, not a substitute for the pinned upstream records. Raw upstream SHA-256 values not available in this pass remain marked UNKNOWN.

## 6. Discussion

The three controls show that a source-level hashing or serialization rule can have behaviors that are invisible if review stops at the presence of a hash or a version field. They do not show that those behaviors are exploitable or violate a consumer contract. The distinction matters: equal function-level roots are an observation about the tested function; a vulnerability requires an accepted path and an adverse consequence.

The results also clarify why “verification” should be decomposed. A verifier may correctly establish byte integrity and execution-step linkage while remaining unable to establish that the executor told the truth, that observation sources were reliable, or that an action was authorized. The expected behavior of a pure integrity check on a consistently hashed but false observation is not, by itself, a failure of that check. The contract must state which layer is responsible for that conclusion.

A future comparison with in-toto or other attestation approaches should use the same artifact history, explicit trust assumptions, and an independently defined set of mutations. It should report each verifier's conclusions per claim dimension rather than treating a single pass/fail as a complete security judgment.

## 7. Limitations

This work is limited to source inspection and three bounded function-level characterizations at one pinned CIC-Relay revision. It did not perform an attack, evaluate a production service, or establish end-to-end object reachability for the tested ambiguous values. It did not test downstream version binding, consumer reliance on empty-versus-marker distinction, key compromise, replay protection, freshness, incomplete traces, or observation-source truth.

The tests do not establish verifier completeness against an unstated threat model. The current trust assumptions, key custody, accepted object contracts, and authorization evidence need a more complete threat model and independent verification strategy. The related-work survey is preliminary and not systematic. No same-artifact, same-threat-model comparison with in-toto or another attestation verifier has been executed. The earlier local test attempt was blocked by the absence of Go; successful execution evidence comes from the pinned GitHub Actions runs.

Accordingly, the three serialization hypotheses remain open as impact questions. No vulnerability, security impact, or security assurance has been demonstrated, and CIR-04-C001 remains proposed. There is no confirmatory result.

## 8. Conclusion

At the pinned CIC-Relay revision, the implementation contains a six-category Merkle verification manifest and a separately chained ProofTrace. Three executable controls characterized NUL-delimited tuple encoding, omission of the manifest version from the tested root function, and aliasing between an empty string and the literal null marker. Positive controls confirmed that ordinary committed-field changes altered the relevant digest or root.

These observations are useful for defining the next contract-level tests, but they do not establish accepted-object reachability or security impact. The defensible conclusion is therefore limited: the tested functions exhibit the reported serialization behaviors under the stated inputs. The broader question—whether these behaviors affect a verifier's decision under accepted contracts and explicit trust assumptions—remains open.

## Reproducibility

The integrated WP4 acceptance is pinned to Relay `c823610fde198107c350ee094e94859bb29671c7`, Engine `109d3e2b57b7b21bef3c5e29e2f2335e422b9860`, Oracle module `a59e0fc473dbc8073dba64c5ba7caf9bf48d69c3`, run `47512320321`, and artifact `15929551250`. The recovered 8,664,010-byte ZIP has 607 entries; all 606 files listed in its internal `SHA256SUMS` were recomputed from the ZIP and matched. The outer raw ZIP SHA-256 was also recomputed locally and matched the provider-reported value `8421b9febc8bc83002ce4707b1c4225a4d09b0bf31b9d32cbc4f51397bf1ec0a`. These checks establish integrity relative to retrieved bytes, not run truth or an independent signature. The separate function-level serialization controls use Relay revision `42c1b2b510028ccc1e286071ff584c0ae639fa75`; it is not the WP4 source revision. The milestone has `signature: null`, so its owner-attributed statement is not independently authenticated.

The verifier ran as a separate offline process and checked supplied evidence; it did not independently rerun the evaluator or operate in a separate administrative trust domain. The test provider was deterministic/stubbed rather than a live cloud service. The acceptance controls support only the pinned integration and verifier behavior under its supplied keys, contracts, and inputs. They do not prove execution truth, observation truth, authorization, key-compromise resistance, or general verifier completeness.

## Supplementary Artifacts

The recovered ZIP and its machine-readable [archive manifest](supplementary/CIR-04-WP4-acceptance-archive-manifest.json) provide the run/artifact IDs, three source pins, outer ZIP digest, 607-entry count, and 606/606 internal SHA-256 verification. The local binary archive is not included in this repository and no external immutable deposit is claimed. No archived binary was executed during archive verification.

## References

1. CIC-Relay, `proof_trace.go`, pinned commit `42c1b2b510028ccc1e286071ff584c0ae639fa75`: https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace.go
2. CIC-Relay, `manifest.go`, pinned commit `42c1b2b510028ccc1e286071ff584c0ae639fa75`: https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/manifest.go
3. Torres-Arias et al. “in-toto: Providing farm-to-table guarantees for bits and bytes.” USENIX Security 2019: https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias
4. in-toto specification (versioned release): https://github.com/in-toto/specification/blob/v1.0/in-toto-spec.md
5. CIR-04-SERIALIZATION-CHARACTERIZATION-001, pinned-source characterization evidence at evidence HEAD `77d652fd5fca7213377074b07926a74b0b83afaa`: https://github.com/CentralInfraResearch/verifiable-state-transitions/blob/77d652fd5fca7213377074b07926a74b0b83afaa/experiments/evidence/CIR-04-SERIALIZATION-CHARACTERIZATION-001.md

### Additional literature reviewed

- Torres-Arias, S., et al. (2019). in-toto: Providing farm-to-table guarantees for bits and bytes. *Proceedings of USENIX Security 2019*. https://www.usenix.org/system/files/sec19-torres-arias.pdf.

### Additional literature reviewed

- Haeberlen, A., Kouznetsov, P., & Druschel, P. (2007). PeerReview: Practical Accountability for Distributed Systems. *Proceedings of SOSP 2007*, 175–188. https://doi.org/10.1145/1294261.1294279.
- IETF RATS Working Group. (2023). Remote ATtestation procedureS (RATS) Architecture. RFC 9334. https://doi.org/10.17487/RFC9334.
- Braun, B., et al. (2013). Verifying computations with state. *Proceedings of SOSP 2013*, 341–357. https://doi.org/10.1145/2517349.2522733.
- Lochbihler, A., & Marić, F. (2020). Authenticated Data Structures as Functors in Isabelle/HOL. *FMBC 2020*, Article 6. https://doi.org/10.4230/OASIcs.FMBC.2020.6.
- Gregersen, S. O., Agarwal, C., & Tassarotti, J. (2025). Logical Relations for Formally Verified Authenticated Data Structures. *Proceedings of ACM CCS 2025*. https://doi.org/10.1145/3719027.3744801.

