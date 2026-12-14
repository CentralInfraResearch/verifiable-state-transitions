# CIR-04 — Threat Model and Claim–Evidence Matrix

**Version:** 0.2-draft  
**Source pin:** CIC-Relay `42c1b2b510028ccc1e286071ff584c0ae639fa75`  
**Claim:** `CIR-04-C001` remains `proposed`  
**Execution:** three bounded serialization characterization tests ran at the exact source pin; no production attack or claim validation was performed

## Scope and trust boundary

The reviewed implementation has three relevant parts: ProofTrace commits supplied source/workflow/ordered-step values into a chain hash; the build manifest combines six labeled Merkle subtrees; and the verifier recomputes selected hashes and structural relations. These mechanisms establish consistency of supplied values relative to a trusted reference. They do not automatically establish that the values are authentic, complete, fresh, authorized, or true.

## Verifier independence and test trust boundary

For this project, an implementation-independent verifier is a separately coded path that does not reuse the producer/executor's serialization, root-building, or validation helpers. It must independently obtain the exact object bytes and trust-root inputs. Process isolation is required for a proposed experimental comparison; separate administrative operators, credentials, and infrastructure are reported as a stronger trust-domain property, not inferred from code separation. The current three CI characterization overlays are not independent verifiers.

The characterization attacker may choose the direct function inputs listed per control, including delimiter or marker values. The test trusts the pinned source tree, CI harness, and cryptographic primitive implementation. It does not grant the attacker control of the runner, trust root, private keys, or downstream consumer, and does not establish that direct inputs are accepted by higher-level contracts.

## Claim-to-verification matrix

| Claim | What the pinned source supports | What it does not support | Verification criterion | Proposed negative control and expected result |
|---|---|---|---|---|
| Integrity of committed fields | Recomputed ProofTrace hash and manifest root cover declared fields | Accuracy/completeness of declarations or rejection of a newly fabricated consistent object | Freeze serialization, field set, hash anchor, and domain separation; test each committed field | Change one committed step field while retaining trusted old hash: reject |
| Authenticity | Separate signing components exist; manifest can carry signature-related digests | The examined proof-verification route does not validate signature or certificate chain | Verify signature, signer identity, trust root/status, and binding to exact object | Construct a structurally valid new object and recompute unkeyed hash: current route may accept; demonstrates hash alone is not authentication |
| Completeness | Declared steps and manifest values are bound | Every execution step/input was collected | Independently reconcile execution/process/input trace with declared evidence | Omit a step/input and recompute hash: current route may accept structurally; test collector completeness separately |
| Freshness | Timestamp field presence is checked in the reviewed route | Trusted time, request binding, replay prevention | Bind to verified nonce or trusted timestamp and freshness policy | Replay old valid artifact in new context: reject only if freshness mechanism exists |
| Authorization | Some structural fields and allowed `pose_result` values are checked | Policy evaluation, approver identity/authority, permission for action | Independently evaluate policy and bind authenticated decision to action | Alter policy/actor declaration without policy evaluation: hash consistency is not authorization |
| Execution truth | Hash commits to supplied step declarations | That steps actually ran or produced output | Independent execution attestation or trusted measurement boundary | Hash a fabricated, non-executed step list: structural acceptance is not execution proof |
| Observation truth | Supplied input/output digest strings are committed | That digests came from actual bytes or describe the external system truthfully | Re-read/verify original bytes and bind source, collector, time, and attestation | Supply plausible but false digest and recompute root: byte commitment alone cannot validate it |

## Threat assumptions and adversary classes

Assets: trace/manifest integrity, source-to-output association, trust roots and signing keys, verifier result, and decisions downstream of that result.

Separate adversaries who can (a) alter an object after a trusted anchor is fixed, (b) fabricate a new object and recompute an unkeyed hash, (c) control or mislead the collector, (d) replay an old object, or (e) compromise a signer, trust root, verifier, policy source, or observation source. Only (a) is directly addressed by hash recomputation. Others need independent authentication, freshness, collector completeness, policy evaluation, and trusted observation evidence.

## Open serialization hypotheses (not confirmed vulnerabilities)

| Hypothesis | Source indication | Required check | Status |
|---|---|---|---|
| NUL-delimited tuple ambiguity | Pinned `ComputeChainHashV1` writes raw NUL separators and validates no inputs itself | Bounded control confirms two distinct raw tuples produce identical serialized bytes and hash | Function-level non-injective encoding observed; accepted-object reachability and security impact unresolved |
| Manifest version not root-bound | Pinned `BuildVerificationRoot` does not read `VerificationManifest.Version` | Version 1 vs 2 root equality confirmed; inspect actual consumers and version contract | Root behavior observed; downstream validation and semantic impact unresolved |
| Empty string vs literal `∅` marker | Pinned `LeafHash` substitutes `NullMarker` for empty values | Empty vs literal marker root equality confirmed; inspect field contract and consumers | Root behavior observed; semantic distinction and security impact unresolved |

## Evidence status and non-claims

The pinned implementation was source-reviewed and the three bounded characterization controls were executed in CI; see [CIR-04-SERIALIZATION-CHARACTERIZATION-001](../evidence/CIR-04-SERIALIZATION-CHARACTERIZATION-001.md). They confirm encoding/root behavior only. They are not end-to-end negative controls and do not demonstrate a security impact, accepted-object reachability, or vulnerability. No production attack or claim promotion occurred.

Do not claim from these mechanisms alone that the trace is authentic, complete, fresh, authorized, faithfully executed, or a truthful observation. Do not claim scientific validation. CIR-04-C001 stays `proposed`.

Pinned source links: [ProofTrace](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace.go), [verifier](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/cmd/relay/proof_verify.go), [manifest](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/manifest.go), [Merkle implementation](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/merkle.go).
