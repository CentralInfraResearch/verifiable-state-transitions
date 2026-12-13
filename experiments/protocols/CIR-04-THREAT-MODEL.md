Failed to create stream fd: Operation not permitted
Failed to create stream fd: Operation not permitted
Failed to create stream fd: Operation not permitted
# CIR-04 — Threat Model and Claim–Evidence Matrix

**Version:** 0.1-draft  
**Source pin:** CIC-Relay `42c1b2b510028ccc1e286071ff584c0ae639fa75`  
**Claim:** `CIR-04-C001` remains `proposed`  
**Execution:** no tests or attacks were run for this draft

## Scope and trust boundary

The reviewed implementation has three relevant parts: ProofTrace commits supplied source/workflow/ordered-step values into a chain hash; the build manifest combines six labeled Merkle subtrees; and the verifier recomputes selected hashes and structural relations. These mechanisms establish consistency of supplied values relative to a trusted reference. They do not automatically establish that the values are authentic, complete, fresh, authorized, or true.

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
| NUL-delimited tuple ambiguity | Earlier source review reports NUL separators and no explicit NUL rejection | Construct two distinct tuples and compare exact serialized bytes/hash inputs; first establish whether collision is possible | Unverified hypothesis; no exploit demonstrated |
| Manifest version not root-bound | Earlier review reports `Version` is not read by `BuildVerificationRoot` | Verify exact source and decide whether version exclusion permits an unacceptable semantic reinterpretation | Source behavior reported; security consequence unverified |
| Empty string vs literal `∅` marker | Earlier review reports empty values use a null marker | Verify exact encoding and whether distinct values collapse under the contract | Encoding behavior/impact requires source-level confirmation |

## Evidence status and non-claims

“Source-reviewed” means a statement was read from the pinned implementation or tests; it does not mean the proposed negative control was executed. The table’s controls are protocol proposals. No attack, exploit, test, or claim promotion occurred.

Do not claim from these mechanisms alone that the trace is authentic, complete, fresh, authorized, faithfully executed, or a truthful observation. Do not claim scientific validation. CIR-04-C001 stays `proposed`.

Pinned source links: [ProofTrace](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace.go), [verifier](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/cmd/relay/proof_verify.go), [manifest](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/manifest.go), [Merkle implementation](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/merkle.go).
