# Rayls production architecture and epoch 2 trusted-setup verification refresh

**Review date:** 2026-12-17  
**Primary repository:** https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-  
**Method:** review of current official documentation, pinned public source, Git commit metadata, manual SSHSIG verification against repository `allowed_signers`, and LFS pointer/manifest hash comparison.

## 1. Current Private Network architecture and auditor model

### Current technical documentation

The current Rayls documentation indexed on 17 December 2026 describes a Private Network as institution-run Rayls Sovereign chains connected through a centrally operated Hyperledger Besu Private Network Hub.

Each participating institution runs its Sovereign chain, private relayer and CTS key service. The operator runs the Hub, governance API/listener/flagger and Auditor Explorer. The listener holds the operator view secret, recovers participant view keys, and decrypts cross-chain messages, Enygma transfers and DvP terms. The operator can read all cross-chain traffic but cannot read transactions confined to one institution's Sovereign chain.

The current architecture page says:
- the standard production architecture has one network view-key pair;
- each participant encrypts its view private key to the operator during registration;
- the operator can decrypt every cross-chain message and Enygma transfer;
- the Auditor is whoever the operator gives access to governance services or the Auditor Explorer;
- there is no separate auditor key;
- configurable auditor access levels or custom governance rules can be developed for a client's own deployment.

The current Private Network design-options page is more explicit that scoped/configurable decryption, a separate auditor key or a proof-only auditor are **not part of the standard production release today**, though some may be developed for a client-specific deployment.

### Documentation version nuance

An older official Auditor Explorer page (last updated around three months before this review) says the Explorer is a private tool accessible only by a Private Network Auditor and mentions privacy customization/delegation of access during setup. A separate older monitoring guide describes a Private Network Auditor as a user of the Explorer.

These statements do not prove a separate cryptographic auditor key. They may describe application/user-level access and/or an earlier deployment model. The newer architecture and design-options documentation distinguishes this clearly: the standard production release has a network-wide operator view, no separate auditor key and no scoped decryption; client-specific customization may exist.

**Research treatment:** keep three boundaries separate:
1. user/login permission to open the Auditor Explorer;
2. API/gateway permission to query decrypted audit records;
3. cryptographic scope of the view key (network-wide versus account/time/transaction-scoped).

The current public source confirms the API's audit routes lack JWT middleware; the inspected Explorer repository has only a README, not a source implementation sufficient to establish current UI authentication. Do not infer that "Auditor" user access implies scoped cryptographic access.

### Sources

- Current technical architecture: https://docs.rayls.com/docs/private-network-architecture
- Current design options: https://docs.rayls.com/docs/private-network-design-options
- Current warm introduction: https://docs.rayls.com/docs/a-warm-introduction-private-networks
- Older Auditor Explorer guide: https://docs.rayls.com/docs/subnet-auditor-explorer
- Older monitoring guide: https://docs.rayls.com/docs/monitoring-cross-chain-transactions
- Governance API route guide: https://docs.rayls.com/docs/interacting-with-rayls

Important retrieval note: the search index supplied current architecture/design-option content for the first three pages, but direct page opening was unavailable for those pages during this run. Direct opening of the older Auditor Explorer and monitoring guides was successful. The Interacting with Rayls page search result exposed an API route/authentication table; the direct open returned an older generic interaction overview rather than that table. The pinned governance router source independently confirms the route-level unauthenticated API implementation. These documentation retrieval/version differences are recorded rather than silently reconciled.

## 2. Epoch 2 trusted-setup review

### Pinned source repositories

- Proving API: https://github.com/raylsnetwork/rayls-sovereign-gnark-api/tree/be20e7fb1fcbafccbc5450d0b5900e27c2e53788
- Contracts: https://github.com/raylsnetwork/rayls-sovereign-contracts/tree/ed8863885c8ed5d5d317d47a34c063907192687a
- Ceremony manifest: https://github.com/raylsnetwork/rayls-sovereign-gnark-api/blob/be20e7fb1fcbafccbc5450d0b5900e27c2e53788/ceremony/manifest.json
- Contributor allowlist: https://github.com/raylsnetwork/rayls-sovereign-gnark-api/blob/be20e7fb1fcbafccbc5450d0b5900e27c2e53788/ceremony/contributors/allowed_signers
- PR that introduced circuit fixes and the ceremony: https://github.com/raylsnetwork/rayls-sovereign-gnark-api/pull/2

The pinned manifest records epoch 2, BN254, gnark v0.14.0, 18 circuits, and a Phase 1 source from Perpetual Powers of Tau. Phase 2 records two registered identities and contributions:
- `pp-rayls` (commit author email domain `parfin.io`), contribution hash `b478885044bbde2e74d5612506960f67f52ac6aa6d03c142ea7442f8876d40f0`, quicknet round 33088141;
- `ar-lime` (commit author email domain `limechain.tech`), contribution hash `799cd2f453601445b4799cfa2da9e6196c64840ba672e53ace181d7d6297f744`, quicknet round 33090682.

The PR #2 description explicitly says the first ceremony release (epoch 1 / v1) had one Phase 2 contributor and was trustworthy only if Rayls itself was trusted until independent contributors joined. Epoch 2 records a second registered contributor and a later release. The public commit records show two distinct registered SSH identities with different email domains; this review does not independently authenticate the corporate relationship or prove the contributor operators were organisationally independent.

### Manual SSH signature verification performed

The repository's own `ceremony/contributors/allowed_signers` file contains Ed25519 SSH public keys for `pp-rayls` and `ar-lime`. I independently verified the SSHSIG commit signatures against those public keys using a local Python verifier implementing Git's SSHSIG envelope, namespace `git`, SHA-512 payload digest and Ed25519 verification.

**Result: 6/6 signatures valid**
1. register `pp-rayls` — `9532b53f3897ac7fbfcfd1b082125fc950141400`;
2. register `ar-lime` — `5af687d012dd0459d9ae0b92d9ec46626e5f7dbd`;
3. epoch 2 contribution 0001 by `pp-rayls` — `271f5b2245b6a21ff498eb41e425d464f0db7ff6`;
4. epoch 2 contribution 0002 by `ar-lime` — `23d81b630d815466a98b9a8c216c0fd42d9670ee`;
5. epoch 2 release v1 by `pp-rayls` — `9ff357609f86a1a3fe5cd4704730746fe28be385`;
6. epoch 2 release v2 by `ar-lime` — `e18efadbf69d0218e69520cafc9d0ae8e26950ef`.

GitHub's commit API labels these signatures `unknown_key`, because it does not automatically use this repository-specific `allowed_signers` file. That status is not a failed signature. The separate local verification against the actual allowlist succeeded for all six commits.

Reproduction artefacts are archived in:
- `evidence/rayls/raw/20261217T-epoch2-ceremony-verification/ssh-signature-inputs.json`
- `tools/verify/verify_epoch2_ssh_signatures.py`

Run:
```bash
python3 tools/verify/verify_epoch2_ssh_signatures.py evidence/rayls/raw/20261217T-epoch2-ceremony-verification/ssh-signature-inputs.json
```
Requires Python 3 and the `cryptography` package.

A second reproducible helper, `tools/verify/verify_epoch2_manifest_pointers.py`, checks the manifest against the LFS pointer OIDs in a local checkout, or hashes the actual bytes when Git LFS has hydrated the files:
```bash
python3 tools/verify/verify_epoch2_manifest_pointers.py /path/to/rayls-sovereign-gnark-api
```

### LFS pointer hash checks

At pinned proving API commit `be20e7fb1fcbafccbc5450d0b5900e27c2e53788`, each LFS pointer's SHA-256 OID was compared to the corresponding value recorded in the epoch 2 manifest:
- Phase 2 contribution files: **36/36** pointer OIDs match (18 circuits × 2 contributors);
- imported Phase 1 SRS artefacts: **4/4** pointer OIDs match;
- release outputs tracked under `last_build` (18 raw verifier sources + 36 proving/verifying key files): **54/54** pointer OIDs match.

This checks that the repository LFS pointers reference the same SHA-256 values as the manifest. It does **not** download the LFS payload bytes and independently hash those payloads. It is therefore not a replay of the full ceremony transcript.

### Drand timing check and limitation

Official drand documentation states Quicknet uses a 3-second period and publishes its genesis timestamp and chain hash. Using that official genesis/period:
- round 33088141 was scheduled for 2026-10-15 12:36:27 UTC; the epoch 2 v1 release commit is timestamped 12:38:48 UTC;
- round 33090682 was scheduled for 2026-10-15 14:43:30 UTC; the epoch 2 v2 release commit is timestamped 14:45:09 UTC.

The release commit timestamps occur after their announced beacon slots. This is only a chronology consistency check. The actual Drand round responses and BLS signatures were not fetched/verified in this environment. The Drand API host could not be resolved from the execution environment.

### Why full ceremony verification remains OPEN

The repository's documented `./ceremony.sh verify` checks far more than these pointer/signature checks: recompiles the circuits, replays the Phase 2 contribution chain, verifies release outputs, verifies contributor signatures against the custom allowlist and checks announced Drand beacon rounds. It was not run during this review because:
- the environment has Go 1.23.2, while the repository attestation records Go 1.26.2 tooling;
- Git LFS is not installed;
- raw LFS payloads were not downloaded;
- direct Drand API DNS resolution failed.

No claim is made that the full transcript has been independently replayed or that the Drand BLS signatures were verified.

## 3. Production matching still missing

Even with the stronger repository evidence, the following remain unknown:
- whether any named bank's Hub/Sovereign deployment currently runs epoch 2 verifier bytecode;
- deployed verifier addresses, bytecode/source version and proving service release IDs;
- whether all institutions in a given network upgraded together to the same key/verifier release;
- which Enygma Institutional customer actually uses scoped regulator access, and its key custody/revocation boundary;
- deployment API gateway/SSO/network ACL and actual Auditor Explorer user-role implementation;
- production CTS client certificate policy, per-RPC authorization, KMS key policy and process isolation.

**Overall conclusion:** public repository evidence now supports a multi-contributor epoch 2 trusted-setup process with six manually verified SSH signatures and consistent LFS pointer hashes. This is stronger than a manifest-only claim, but it does not prove end-to-end cryptographic transcript verification or production deployment adoption.
