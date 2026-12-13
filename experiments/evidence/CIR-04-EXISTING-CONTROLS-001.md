# CIR-04-EXISTING-CONTROLS-001 — Pinned Relay regression-control map

**Status:** existing-test inventory at a pinned source revision  
**Source:** `CentralInfraCore/CIC_Relay` commit `42c1b2b510028ccc1e286071ff584c0ae639fa75`  
**Claim:** CIR-04-C001 remains `proposed`  
**New attack execution:** none in this evidence pass

## Reproducible source locations

| Control family | Pinned file and blob | Existing control examples | What the control can support |
|---|---|---|---|
| ProofTrace chain | [core/cabinet/proof_trace_test.go](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/proof_trace_test.go), `42a020a97ac8c0a70f4e5044401811ee704c2dec` | Deterministic chain hash and mutation checks | Integrity of declared fields relative to the tested hash construction |
| Proof verifier | [cmd/relay/proof_verify_test.go](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/cmd/relay/proof_verify_test.go), `f3193e2e59f14a5f18bf24553b2e9a585b8ab6bf` | Valid object; missing workflow/hash/timestamp; chain mismatch; invalid pose result; matching and mismatching commit record | Structural acceptance/refusal conditions encoded by this verifier |
| Merkle package | [pkg/merkle/merkle_test.go](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/pkg/merkle/merkle_test.go), `edd8ae8cba3643e7a9bc97f349bbbb9b3e9910cb` | Determinism and mutation controls; `TestLeafHash_NullMarker` asserts `LeafHash("", "") == LeafHash("", NullMarker)` | Tested leaf encoding behavior; semantic acceptability of that equality remains unadjudicated |
| ProofTrace v2 scope | [core/cabinet/prooftrace_v2_scope_test.go](https://github.com/CentralInfraCore/CIC_Relay/blob/42c1b2b510028ccc1e286071ff584c0ae639fa75/core/cabinet/prooftrace_v2_scope_test.go), `94dfa81ad00908ea34318189f6026dae18ff6e84` | Version/scope characterization | Scope only; not a security guarantee |

At the same pinned revision, GitHub Actions reported successful runs for [verify 49003720355](https://github.com/CentralInfraCore/CIC_Relay/actions/runs/49003720355), [manifest-check 49003720250](https://github.com/CentralInfraCore/CIC_Relay/actions/runs/49003720250), [engine-cross-repo 49003720278](https://github.com/CentralInfraCore/CIC_Relay/actions/runs/49003720278), and [engine-cross-repo-v2 49003720351](https://github.com/CentralInfraCore/CIC_Relay/actions/runs/49003720351). This records CI execution at the pinned revision; it does not mean every listed package test was independently rerun for this evidence note.

## Reproduction commands

From a checkout of the exact source pin:

```sh
go test ./core/cabinet -run 'Test.*ProofTrace|TestProofTrace' -count=1
go test ./cmd/relay -run 'Test.*Proof|Test.*Commit' -count=1
go test ./pkg/merkle -count=1
```

These commands are proposed reproductions of existing tests, not executions performed in this review. Record Go version, platform, exact command output, and checkout SHA when they are run.

## Claim boundary

The current controls support narrow statements about deterministic hashing, declared-field mutation detection, and the verifier's tested structural rules. They do not establish signer authenticity, complete collection, freshness/replay resistance, policy authorization, actual execution, or truth of an observation. A newly fabricated object with a recomputed unkeyed hash is a different adversary case from mutation against a trusted fixed hash.

The null-marker equality is an observed test assertion, not a confirmed vulnerability. Its significance depends on the field contract and on whether the two inputs are semantically distinct in an accepted object. Do not call it a collision exploit without a demonstrated contract violation and end-to-end control.

The three serialization hypotheses in the threat-model draft remain hypotheses until source bytes, contract semantics, and targeted controls are independently examined. No attack, exploit, claim promotion, or rollout is authorized by this inventory.