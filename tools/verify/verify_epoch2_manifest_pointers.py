#!/usr/bin/env python3
"""Compare Rayls epoch-2 manifest hashes with checked-out Git LFS files/pointers.

Pass the root of a checkout of rayls-sovereign-gnark-api. If Git LFS has not
hydrated a file, the script checks the OID in the Git LFS pointer. If the
payload is present, it streams and hashes the actual bytes.

This verifies repository artifact integrity only. It does not replay the MPC
transcript, verify Drand BLS signatures, or prove production deployment.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Iterable

POINTER_RE = re.compile(
    rb"^version https://git-lfs\.github\.com/spec/v1\r?\n"
    rb"oid sha256:([0-9a-f]{64})\r?\n"
    rb"size ([0-9]+)\r?\n?$"
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_artifact(root: Path, relative_path: str, expected: str, category: str) -> dict:
    path = root / relative_path
    if not path.is_file():
        return {
            "category": category,
            "path": relative_path,
            "expected_sha256": expected,
            "status": "MISSING",
        }

    # LFS pointers are small text files. Read at most 256 bytes before deciding
    # whether to compare the pointer OID or hash the actual hydrated payload.
    with path.open("rb") as stream:
        head = stream.read(256)

    pointer = POINTER_RE.match(head)
    if pointer:
        actual = pointer.group(1).decode("ascii")
        size = int(pointer.group(2))
        mode = "lfs_pointer_oid"
    else:
        actual = sha256_file(path)
        size = path.stat().st_size
        mode = "hydrated_payload_sha256"

    return {
        "category": category,
        "path": relative_path,
        "expected_sha256": expected,
        "actual_sha256": actual,
        "size": size,
        "mode": mode,
        "status": "MATCH" if actual == expected else "MISMATCH",
    }


def build_targets(root: Path, manifest: dict) -> Iterable[tuple[str, str, str]]:
    for srs in manifest["phase1"]["srs"]:
        yield "phase1_srs", f"ceremony/{srs['path']}", srs["sha256"]

    for contribution in manifest["phase2"]["contributions"]:
        for circuit, expected in contribution["files"].items():
            yield (
                "phase2_contribution",
                f"ceremony/{contribution['path']}/{circuit}.bin",
                expected,
            )

    latest_release = manifest["phase2"]["releases"][-1]
    for output_path, expected in latest_release["outputs"].items():
        # The circuit R1CS files are rebuilt locally and are not tracked in
        # last_build. The checked-in release outputs are raw Solidity verifier
        # exports and proving/verifying key files.
        if output_path.endswith("_raw.sol") or output_path.startswith("keys/"):
            yield "release_output", f"last_build/{output_path}", expected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("api_repo_root", type=Path, help="Root of rayls-sovereign-gnark-api checkout")
    args = parser.parse_args()
    root = args.api_repo_root.resolve()
    manifest_path = root / "ceremony" / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    results = [
        verify_artifact(root, path, expected, category)
        for category, path, expected in build_targets(root, manifest)
    ]
    counts = {}
    for category in sorted({r["category"] for r in results}):
        subset = [r for r in results if r["category"] == category]
        counts[category] = {
            "checked": len(subset),
            "matched": sum(1 for r in subset if r["status"] == "MATCH"),
        }

    report = {
        "manifest": str(manifest_path),
        "epoch": manifest.get("epoch"),
        "counts": counts,
        "checked": len(results),
        "matched": sum(1 for r in results if r["status"] == "MATCH"),
        "failed": [r for r in results if r["status"] != "MATCH"],
        "scope_limit": (
            "Pointer/payload SHA-256 equality only. This is not a Groth16 MPC transcript replay, "
            "Drand BLS verification or production deployment match."
        ),
    }
    print(json.dumps(report, indent=2))
    return 0 if report["checked"] == report["matched"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
