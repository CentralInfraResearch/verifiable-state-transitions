#!/usr/bin/env python3
"""Disposable negative controls for the osaudit/CIC integrity boundary."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    return subprocess.run(
        [sys.executable, "-m", "osaudit", *args], cwd=root, env=env,
        text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )


def clone(destination: Path) -> Path:
    subprocess.run(
        ["git", "clone", "--quiet", "--shared", str(ROOT), str(destination)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True,
    )
    return destination


def require(condition: bool, message: str, output: str = "") -> None:
    if not condition:
        raise SystemExit(f"FAIL {message}\n{output}")


def mutate_line(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    require(old in text, f"expected text not found in {path}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="cir04-osaudit-controls-") as temporary:
        base = Path(temporary)
        positive = clone(base / "positive")
        for check in (
            ("all",), ("results", "--inputs"), ("results", "--rerun"),
        ):
            result = run(positive, *check)
            require(result.returncode == 0, f"positive control {check} must pass", result.stdout)
        summary = json.loads((positive / "results/wp4.json").read_text(encoding="utf-8"))
        wp4 = summary["wp4"]
        require(
            wp4["required_package_checks"] == 17
            and wp4["required_package_checks_passed"] == 17
            and wp4["accepted_packages"] == 15
            and wp4["expected_refusals"] == 2
            and wp4["full_acceptance_packages"] == 4
            and wp4["schema_families"] == 2
            and wp4["verdict_classes"] == 2,
            "positive result must distinguish successful checks from verdict totals",
        )
        print("PASS positive: all, results --inputs, results --rerun")
        print("PASS summary semantics: 17 checks; 15 accepted; 2 expected refusals; 4 full-acceptance packages")

        # K1: a manuscript number changes, while the result record is untouched.
        k1 = clone(base / "k1")
        mutate_line(k1 / "paper/manuscript.md", "all 17 required packages", "all 18 required packages")
        result = run(k1, "numbers")
        require(result.returncode == 1, "K1 must reject a changed empirical manuscript number", result.stdout)
        print(f"PASS K1: osaudit numbers rejected mutation (exit {result.returncode})")

        # K2: alter bytes behind a retained evidence digest; osaudit numbers is not the CIC validator.
        k2 = clone(base / "k2")
        with (k2 / "artifacts/CIR-04-E001-dossier.json").open("ab") as stream:
            stream.write(b" ")
        result = run(k2, "all")
        require(result.returncode == 0, "K2 should remain outside osaudit's evidence-content scope", result.stdout)
        cic = subprocess.run([sys.executable, "-IB", "tools/validate.py"], cwd=k2,
                             text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
        require(cic.returncode != 0, "K2 must be rejected by the CIC local digest validator", cic.stdout)
        print(f"PASS K2: osaudit exit 0; CIC validator rejected (exit {cic.returncode})")

        # K3: remove an evidence artifact.
        k3 = clone(base / "k3")
        (k3 / "artifacts/CIR-04-E001-dossier.json").unlink()
        result = run(k3, "numbers")
        require(result.returncode == 0, "K3 should remain outside osaudit's evidence-file scope", result.stdout)
        cic = subprocess.run([sys.executable, "-IB", "tools/validate.py"], cwd=k3,
                             text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
        require(cic.returncode != 0, "K3 must be rejected by the CIC local validator", cic.stdout)
        print(f"PASS K3: osaudit exit 0; CIC validator rejected (exit {cic.returncode})")

        # K4: insert a dangling evidence reference.
        k4 = clone(base / "k4")
        claim_path = k4 / "claims/CIR-04-C001.json"
        claim = json.loads(claim_path.read_text(encoding="utf-8"))
        claim["evidence_refs"].append("CIR-04-E999")
        claim_path.write_text(json.dumps(claim, indent=2) + "\n", encoding="utf-8")
        result = run(k4, "all")
        require(result.returncode == 0, "K4 should remain outside osaudit's CIC-reference scope", result.stdout)
        cic = subprocess.run([sys.executable, "-IB", "tools/validate.py"], cwd=k4,
                             text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
        require(cic.returncode != 0, "K4 must be rejected by the CIC reference validator", cic.stdout)
        print(f"PASS K4: osaudit exit 0; CIC validator rejected (exit {cic.returncode})")

        # K5: remove one exact allowance for a non-result structural number.
        k5 = clone(base / "k5")
        config_path = k5 / "osaudit.toml"
        config = config_path.read_text(encoding="utf-8")
        allow_blocks = list(re.finditer(
            r"(?ms)^\[\[numbers\.allow\]\]\n.*?(?=^\[\[numbers\.(?:allow|derive)\]\]\n|\Z)", config
        ))
        target = next((m for m in allow_blocks if
                       'value = "256"' in m.group(0)
                       and 'file = "paper/manuscript.md"' in m.group(0)
                       and "line = 160" in m.group(0)
                       and "occurrence = 1" in m.group(0)), None)
        require(target is not None, "K5 expected exact Markdown allowance is missing")
        config_path.write_text(config[:target.start()] + config[target.end():], encoding="utf-8")
        result = run(k5, "numbers")
        require(result.returncode == 1, "K5 must reject a missing exact numeric allowance", result.stdout)
        print(f"PASS K5: osaudit numbers rejected missing allowance (exit {result.returncode})")

        # K6: alter the PDF while keeping its checked-in sidecar unchanged.
        k6 = clone(base / "k6")
        with (k6 / "paper/manuscript-en.pdf").open("ab") as stream:
            stream.write(b"X")
        result = run(k6, "all")
        require(result.returncode == 0, "K6 should remain outside osaudit sidecar authentication", result.stdout)
        sha = subprocess.run(["sha256sum", "--check", "paper/manuscript-en.pdf.sha256"], cwd=k6,
                             text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
        require(sha.returncode != 0, "K6 must be rejected by the workflow's PDF digest check", sha.stdout)
        print(f"PASS K6: osaudit exit 0; PDF sidecar check rejected (exit {sha.returncode})")

        # K7: the actual declared result is changed; positive control above verifies its baseline.
        k7 = clone(base / "k7")
        result_path = k7 / "results/wp4.json"
        result_doc = json.loads(result_path.read_text(encoding="utf-8"))
        result_doc["wp4"]["required_package_checks_passed"] = 16
        result_path.write_text(json.dumps(result_doc, indent=1) + "\n", encoding="utf-8")
        result = run(k7, "numbers")
        require(result.returncode == 1, "K7 must reject result/manuscript disagreement", result.stdout)
        print(f"PASS K7: osaudit numbers rejected changed declared result (exit {result.returncode})")

    print("PASS: positive control and K1-K7 completed in disposable clones")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
