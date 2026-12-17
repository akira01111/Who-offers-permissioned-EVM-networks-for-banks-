# Collection log — Rayls epoch 2 ceremony verification and docs reconciliation

Date: 2026-12-17

Pinned:
- rayls-sovereign-gnark-api: be20e7fb1fcbafccbc5450d0b5900e27c2e53788
- rayls-sovereign-contracts: ed8863885c8ed5d5d317d47a34c063907192687a

Checks performed:
1. Read epoch 2 manifest and PR #2 description.
2. Retrieved the repo's custom allowed_signers file and the exact Git commit payload/signature for both contributor registrations, both Phase 2 contribution commits and both epoch 2 release commits.
3. Ran a local Python SSHSIG/Ed25519 verifier against the registered keys: six of six signatures valid.
4. Compared all 36 Phase 2 LFS pointer SHA-256 OIDs with the manifest's per-circuit contribution hashes: 36/36 match.
5. Compared all four Phase 1 SRS pointer OIDs with the manifest: 4/4 match.
6. Compared 18 raw verifier and 36 proving/verifying key LFS pointer OIDs under last_build with the epoch 2 release manifest: 54/54 match.
7. Computed round schedule times from drand Quicknet's official 3-second period/genesis timestamp and compared them with the two release commit timestamps.
8. Reconciled current architecture/design-options docs with the older Auditor Explorer guide and monitoring guide. Recorded the UI-role vs cryptographic-view-key distinction.

Not performed:
- ./ceremony.sh verify;
- download or independent hashing/parsing of the LFS payload bytes;
- direct verification of Drand BLS beacon signatures or randomness values;
- tests, RPC calls, contract address/bytecode matching or customer deployment inspection;
- inspection of production gateway, SSO, network ACL, CTS certificate inventory or KMS policy.

Execution environment constraints recorded: Go 1.23.2; Git LFS unavailable; Drand API DNS lookup unavailable.

Reproducible helper scripts added to the research repository:
- `tools/verify/verify_epoch2_ssh_signatures.py`
- `tools/verify/verify_epoch2_manifest_pointers.py`

The first script verifies SSHSIG commit payload signatures against the archived custom allowlist. The second checks manifest hashes against LFS pointer OIDs or actual hydrated file bytes in a local checkout. Neither script replays the ceremony protocol or verifies Drand BLS signatures.
