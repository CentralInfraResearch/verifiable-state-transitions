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

A local attempt in the Codex execution environment could not run because `go` is not installed; no local pass is claimed. To execute the controls reproducibly, the CIR-04 draft PR adds a read-only [pinned-source CI workflow](../../.github/workflows/cir04-pinned-controls.yml). It checks out the exact Relay commit, verifies `git rev-parse HEAD`, installs Go 1.26.12, then runs the three package suites above at package scope (without the narrower test-name filters).

That CI control completed successfully at [run 49165251300](https://github.com/CentralInfraResearch/verifiable-state-transitions/actions/runs/49165251300), job 151243165050. The job log reports:
- `centralrelay/core/cabinet`: PASS (2.696s)
- `centralrelay/cmd/relay`: PASS (4.972s)
- `centralrelay/pkg/merkle`: PASS (0.005s)

The workflow is pinned to source commit `42c1b2b510028ccc1e286071ff584c0ae639fa75`; the run verifies that pin before executing. The run proves these package tests execute and pass in that CI environment. It does not convert their narrow structural assertions into authenticity, completeness, freshness, authorization, execution-truth, or observation-truth guarantees.

## Claim boundary

The current controls support narrow statements about deterministic hashing, declared-field mutation detection, and the verifier's tested structural rules. They do not establish signer authenticity, complete collection, freshness/replay resistance, policy authorization, actual execution, or truth of an observation. A newly fabricated object with a recomputed unkeyed hash is a different adversary case from mutation against a trusted fixed hash.

The null-marker equality is an observed test assertion, not a confirmed vulnerability. Its significance depends on the field contract and on whether the two inputs are semantically distinct in an accepted object. Do not call it a collision exploit without a demonstrated contract violation and end-to-end control.

The three serialization behaviors have since been source-checked and characterized with bounded pinned-source tests; see [CIR-04-SERIALIZATION-CHARACTERIZATION-001](CIR-04-SERIALIZATION-CHARACTERIZATION-001.md). Their security consequences remain unresolved because accepted-object reachability and semantic contracts were not established. No vulnerability, attack, claim promotion, or rollout is asserted by this inventory.