# Table 1 — Third-Party Permissioned EVM Infrastructure Providers

**Research cut-off:** 18 December 2026  
**Use:** Standalone companion table for the Medium article *Who Offers Permissioned EVM Networks for Banks?*

This table compares the three primary infrastructure providers. Product capability, source-level implementation, institutional evidence and unresolved deployment details are kept separate.

| Provider and role | Architecture and permissioning | Privacy, oversight and technical evidence | Institutional evidence and limitations |
|---|---|---|---|
| **Rayls / Parfin** — technology and infrastructure provider | Three environments: Rayls Sovereign (private, institution-operated EVM chain), Rayls Private Network (permissioned network connecting Sovereign chains), and Rayls Public Chain (permissionless). Current docs describe Reth execution with Axyl consensus on Sovereign and a Besu PoA Hub in the Private Network reference architecture. | Enygma uses zero-knowledge proofs and ML-KEM-768. The standard Private Network operator can read cross-network traffic. Standard documentation does not establish a separate cryptographically scoped auditor key. **Enygma Public is a testnet pilot.** | Núclea's investor-relations announcement names a partnership with Parfin and Mobiup for EVM-compatible infrastructure. A named Núclea executive in a Rayls-hosted case study attributes the components currently used to Rayls. Rayls reports production since June 2024 and around 40,000 receivables monthly; those metrics must remain attributed to Rayls. Exact customer product version, chain IDs, validator roster, deployed code and independent on-chain verification of the monthly metric remain unavailable. |
| **Kaleido** — managed infrastructure provider | Managed Permissioned Chains and Besu infrastructure with consortium governance and node-management tooling. Some governance and validator-customisation capabilities are restricted by plan. | Bank Indonesia's 2024 PoC used node- and account-based controls, QBFT and PDM/mTLS. BI also reported that event subscriptions could expose details of encrypted transactions. Paladin has separate Noto, Pente and Zeto trust models rather than one universal auditor model. | Bank Indonesia's December 2024 Project Garuda report confirms Kaleido-supported Besu was tested in a wholesale Rupiah Digital cash-ledger PoC. This is a PoC, not production adoption. Kaleido's later BI industry-sandbox claim has no equivalent confirmation from BI in the reviewed evidence. No named bank's production BAF, EVM Gateway, Paladin domain or auditor/key setup was inspected. |
| **Ava Labs / AvaCloud** — managed Avalanche L1 infrastructure; Oumla is the operator in the cited case study | Managed Avalanche L1 infrastructure supports permissioned EVM-compatible deployment. The exact VM and configuration on Oumla Financial Chain have not been independently inspected. | EncryptedERC source at pinned commit stores one current auditor address/public key per token-contract instance; assignment is owner-controlled and changes emit an event. This is a generic code-level finding, not proof of Oumla's deployment. | AvaCloud's case study describes a private permissioned Avalanche L1 for five banks and two regulators. SAB's CIO described the August 2025 nine-repo/SAR110m exercise as a PoC and said a structured pilot was being progressed in June 2026. Oumla's exact VM, deployed contract addresses, auditor identity/key custody, validator ownership and subsequent pilot completion remain unverified. A repository-level verifier-key assurance issue is not evidence of an Oumla deployment defect. |

## Evidence links

**Rayls**
- [Architecture finding — RAYLS-F022](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L79)
- [Núclea attribution — RAYLS-F013](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L45)
- [Enygma Institutional evidence boundary — RAYLS-F020](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L61)
- [Núclea source review](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/evidence/rayls/raw/20261217T-nuclea-chain-attribution-review/source-extracts.md)
- [Enygma implementation review](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/evidence/rayls/raw/20261217T-enygma-audit-implementation-review/source-extracts.md)

**Kaleido**
- [BI PoC findings — KAL-F016 onwards](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L63)
- [Canonical Kaleido source review](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/evidence/kaleido/derived/20261218T-canonical-source-review/source-review.md)

**AvaCloud**
- [Oumla and ICMA findings — AVA-F014 onwards](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L42)
- [EncryptedERC source review](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/evidence/avacloud/raw/20261217T-encrypted-erc-auditor-and-verifier-review/source-extracts.md)

**Archive note:** Links to source-register entries or derived reviews do not imply that every referenced HTML/PDF binary is archived. Source records marked `SCREENED` have been reviewed but may not have a raw artifact in the repository.
