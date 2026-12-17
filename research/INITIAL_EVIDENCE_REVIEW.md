# Initial evidence review — 17 December 2026

## Purpose and status

This is the first source-screening pass for Week 3. It is not the final provider adjudication and not an article draft. Sources were reviewed on 2026-12-17. Claims below remain provisional until collection artifacts and deployment-specific checks are complete.

## Current shortlist

1. Rayls — Rayls Private Network / Rayls Sovereign.
2. Kaleido — Permissioned Chains / managed Hyperledger Besu infrastructure.
3. Ava Labs / AvaCloud — Avalanche L1 and managed infrastructure.

Do not expand the primary shortlist unless a candidate fails an eligibility gate or new evidence changes the comparison materially.

## Rayls — first findings

### Architecture

Rayls documentation describes a Private Network as multiple institution-operated Rayls Sovereign chains connected through a central Hyperledger Besu Private Network Hub. The Hub is run by a separately identified Private Network operator. Each institution also runs its private relayer and Cryptographic Trust Suite (CTS). Sources: RAYLS-001 and RAYLS-002.

An important current-version distinction: Rayls documentation says Sovereign moved to Axyl in July 2026, with the execution client moving from Geth to Reth; the Private Network Hub remains a Besu chain using proof of authority. Therefore, do not describe the entire Rayls Private Network as a Besu-based EVM network. The architecture is mixed: Axyl/Reth for Sovereign and Besu for the Hub. Sources: RAYLS-002 and RAYLS-003.

### Governance, privacy and oversight

Current Rayls documentation says the operator's governance services hold a network view secret key. Each participant's view private key is encrypted to the operator when it joins. The governance listener can decrypt cross-chain traffic passing through the Hub, including Enygma transfers and DvP terms. It cannot see transactions that remain inside a participant's Sovereign chain and the view keys do not provide spending authority. Sources: RAYLS-004, RAYLS-005, RAYLS-007 and RAYLS-008.

This is a material architectural fact for bank risk assessment. The report must explain the operator's oversight role plainly and must not imply that an auditor is necessarily a separate independent party with narrowly scoped permissions in every deployment.

### Enygma Public versus Enygma Institutional

Enygma Public is explicitly a testnet pilot on Rayls Public Chain Testnet and uses test tokens with no value. The official documentation says the deployment's auditor can inspect shielded payments. Sources: RAYLS-006 and RAYLS-010.

Rayls' Enygma Institutional product page separately claims production use in Rayls Sovereign chains and describes read-only regulator access scoped to an account or time period. This appears different from the Private Network documentation, which says the current Private Network implementation has one network view-key pair, no scoped/configurable decryption levels, and the operator can read all cross-chain messages. Do not reconcile these claims by assumption. Treat them as a product/scope/version question to investigate. Source: RAYLS-011 compared with RAYLS-004, RAYLS-005 and RAYLS-007.

### Initial code inspection

The upstream public repository raylsnetwork/rayls-sovereign-contracts was inspected at commit:

`ed8863885c8ed5d5d317d47a34c063907192687a`

The following exact source files were copied into this repository under `evidence/rayls/raw/20261217T-access-manager-source-review/`:
- `RaylsAccessManagerV1.sol`
- `AccessManagerTypes.sol`
- `ParticipantStorageV1.sol`
- `AuditManagerV1.sol`

Initial static inspection indicates:
- RaylsAccessManagerV1 exposes role grant/revoke, role hierarchy, selector-to-role mapping, contract-scoped grants, and contract pause controls.
- AccessManagerTypes defines global and contract-scoped grants, role administrators/guardians, execution delays, and managed-contract selector permissions.
- ParticipantStorageV1 marks governance functions such as participant management and audit/key data setters as restricted.
- AuditManagerV1 stores audit/view public-key metadata and encrypted view private-key material passed through the participant storage layer.

This is a read-only source inspection only. No Foundry/Hardhat tests were executed. No deployed contract address or bytecode was matched to this commit. It is not a complete security audit and does not establish live production configuration. Finding: RAYLS-CODE-F001.

## Kaleido — first findings

Kaleido's product documentation explicitly offers Permissioned Chains and says it manages node lifecycle including provisioning and patching, with cloud and on-premises options. Its Besu page positions Besu for enterprise permissioned networks and explains the integration with Kaleido services. Sources: KAL-001 and KAL-002.

Bank Indonesia's December 2024 Project Garuda PoC report is the strongest institutional evidence collected in this pass. It states that the wholesale Rupiah Digital PoC evaluated Corda and Hyperledger Besu, with Kaleido supporting the Besu implementation. The report is explicitly a proof of concept. It describes:
- QBFT consensus for Kaleido Hyperledger Besu;
- validator rights assigned to participants predetermined by the central bank;
- encryption-based confidentiality and access-management functions;
- a four-entity model: Bank Indonesia plus Bank 1, Bank 2 and Bank 3, separated by Kubernetes namespaces in one cluster.

Relevant report pages inspected visually: page 17 (PDF screenshot index 25), page 27 (PDF screenshot index 35), and page 32 (PDF screenshot index 40). Source: KAL-003.

Do not describe Project Garuda as production deployment or say Bank Indonesia adopted Kaleido for a live wholesale CBDC.

## AvaCloud — first findings

Avalanche Builder Hub documents an EVM-compatible L1 compliance model with protocol-level controls for approved contract deployers, approved transaction senders, and an optional permissioned validator set. AvaCloud describes itself as a managed infrastructure and operations service for Avalanche L1s. Its Private L1 documentation distinguishes network-level restriction (approved-node synchronization and authenticated explorer access) from transaction-level privacy protocols. Sources: AVA-001, AVA-002 and AVA-003.

AvaCloud's case study identifies Oumla's private permissioned Avalanche L1 for five banks and two regulators. Oumla's own website says its Financial Chain facilitated nine repo trades and SAR 110M+ with five Saudi banks, and refers to Edaa and Muqassa integration. However, a June 8, 2026 Global Finance interview with Saudi Awwal Bank's chief innovation officer states that the August 2025 Islamic repo exercise was a PoC and that SAB was progressing toward a structured pilot. Sources: AVA-004, AVA-005 and AVA-006.

Therefore, current classification is POC with a structured-pilot transition reported as of 2026-06-08. Do not call Oumla production unless a later independent source confirms the pilot's completion. Also verify the exact VM/EVM configuration of the Oumla network specifically; the generic Avalanche L1 platform supports EVM-compatible deployments, but one must not infer every custom L1's configuration from platform capability alone.

## Cross-provider observations

- Rayls: a multi-ledger institutional design with Sovereign spokes and an operator-run Besu Hub.
- Kaleido: a managed infrastructure/provider model for permissioned Besu networks; Bank Indonesia provides a documented PoC reference.
- AvaCloud: managed/custom Avalanche L1 infrastructure with protocol-level permissioning; Oumla supplies a bank-facing network/use case on a private Avalanche L1.

These are different commercial and technical roles. The eventual article must compare like with like and state where the comparison is not symmetrical.

## Open questions before final adjudication

1. Rayls: verify current deployed Access Manager address/source correspondence and actual role configuration.
2. Rayls: reconcile Enygma Institutional product-page scoped auditor access with Private Network docs' network-wide operator view key.
3. Rayls: inspect the CTS/view-key custody boundary and governance listener access controls; distinguish public docs from source/code evidence.
4. Kaleido: establish which functions in Project Garuda were provided by Kaleido versus configured specifically for the BI PoC, and what current Permissioned Chains product supports.
5. AvaCloud: verify Oumla's exact EVM/VM configuration, operator responsibilities, node topology and present pilot status after June 2026.
6. All providers: identify deployment-specific bank evidence separately from generic provider capabilities.

## Collection limitations

- Some Rayls documentation pages were accessible through search-indexed content but direct page opening was unavailable in the web reader. Source URLs are recorded; full-page byte-for-byte archives are not yet in the repository.
- The Bank Indonesia PDF pages were visually inspected using the web PDF screenshot tool, but the original PDF binary has not yet been committed to this repository.
- The AvaCloud Oumla case-study page was surfaced by the official case-study index and search, but the direct page open was unavailable.
- No code tests, RPC queries, testnet transactions, or live deployment inspections were performed during this initial pass.
