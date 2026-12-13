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
