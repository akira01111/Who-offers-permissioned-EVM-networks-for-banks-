# Who offers permissioned EVM networks for banks?

Independent, evidence-led research comparing **Rayls**, **Kaleido**, and **AvaCloud** as providers of permissioned EVM infrastructure relevant to banks.

## Research question
**Who offers permissioned EVM networks for banks?**

## Research objective
Identify what each provider actually offers; distinguish provider, underlying software/protocol, infrastructure host, and network operator; compare governance, permissioning, privacy, auditability, and institutional evidence; then explain where Rayls fits fairly.

## Primary shortlist
| Provider | Product / architecture under examination |
|---|---|
| Rayls | Rayls Private Network / Rayls Sovereign |
| Kaleido | Permissioned Chains / managed Besu infrastructure |
| Ava Labs / AvaCloud | Avalanche Evergreen L1 / managed custom L1 infrastructure |

This is a research shortlist, not a claim that the providers are equivalent or that their institutional examples represent production deployment.


## Secondary network/operator comparators — 2026-12-18

The primary provider shortlist above remains **Rayls, Kaleido, and AvaCloud**. A separate review now records adjacent institutional networks and operators without treating them as equivalent vendors:

- **SWIAT / RL1:** SWIAT is the Besu/EVM technology provider documented in the ECB's exploratory-work annex; RL1 is the member-owned cooperative network operator built on SWIAT's production-grade DLT base.
- **Swift Shared Ledger:** Swift-operated EVM/Besu shared ledger, with early-adopter live use reported in September 2026; final settlement remains under bank control on existing rails.
- **Fnality:** regulated wholesale settlement FMI. Besu appears in a 2021 technical statement, but the current EVM client is unverified.
- **Partior:** Quorum is verified only for the 2022 Project Dunbar prototype; the current production client is unknown.
- **Kinexys:** J.P. Morgan's 2024 whitepaper describes a Quorum-based, single-bank-operated platform; current topology/client is not reconfirmed.

Detailed review, source index, classification boundaries and unresolved questions: [Additional institutional EVM networks — evidence review](evidence/derived/20261218T-additional-networks-review/review.md).


## Evidence-first rule
Every material finding must trace to original source or artifact. Preserve raw JSON/API/RPC responses, original PDFs/source files, scripts, commands, logs, screenshots, derived CSV/JSON, and SHA-256 hashes. Never replace raw evidence with summaries. A re-fetch is a new run; do not overwrite an earlier capture.

## Evidence classifications
`VERIFIED_FACT`, `OFFICIAL_CLAIM`, `INDEPENDENT_EVIDENCE`, `POC_PILOT`, `INFERENCE`, `UNKNOWN`, `CONTRADICTED`.

## Repository map
- `research/` — brief, scope, methodology, provider register, findings, claim ledger.
- `sources/` — source register.
- `evidence/` — original and derived artifacts by provider and collection run.
- `tools/` — collection, parsing, and verification scripts.
- `analysis/` — comparison matrix and open questions.
- `publication/` — article outline, self-check, and eventual draft.

## Current status — 2026-12-18
- Workspace structure is initialized.
- Initial official/institutional source screening is recorded for all three providers.
- Sixteen Rayls Solidity, TypeScript, and test source files from a pinned upstream commit are preserved under `evidence/rayls/raw/20261217T-access-manager-source-review/`.
- A second source collection captured 29 governance-listener and CTS/relayer files in a secondary Codespace. The complete 36-file run archive (29 source snapshots plus manifest, checksum list, derived search output, pinned commit metadata and log) is now stored under `evidence/rayls/raw/20261217T083745Z_cts_access_boundary/` on primary `main` (commit `536a15bca313c967e7e4c877b10c06e84755f6eb`).
- Initial static inspection covers AccessManager roles, selector permissioning, ParticipantStorage governance gates, Hub deployment setup, and PNH/PN/PC role-audit tooling.
- The source-level review is not a deployed-contract check; no Foundry/Hardhat tests or live role audits have been run.
- Initial CTS review: governance listener source loads the operator PNH ML-KEM key and reconstructs participant view keys in memory; CTS at-rest encryption supports plaintext/AWS/GCP modes; CTS gRPC uses mTLS but no per-RPC identity authorization is wired in the inspected server path. Production configuration remains unknown.
- Bank Indonesia Project Garuda report pages were visually reviewed; original PDF binary is not yet archived here.
- Current Rayls docs specify operator-wide cross-chain visibility, no separate/scoped auditor key in the standard Private Network release, and no login/roles in the Auditor Explorer; deployment perimeter controls remain unverified.
- Rayls production setup docs require KMS-backed key services even though the CTS code supports a plaintext backend for local development; no live customer config has been checked.
- Núclea attribution is triangulated: its 2024 sustainability report records receivables tokenisation on Núclea Chain with AmFi; the Nexa/Fintrender 2025 report says Rayls ZK technology powers Núclea Chain; a Rayls-hosted AMA with Núclea's Head of Digital Assets says production since June 2024. This supports the customer-brand/underlying-tech relationship, but chain state and reported volumes are not independently verified.
- Kaleido now claims a current BI industry sandbox with a dozen banks; BI independently confirms the 2024 PoC and explicitly says its tested technology choices do not commit it to reuse. The new sandbox's provider/stack remains unverified.
- Oumla's September 2026 blogs add general EVM-compatible stack and hardware-backed institution-key claims, plus a 'settled' description of the August 2025 repo POC. ICMA still classifies the cash and sukuk legs as simulated; Oumla's post-June blog does not confirm completion of the later structured pilot. Exact L1 VM, validator and key custody remain unknown.
- Generic AvaCloud Encrypted ERC source has one owner-assigned auditor key per token-contract instance. The pinned repo's Aug 31 2026 commit also records a production verifier-key freshness/trusted-setup assurance issue, but no evidence matches this source state to Oumla's deployed verifier contracts.
- No live RPC query, deployed contract/bytecode match, testnet transaction, or current Oumla pilot status verification has been completed.
- Initial cross-provider governance/access-control matrix is populated in `analysis/COMPARISON_MATRIX.csv`; it separates consortium/portal identity, validator control, transaction authorization, transaction privacy, and auditor access. This matrix is complete at product/source level, not at named-deployment level.
- Kaleido Paladin oversight is domain-specific: Noto uses a full-visibility notary; Pente confines state to a group with all-member endorsement in the pinned implementation; standard Zeto uses ZK without a trusted co-signer, while a specific non-repudiation variant supports an owner-set arbiter key. These are distinct trust models, not one universal Paladin auditor role. Oumla's August 2025 repo exercise is independently catalogued by ICMA as a POC with simulated cash and collateral legs.
- No final provider adjudication or article draft exists.

## Integrity rules
- Never describe a PoC or pilot as production deployment.
- Never infer EVM compatibility from a generic "blockchain" or "enterprise" label.
- Permissioned participation does not automatically mean confidential transaction data.
- Record limitations and unknowns alongside positive findings.
- Never commit API keys, private keys, credentials, or sensitive personal data.


### Rayls production-boundary update — 2026-12-17
- The reference PNH Governance API registers `/audit/*` and `/flagged` without app-level JWT authentication; current Rayls docs say these endpoints return decrypted details and must remain on the operator network or behind an authentication gateway. No named production ingress/gateway configuration has been inspected.
- CTS gRPC uses mTLS/TLS 1.3, but the pinned server path has no visible per-RPC client-identity authorization; key-returning methods exist. Production client-certificate, service identity and network ACL controls remain unknown.
- Rayls gnark API epoch 2 manifest records 18 circuits, two Phase 2 contributors, signed attestations and Drand rounds 33088141/33090682; the contracts repo records corresponding verifier releases. No ceremony verify command or live deployment verifier match has been executed.
- Enygma Institutional's scoped-regulator product claim remains separate from the standard Private Network operator-wide audit model; the customer/deployment mapping is not independently verified.


### Rayls epoch 2 verification and auditor-model reconciliation — 2026-12-17
- Current Rayls architecture/design docs say standard Private Network production has a network-wide operator view key and no separate/scoped auditor key; custom access levels may be developed for a client-specific deployment. Older Auditor Explorer docs describe an Auditor-only private UI and privacy customization. We now separate UI/user access from cryptographic view-key scope; a named deployment remains needed.
- Six epoch 2 SSHSIG commits were independently verified against repository `allowed_signers`; LFS pointer OIDs match manifest for 36/36 Phase 2 files, 4/4 Phase 1 SRS files and 54/54 release raw-verifier/key files.
- Full `./ceremony.sh verify`, raw LFS payload hashing, Drand BLS verification and production deployed verifier matching remain incomplete.

- Reproducible verification scripts: `tools/verify/verify_epoch2_ssh_signatures.py` verifies the six archived SSHSIG commits against the repository allowlist; `tools/verify/verify_epoch2_manifest_pointers.py` compares epoch 2 manifest hashes with LFS pointer OIDs or hydrated payloads in a local gnark-api checkout.


- Rayls public docs state the CLI's Private Network stack is local development/demo only (all services bind to 127.0.0.1); public repos contain component source but no production install package or sizing/HA/DR tooling. Production deployments are customer-specific and arranged with Rayls. Public Rayls Mainnet RPC/Explorer (chain ID 72957) is the separate Public Chain, not bank Private Network evidence.
- Customer-side Núclea attribution is strengthened by its Aug 5 2024 launch post (Núclea Chain is a private blockchain for regulated finance) and Oct 16 2024 post (Rayls/Parfin is a crucial infrastructure partner). Exact chain configuration and live volume remain unverified.

- Núclea-side attribution improved: its own 2024 articles call Núclea Chain a private blockchain for regulated finance and name Rayls/Parfin as a crucial infrastructure partner; a named Núclea technology executive also attributes EVM smart-contract and asset-management infrastructure to Rayls. The exact deployed product/version and full Hub/Sovereign topology remain unverified.


- Enygma source reconciliation: the public account-based Institutional Payments package marks its audit subsystem design-only/not implemented and says its written design cannot provide scoped/revocable audit. The separate UTXO Retail Payments package implements per-user view-key escrow but is explicitly demo-only; its single-transaction and long-term audit sections remain TBD. The Enygma Institutional product page's scoped regulator claim is not mapped to a public implementation or named customer build.

- Enygma audit model nuance: the public account-based package marks audit design-only/not implemented, but the separate no-network Institutional browser demo models bank-to-regulator pairwise channel-key disclosure with cryptographic substitutions. It demonstrates a pair-level selective-disclosure concept, not production time-window or single-transaction scope. Retail UTXO per-user escrow remains a separate demo-only variant.

- Screened additional institutional EVM network/operator comparators in `evidence/derived/20261218T-additional-networks-review/review.md`; added source, provider, finding and open-question records. These additional sources remain SCREENED rather than raw-archived CAPTURED evidence.

## Medium companion materials — 2026-12-18

- [Table 1 — Third-party infrastructure providers](publication/TABLE_1_PRIMARY_INFRASTRUCTURE_PROVIDERS.md).
- [Table 2 — Institutional networks and operators](publication/TABLE_2_INSTITUTIONAL_NETWORKS_AND_OPERATORS.md).
- [Table 3 — Evidence status key](publication/TABLE_3_EVIDENCE_STATUS_KEY.md).
- [Index to the three Medium companion tables](publication/MEDIUM_COMPARISON_TABLE.md).
- [Repository evidence map](publication/REPOSITORY_EVIDENCE_MAP.md) — direct links from article discussions to finding IDs, source records, provider reviews and code inspections.
- The complete article draft is intentionally kept in the ChatGPT conversation, not committed to this repository.
- Follow-up source recheck: `evidence/derived/20261218T-followup-source-recheck/recheck.md`; added findings `RAYLS-F022` and `RL1-F002`.

