# CIR-04 — Verifiable Semantic State Transitions

**Working manuscript v0.1 · 2026-12-13**  
**Claim:** CIR-04-C001, proposed. **Empirical results:** not yet available. **Not peer reviewed.**

## Abstract

This proposal asks whether, under explicit trust assumptions, a verifier can check bindings among intent, state, decision, execution, and observation independently of the executor. The central methodological distinction is between artifact integrity and truth: a valid digest or signature can establish that bytes match a commitment under stated keys, but does not by itself establish that an observation is accurate or an action was authorized. The current record defines the question and falsification themes; it does not yet report a complete threat model or empirical verification results.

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

CIR-04-C001 remains proposed, with no evidence or review references. This draft contains no measured attack or negative-control results and makes no security assurance claim.

## Limitations and next work

A verifier's success under a narrow test set does not prove completeness against an unstated threat model. The next step is to freeze the trust model and verification contract, then derive positive and negative controls before implementation results are examined.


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
