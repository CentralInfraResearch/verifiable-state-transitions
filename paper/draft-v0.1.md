# CIR-04 — Verifiable Semantic State Transitions

**Working manuscript v0.6 · 2026-12-13**  
**Claim:** CIR-04-C001, proposed. **Security impact results:** not established. **Not peer reviewed.**

## Abstract

This proposal asks whether, under explicit trust assumptions, a verifier can check bindings among intent, state, decision, execution, and observation independently of the executor. The central methodological distinction is between artifact integrity and truth: a valid digest or signature can establish that bytes match a commitment under stated keys, but does not by itself establish that an observation is accurate or an action was authorized. The draft threat model distinguishes the verification claims, and a bounded pinned-source test pass has characterized three serialization behaviors. No end-to-end security impact or complete security evaluation has been demonstrated.

## Research question

Under explicit trust assumptions, can a verifier check the binding of intent, state, decision, execution, and observation independently of the executor?

## Proposed evaluation

The repository identifies threat model, trust boundaries, offline verification, and negative cases as required scope. Before testing, a protocol should define:
- actors, keys, trusted roots, and compromise assumptions;
- the exact objects and links being verified;
- what an offline verifier can and cannot conclude;
- adversarial mutations and expected rejection behavior;
- separation of integrity, provenance, authorization, execution, and truth claims;
- independent implementations or test vectors for verification.

The listed prior-art seeds—in-toto, proof-carrying authorization, and attestations—have not yet been expanded into a verified bibliography or systematic comparison.

## Evidence available

CIR-04-C001 remains proposed. The draft links the pinned-source controls and a bounded serialization characterization run. No attack or end-to-end negative-control result is reported, and no security assurance claim is made.

## Limitations and next work

A verifier's success under a narrow test set does not prove completeness against an unstated threat model. The next step is to adjudicate whether the characterized inputs are reachable under accepted object contracts and whether omitted version binding or empty-marker equivalence changes a consumer decision. Any follow-up control must target that concrete contract; function-level hash equality alone does not establish impact.


## Source-survey addendum (v0.2 · 2026-12-13)

### Existing CIC implementation evidence

At public CIC-Relay commit [42c1b2b, proof_trace.go](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace.go), a ProofTrace records workflow identity, an optional source digest, ordered step names/modules and input/output hashes, a chain hash, and an injected timestamp. The chain-hash format uses a version/domain prefix and binds the source digest and workflow ID. The same revision's [verification manifest](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/manifest.go) groups source, build environment, inputs, artifact, validation, and audit fields into a Merkle root. These files establish implemented data structures and hashing logic at that revision; they do not establish that observations are true, keys are uncompromised, or an action was authorized. The trust assumptions and verifier behavior still require separate evaluation.

### Initial related work (not a systematic review)

[in-toto](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias) is a published software supply-chain framework for recording and verifying steps and materials across a workflow. It is close prior art for actor/step provenance and verification. The comparison should identify which bindings CIC's ProofTrace adds or omits, and compare the verifier's conclusions under an explicit threat model. A matching digest or valid signature is an integrity/provenance statement under key assumptions; it is not a proof of the truth of an observation or the legitimacy of the policy that authorized an action.

The bibliography and threat-model comparison are preliminary. No attack evaluation or security claim is made in this addendum.


## v0.3 — Implementation-level mechanism analysis

### Two commitments with different scopes

At pinned CIC-Relay revision `42c1b2b510028ccc1e286071ff584c0ae639fa75`, the build manifest commits to six ordered categories: source, build environment, declared inputs, artifact, validation, and audit. Each category is a Merkle subtree; named leaves preserve field boundaries, and a final root is signed outside the tree to avoid a circular signature dependency. The [manifest implementation](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/manifest.go) also defines null-marker handling for absent fields and canonical WASM artifact hashing.

The execution ProofTrace uses a separate chain construction. In `ComputeChainHashV1`, a version prefix and NUL separators domain-separate the source digest, workflow ID, and ordered step tuples `(name, module, inputHash, outputHash)`. A caller injects the timestamp; it is not part of this chain hash. The [ProofTrace source](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace.go) further shows an actuation record carrying request/response digests rather than body contents, with a Rust-side record hash available as a separate anchor.

These structures bind bytes and declared provenance under explicit hash and key assumptions. They do not independently establish that a source reference is authentic, that an observed output is true, that an executor was uncompromised, or that the governing policy authorized the action. A signature authenticates a statement relative to its key and trust chain; it does not make the statement's semantic content true.

### Verification boundary and threat-model questions

The implementation suggests a layered verification argument:

1. **Content integrity:** recompute canonical digests and Merkle roots from the supplied manifest.
2. **Execution linkage:** verify that the ordered trace chain starts from the declared source/workflow context and links each step's input and output digests.
3. **Signer trust:** validate the external signature against an independently supplied trust root.
4. **Semantic truth and authorization:** require evidence outside the hash chain, including trustworthy observation and policy decision records.

The first three layers can be tested with byte mutation, field substitution, step reordering, wrong source/workflow anchors, malformed encodings, and invalid signer chains. The fourth needs a threat model and independent evidence; a passing digest test cannot stand in for it. Current source inspection establishes implementation structure, while the research claim still needs adversarial evaluation and an explicit account of key custody, replay, incomplete traces, and untrusted observation sources. CIR-04-C001 remains proposed.


## v0.4 — Verification semantics, worked mutation, and related systems

### A concrete integrity argument

The pinned CIC-Relay manifest orders six subtrees—source, build environment, inputs, artifact, validation, and audit—and hashes named leaves into a root. ProofTrace separately chains a workflow/source anchor with ordered step tuples containing names, module identifiers, and input/output digests. A verifier can recompute these commitments from supplied bytes and reject a changed leaf or reordered step.

For example, changing one recorded step output while leaving the old chain root and signature untouched should fail recomputation or signature verification. That negative control tests integrity binding. It does not show that the recorded output was actually produced by the named module: a compromised executor could sign a false statement, and a verifier that trusts the same compromised key would still accept its authorship. Nor does a valid trace show that policy authorized the action unless the policy decision itself is bound and independently checked.

The current implementation thus supports a layered claim: hash consistency; linkage among declared steps; signer authenticity relative to a supplied trust root; and, only with additional evidence, semantic truth and authorization. These layers must not be collapsed into a single “verified” boolean in the research measures.

### Comparison with in-toto and attestation formats

The in-toto framework uses a signed layout to declare required supply-chain steps and functionaries, and signed link metadata to record each performed step. Its verifier checks whether the observed links satisfy the declared layout and key assignments ([Torres-Arias et al., USENIX Security 2019](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias)). This is close prior art for workflow-step provenance and verification. A meaningful comparison should test the same artifact history and threat assumptions through both verifiers, then report which missing step, wrong functionary, altered material, or invalid signature each detects.

CIC's current manifest and ProofTrace should not be described as replacing in-toto. The manifest's six-part content commitment and the trace's execution chain are implementation-specific objects; their practical distinction must be shown against an explicit comparison protocol. Signed statement formats such as DSSE define an envelope/signature representation; they do not themselves define whether a particular workflow was authorized or whether an observation is true.

### What existing code and test artifacts can establish

The pinned source files establish the serialization and hash construction described above. Existing repository CI and conformance tests show that the stated test suite ran successfully at particular revisions. Without a frozen threat model, independent verifier, and adversarial corpus, they do not establish verifier completeness, resistance to compromised signing infrastructure, replay protection, freshness, or truth of observations.

The next evaluation should bind each threat to an oracle and artifact: byte substitution, omitted/reordered step, wrong source anchor, stale but valid signature, untrusted key, partial trace, and a truthful digest over a false observation. The final case is expected to pass a pure integrity check; correctly identifying that boundary is itself a test of the verifier's stated contract. CIR-04-C001 remains proposed.

**References:** [CIC-Relay pinned ProofTrace](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace.go); [pinned verification manifest](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/manifest.go); [in-toto USENIX Security 2019 paper](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias); [in-toto specification](https://github.com/in-toto/specification/blob/master/in-toto-spec.md).


## v0.5 — Bounded serialization characterization at a pinned revision

At CIC-Relay commit `42c1b2b510028ccc1e286071ff584c0ae639fa75`, three bounded tests characterized the hash inputs without changing the CentralInfraCore repository:

1. **ProofTrace tuple encoding.** `ComputeChainHashV1` concatenates source digest, workflow ID, and step fields with raw NUL separators. Two distinct raw argument tuples produced identical serialized bytes and chain hash in the function-level control. The test's source-digest value was intentionally not a valid Git SHA; accepted-object reachability was not tested.
2. **Manifest version.** `BuildVerificationRoot` did not read the `Version` field: otherwise identical Version 1 and Version 2 manifests produced the same root. Whether a consumer validates version separately remains untested.
3. **Empty-value marker.** An empty runtime-input value and literal `∅` produced the same root because the leaf encoder substitutes the marker for empty strings. The manifest contract's semantic distinction between those values remains unadjudicated.

The controls first ran in [CIR-04 pinned-source CI run 49168934482](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49168934482) after verifying the exact Relay source pin. The final evidence HEAD also passed the [targeted pinned-control run 49169365405](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49169365405) and [Research integrity run 49169365421](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49169365421). Each characterization included a positive control showing that an ordinary committed-field change changes the hash/root.

These observations establish behavior of the pinned functions, not a vulnerability. We did not demonstrate accepted-object reachability for the NUL tuple, downstream version confusion, or a contract violation caused by empty/marker aliasing. Accordingly, the security consequences of all three hypotheses remain open, CIR-04-C001 remains proposed, and no security assurance or claim promotion follows from these tests.

Evidence details and exact reproduction controls: [CIR-04-SERIALIZATION-CHARACTERIZATION-001](https://github.com/CentralInfraResearch/verifiable-state-transitions/blob/77d652fd5fca7213377074b07926a74b0b83afaa/experiments/evidence/CIR-04-SERIALIZATION-CHARACTERIZATION-001.md).

## v0.6 revision note

Adds the final pinned-control and integrity CI references for the three bounded serialization characterizations. The results remain function-level observations; no security impact or claim promotion is asserted.
