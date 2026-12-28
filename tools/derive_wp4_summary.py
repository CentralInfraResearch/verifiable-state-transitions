#!/usr/bin/env python3
"""Project the committed WP4 archive manifest into osaudit's numeric result ledger.

This is a deterministic transcription/consistency check of historical reported values.
It does not read or rerun the private ZIP, and is not a scientific reproduction.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path


def fail(message: str) -> None:
    raise SystemExit(f"WP4 summary refused: {message}")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    if len(sys.argv) != 3:
        fail("expected archive-manifest.json and CIR-04-C002.json")
    root = Path.cwd()
    manifest_path, claim_path = (root / sys.argv[1], root / sys.argv[2])
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    claim = json.loads(claim_path.read_text(encoding="utf-8"))

    reported = manifest["reported_acceptance"]
    source_claim = reported["source_claim"]
    source_harness = reported["source_harness"]
    source_log = reported["source_archive_member"]
    archive = manifest["file"]
    internal = manifest["internal_integrity"]

    if claim.get("id") != source_claim["id"] or claim.get("status") != "proposed":
        fail("source claim identity or status changed")
    if sha256(claim_path) != source_claim["sha256"]:
        fail("source claim digest differs from the reviewed manifest")
    statement = claim.get("statement", "")
    if not re.search(r"all\s+17\s+required\s+packages", statement, re.IGNORECASE):
        fail("C002 no longer states that all 17 required package checks passed")
    if not re.search(r"four\s+full-acceptance\s+packages", statement, re.IGNORECASE):
        fail("C002 no longer states the four full-acceptance packages")
    if not re.search(r"two\s+schema\s+families\s+by\s+two\s+verdicts", statement, re.IGNORECASE):
        fail("C002 no longer states the two-by-two full-acceptance matrix")
    if source_harness["repository"] != "CentralInfraCore/CIC_Relay":
        fail("unexpected historical harness repository")
    if source_harness["commit"] != "c823610fde198107c350ee094e94859bb29671c7":
        fail("unexpected historical harness revision")
    if source_harness["path"] != "scripts/wp4_verify_packages.py":
        fail("unexpected historical harness path")
    if not re.fullmatch(r"[0-9a-f]{64}", source_harness["sha256"]):
        fail("malformed pinned harness digest")
    if source_log["path"] != "verification.txt" or not re.fullmatch(r"[0-9a-f]{64}", source_log["sha256"]):
        fail("malformed archived verification-log member reference")
    if archive["sha256"] != archive["provider_digest"].removeprefix("sha256:"):
        fail("outer archive digest fields disagree")
    if (internal["listed_files"] != internal["verified_files"]
            or internal["missing_files"] != 0
            or internal["digest_mismatches"] != 0):
        fail("archive internal-integrity totals disagree")

    required = reported["required_package_checks"]
    passed = reported["required_package_checks_passed"]
    accepted = reported["accepted_packages"]
    refused = reported["expected_refusals"]
    if passed != required or accepted + refused != required:
        fail("required-check and expected-verdict totals do not reconcile")
    if reported["full_acceptance_packages"] != 4:
        fail("unexpected full-acceptance matrix size")
    if reported["schema_families"] != 2 or reported["verdict_classes"] != 2:
        fail("unexpected full-acceptance dimensions")

    print(json.dumps({
        "wp4": {
            "required_package_checks": required,
            "required_package_checks_passed": passed,
            "accepted_packages": accepted,
            "expected_refusals": refused,
            "full_acceptance_packages": reported["full_acceptance_packages"],
            "schema_families": reported["schema_families"],
            "verdict_classes": reported["verdict_classes"],
        },
        "archive": {
            "zip_bytes": archive["bytes"],
            "zip_entries": archive["zip_entries"],
            "verified_files": internal["verified_files"],
        },
        "source": {
            "archive_id": manifest["archive_id"],
            "workflow_run_id": manifest["source"]["workflow_run_id"],
            "artifact_id": manifest["source"]["artifact_id"],
            "archive_sha256": archive["sha256"],
            "verification_member_sha256": source_log["sha256"],
            "claim_sha256": source_claim["sha256"],
            "harness_commit": source_harness["commit"],
            "harness_sha256": source_harness["sha256"],
        },
        "record_kind": "historical_reported_summary_not_experiment_rerun",
    }, sort_keys=True, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
