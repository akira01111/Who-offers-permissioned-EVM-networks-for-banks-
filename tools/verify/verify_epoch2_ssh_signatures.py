#!/usr/bin/env python3
"""Verify selected Git SSHSIG commit signatures against ceremony/allowed_signers.

Dependencies: Python 3 and cryptography (Ed25519PublicKey).
This checks commit-signature attribution only. It does not replay Groth16 MPC
contributions, validate Drand BLS signatures, or establish production deployment.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import struct
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


def read_string(buf: bytes, off: int) -> tuple[bytes, int]:
    if off + 4 > len(buf):
        raise ValueError("truncated SSH string length")
    n = struct.unpack(">I", buf[off:off + 4])[0]
    off += 4
    if off + n > len(buf):
        raise ValueError("truncated SSH string")
    return buf[off:off + n], off + n


def ssh_string(value: bytes) -> bytes:
    return struct.pack(">I", len(value)) + value


def parse_allowed_signers(text: str) -> dict[str, bytes]:
    keys: dict[str, bytes] = {}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        fields = line.split()
        if len(fields) < 3:
            raise ValueError(f"invalid allowed_signers line: {raw_line!r}")
        identity = fields[0]
        key_type = fields[-2]
        if key_type != "ssh-ed25519":
            raise ValueError(f"unsupported key type for {identity}: {key_type}")
        keys[identity] = base64.b64decode(fields[-1], validate=True)
    return keys


def verify_one(item: dict, keys: dict[str, bytes]) -> dict:
    identity = item["contributor"]
    if identity not in keys:
        raise ValueError(f"{identity}: not present in allowed_signers")

    pem_lines = item["signature"].strip().splitlines()
    if len(pem_lines) < 3 or pem_lines[0] != "-----BEGIN SSH SIGNATURE-----" or pem_lines[-1] != "-----END SSH SIGNATURE-----":
        raise ValueError(f"{item['artifact_id']}: malformed SSHSIG armor")
    blob = base64.b64decode("".join(pem_lines[1:-1]), validate=True)
    if blob[:6] != b"SSHSIG":
        raise ValueError(f"{item['artifact_id']}: wrong SSHSIG magic")
    version = struct.unpack(">I", blob[6:10])[0]
    if version != 1:
        raise ValueError(f"{item['artifact_id']}: unsupported SSHSIG version {version}")

    off = 10
    signed_key, off = read_string(blob, off)
    namespace, off = read_string(blob, off)
    reserved, off = read_string(blob, off)
    hash_algorithm, off = read_string(blob, off)
    signature_blob, off = read_string(blob, off)
    if off != len(blob):
        raise ValueError(f"{item['artifact_id']}: trailing SSHSIG bytes")

    key_type, key_off = read_string(signed_key, 0)
    public_key, key_off = read_string(signed_key, key_off)
    if key_type != b"ssh-ed25519" or key_off != len(signed_key):
        raise ValueError(f"{item['artifact_id']}: unexpected public key format")
    if signed_key != keys[identity]:
        raise ValueError(f"{item['artifact_id']}: signature key does not match {identity}")
    if namespace != b"git" or hash_algorithm != b"sha512" or reserved:
        raise ValueError(f"{item['artifact_id']}: unexpected SSHSIG namespace/hash/reserved")

    signature_type, sig_off = read_string(signature_blob, 0)
    signature_bytes, sig_off = read_string(signature_blob, sig_off)
    if sig_off != len(signature_blob) or signature_type != b"ssh-ed25519":
        raise ValueError(f"{item['artifact_id']}: unexpected signature format")

    payload = item["payload"].encode("utf-8")
    digest = hashlib.sha512(payload).digest()
    signed_data = (
        b"SSHSIG"
        + ssh_string(namespace)
        + ssh_string(reserved)
        + ssh_string(hash_algorithm)
        + ssh_string(digest)
    )
    Ed25519PublicKey.from_public_bytes(public_key).verify(signature_bytes, signed_data)

    return {
        "artifact_id": item["artifact_id"],
        "commit_sha": item["commit_sha"],
        "contributor": identity,
        "key_matches_allowed_signers": True,
        "namespace": namespace.decode(),
        "hash_algorithm": hash_algorithm.decode(),
        "signature_valid": True,
        "payload_sha512": hashlib.sha512(payload).hexdigest(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("bundle", type=Path, help="JSON bundle containing allowed_signers and commit payloads/signatures")
    args = parser.parse_args()
    bundle = json.loads(args.bundle.read_text(encoding="utf-8"))
    keys = parse_allowed_signers(bundle["allowed_signers"])
    results = [verify_one(item, keys) for item in bundle["commits"]]
    print(json.dumps({
        "repository": bundle["repository"],
        "pinned_commit": bundle["pinned_commit"],
        "verified_count": sum(1 for r in results if r["signature_valid"]),
        "total_count": len(results),
        "results": results,
        "scope_limit": "SSH commit signature attribution only; no MPC transcript replay, Drand BLS verification, LFS binary download, or deployment matching."
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
