# Initial evidence review — 17 December 2026

## Purpose and status

This is the first source-screening pass for Week 3. It is not the final provider adjudication and not an article draft. Claims remain provisional until deployment-specific checks and raw source captures are complete.

## Current shortlist

1. Rayls — Rayls Private Network / Rayls Sovereign.
2. Kaleido — Permissioned Chains / managed Hyperledger Besu infrastructure.
3. Ava Labs / AvaCloud — Avalanche L1 and managed infrastructure.

Do not expand the primary shortlist unless a candidate fails an eligibility gate or new evidence materially changes the comparison.

## Rayls — initial findings

### Architecture

Rayls documentation describes a Private Network as multiple institution-operated Rayls Sovereign chains connected through a central Hyperledger Besu Private Network Hub. The Hub is run by a separately identified Private Network operator. Each institution also runs a private relayer and Cryptographic Trust Suite (CTS). Sources: RAYLS-001 and RAYLS-002.

An important current-version distinction: Rayls documentation says Sovereign moved to Axyl in July 2026, with the execution client moving from Geth to Reth; the Private Network Hub remains a Besu chain using proof of authority. Therefore, do not describe the entire Rayls Private Network as a Besu-based EVM network. The architecture is mixed: Axyl/Reth for Sovereign and Besu for the Hub. Sources: RAYLS-002 and RAYLS-003.

### Governance, privacy and oversight

Current Rayls documentation describes two separate authorization domains. The Private Network Hub has its own `RaylsAccessManagerV1`, and every participant's Sovereign chain has another independent instance. The Hub operator receives `ADMIN` on the Hub when it deploys the Hub contracts; each institution receives `ADMIN` on its own Sovereign chain. A Hub role does not grant rights on a Sovereign chain, and vice versa. Sources: RAYLS-013, RAYLS-016 and RAYLS-020.

The reference Hub deployment script assigns the deployment signer to `initialOwner`, initializes the Hub AccessManager with that address, then registers an operator participant on chain ID `999` named `Auditor` with role value `2` and sets its view public key. `ParticipantStructs` defines role value 2 as `AUDITOR`. This is reference deployment code, not proof of a specific customer's live configuration. Sources: RAYLS-018 and RAYLS-012.

The official roles documentation makes a crucial distinction between an on-chain role label and audit visibility:
- The participant-registry `AUDITOR` role is assigned to the operator's own participant entry (chain ID 999). The documentation says the code does not treat it differently from a normal participant for transaction checks.
- The Hub business role `NETWORK_AUDITOR` and Sovereign business role `AUDITOR` are registered in the reference activation scripts, but those scripts do not map contract function selectors to them.
- The Hub's `PRIVATE_NETWORK_OPERATOR` role controls participant management, token approval and template actions; `COMPLIANCE_OFFICER` is mapped to freeze/unfreeze token functions. The Sovereign's `PRIVACY_NODE_OPERATOR` and `BANK_EMPLOYEE` roles are mapped to operational functions.
- Participant message validation in the inspected source checks registration and ACTIVE status; it does not use the participant role field as the gate for message validity.

The documented default audit model is therefore not a separate auditor holding an independent, narrowly scoped key. The operator's governance services hold the network view secret key. When an institution joins, its key service encrypts that institution's view private key to the operator. The operator's listener can decrypt cross-chain messages, Enygma transfers and DvP terms routed through the Hub. Activity that remains inside one Sovereign chain does not reach the Hub. A view key provides read access, not spending authority. The Auditor Explorer is an operator-run tool and can be shared with users the operator authorizes. Sources: RAYLS-004, RAYLS-007, RAYLS-008, RAYLS-013 and RAYLS-014.

This must be explained accurately for a compliance reader: the default documented Hub design gives the operator network-wide visibility into cross-chain activity. The role name `NETWORK_AUDITOR` does not itself provide a distinct data view in the reference mapping. The docs say customer-specific scoped auditor access or governance rules can be developed, while the Enygma Institutional product page describes scoped regulator view access. We have not established which specific production deployment or configuration that product-page claim describes. Treat this as an open deployment/scope question, not as a contradiction that can be resolved by assumption. Sources: RAYLS-011, RAYLS-017 and RAYLS-002.

### Enygma Public versus Enygma Institutional

Enygma Public is explicitly a testnet pilot on Rayls Public Chain Testnet and uses test tokens with no value. The official documentation says the deployment's auditor can inspect shielded payments. Sources: RAYLS-006 and RAYLS-010.

Rayls' Enygma Institutional product page separately claims production use in Rayls Sovereign chains and describes read-only regulator access scoped to an account or time period. This appears different from the Private Network documentation, which says the current Private Network audit access is network-wide and does not offer scoped view keys. Do not reconcile these claims by assumption. Treat them as a product/scope/version/configuration distinction to investigate. Sources: RAYLS-011, RAYLS-017 compared with RAYLS-004, RAYLS-005, RAYLS-007, RAYLS-013 and RAYLS-014.

### Initial code inspection

The upstream public repository `raylsnetwork/rayls-sovereign-contracts` was inspected at pinned commit:

`ed8863885c8ed5d5d317d47a34c063907192687a`

Sixteen source/test/deployment files were copied into this repository under `evidence/rayls/raw/20261217T-access-manager-source-review/`. The exact upstream paths, blob identifiers, and byte sizes are recorded in the folder's `INDEX.md`; the collection method is recorded in its manifest and log.

Static inspection of the pinned source indicates:
- `RaylsAccessManagerV1` exposes global role grants/revocations, per-function selector-to-role mappings, contract-scoped grants, role-admin/guardian configuration, delays, scheduling, and pause controls.
- `AccessManagerTypes` represents global and contract-scoped grants, role hierarchy, execution delay, managed-contract authority, and emergency pause state.
- `RaylsAccessManaged.restricted` calls an access-manager authorization check for the caller and function selector.
- `AccessManagerAuthLib.canCall` checks ADMIN, PUBLIC access for explicitly mapped selectors, global grants, and contract-scoped grants. A selector without an allowed-role mapping is denied to a non-admin caller (the source comment describes this as ADMIN-only).
- `AccessManagerRoleConfigLib` checks role-admin authority for role grants/revocations and selector permission configuration.
- `AccessManagerContractScopedLib` checks the configured managed-contract authority for contract-scoped role operations.
- `ParticipantStorageV1` marks participant/module management, participant status/role updates, audit-info setters, and key-agreement initiation as restricted.
- The upgrade authorization paths inspected in `RaylsAccessManagerV1` and `ParticipantCoreV1` require the corresponding access-manager/admin check.
- `AuditManagerV1` stores view-key public metadata and encrypted private-key material through the parent ParticipantStorage path.
- The preserved Foundry test source includes cases for initial admin setup, unauthorized callers, PUBLIC selectors, unmapped selector denial, role-specific access, execution/grant delays, and role-grant authorization. The test definitions have **not** been executed.

This establishes behavior represented in the pinned public source revision only. It does not prove deployed bytecode, live role configuration, actual production control ownership, CTS process isolation, or operational key custody. No Foundry/Hardhat tests were run. No deployed address was matched to this source commit. This is not a complete security audit. Finding: RAYLS-CODE-F001.

### Key open distinction

The code shows that ParticipantStorage governance and audit-key setter functions are restricted through the access-manager authority, while AuditManager module functions are additionally gated to ParticipantStorage. It does not by itself show which people, service identities, or workloads can invoke the authorized paths in an actual deployment. This is where source review must be followed by deployment/address/configuration and operational key-custody evidence.

## Kaleido — initial findings

Kaleido's product documentation explicitly offers Permissioned Chains and says it manages node lifecycle including provisioning and patching, with cloud and on-premises options. Its Besu page positions Besu for enterprise permissioned networks and explains the integration with Kaleido services. Sources: KAL-001 and KAL-002.

Bank Indonesia's December 2024 Project Garuda PoC report is the strongest institutional evidence collected in this pass. It states that the wholesale Rupiah Digital PoC evaluated Corda and Hyperledger Besu, with Kaleido supporting the Besu implementation. The report is explicitly a proof of concept. It describes:
- QBFT consensus for Kaleido Hyperledger Besu;
- validator rights assigned to participants predetermined by the central bank;
- encryption-based confidentiality and access-management functions;
- a four-entity model: Bank Indonesia plus Bank 1, Bank 2 and Bank 3, separated by Kubernetes namespaces in one cluster.

Relevant report pages inspected visually: report page 17 (PDF screenshot index 25), page 27 (PDF screenshot index 35), and page 32 (PDF screenshot index 40). Source: KAL-003.

Do not describe Project Garuda as production deployment or say Bank Indonesia adopted Kaleido for a live wholesale CBDC.

## AvaCloud — initial findings

Avalanche Builder Hub documents an EVM-compatible L1 compliance model with protocol-level controls for approved contract deployers, approved transaction senders, and an optional permissioned validator set. AvaCloud describes itself as a managed infrastructure and operations service for Avalanche L1s. Its Private L1 documentation distinguishes network-level restriction (approved-node synchronization and authenticated explorer access) from transaction-level privacy protocols. Sources: AVA-001, AVA-002 and AVA-003.

AvaCloud's case study identifies Oumla's private permissioned Avalanche L1 for five banks and two regulators. Oumla's own website says its Financial Chain facilitated nine repo trades and SAR 110M+ with five Saudi banks, and refers to Edaa and Muqassa integration. However, a June 8, 2026 Global Finance interview with Saudi Awwal Bank's chief innovation officer states that the August 2025 Islamic repo exercise was a PoC and that SAB was progressing toward a structured pilot. Sources: AVA-004, AVA-005 and AVA-006.

Therefore, the defensible status supported by the independent interview is **PoC, with a structured pilot being progressed as of June 8, 2026**. We have not verified whether that pilot subsequently completed. Do not call Oumla production unless a later independent source confirms it. Also verify the exact VM/EVM configuration of the Oumla network specifically; generic Avalanche L1 EVM capability does not prove a specific custom L1 configuration.

## Cross-provider observations

- Rayls: multi-ledger institutional design with Sovereign spokes and an operator-run Besu Hub; current docs state Axyl/Reth for Sovereign.
- Kaleido: managed infrastructure/provider model for permissioned Besu networks; Bank Indonesia provides a documented PoC reference.
- AvaCloud: managed/custom Avalanche L1 infrastructure with protocol-level permissioning; Oumla supplies a bank-facing network/use case on a private Avalanche L1.

These are different commercial and technical roles. The eventual article must compare like with like and state where the comparison is not symmetrical.

## Open questions before final adjudication

1. Rayls: verify current deployed Access Manager address/source correspondence and actual role configuration; do not assume the pinned source commit matches live deployment bytecode.
2. Rayls: reconcile Enygma Institutional product-page scoped regulator access with Private Network docs' network-wide operator view key and operator-as-auditor reference deployment.
3. Rayls: inspect CTS/view-key custody boundary, governance listener access controls, and service identity permissions.
4. Rayls: establish whether any public contract addresses can be tied to the pinned source revision and which chain/role they serve.
5. Kaleido: establish which Project Garuda functions were provided by Kaleido versus configured specifically for BI PoC, and what the current Permissioned Chains product supports.
6. AvaCloud: verify Oumla's exact EVM/VM configuration, operator responsibilities, node topology, and present pilot status after June 2026.
7. All providers: identify deployment-specific bank evidence separately from generic provider capabilities.

## Collection limitations

- Some Rayls documentation pages were accessible through search-indexed content but direct page opening was unavailable in the web reader. Source URLs are recorded; full-page byte-for-byte archives are not yet in the repository.
- The Bank Indonesia PDF pages were visually inspected using the PDF screenshot tool, but the original PDF binary has not yet been committed to this repository.
- The AvaCloud Oumla case-study page was surfaced by the official case-study index and search, but the direct page open was unavailable.
- No live RPC queries, testnet transactions, deployed contract inspections, or code tests were performed in this initial pass.


## Follow-up source reconciliation — 17 December 2026

### Rayls and Núclea Chain

The initial review understated the available attribution evidence. Núclea's 2024 Sustainability Report says receivables tokenisation on Núclea Chain began with AmFi. The Nexa/Fintrender Brazil Tokenization Report 2025 says Rayls zero-knowledge technology powers Núclea Chain and describes segregated EVM-compatible ledgers. A December 2025 Rayls-hosted AMA featuring Núclea's Head of Digital Assets says production on Rayls began in June 2024. Together these sources support a layered attribution: Núclea Chain is the customer-branded platform, Rayls/Parfin is the described underlying EVM/permissioned technology, and AmFi is named as a receivables-tokenisation partner. This is credible triangulation, not independent on-chain proof of go-live or volume metrics.

### Kaleido / Paladin

The governance review now separates Paladin privacy domains:
- Noto uses a designated notary that validates/submits transactions and can see all token balances/transfers; participants see only their own transactions.
- Pente confines private EVM state to group members. The pinned implementation at Paladin commit 67b3c0cf builds an endorsement plan for all group members and comments that the threshold is 100%. A submitting node's transaction signature is distinct from the group-member endorsements.
- Standard Zeto uses ZK proofs without a trusted co-signer. A specific Zeto_AnonEncNullifierNonRepudiation variant adds an owner-set authority/arbiter key that can decrypt ownership/transfer envelope information. This is variant-specific, not a universal Zeto auditor model.

No named bank's deployed Paladin domain, Noto notary, Pente privacy group, Zeto arbiter or key custody was inspected.

### AvaCloud / Oumla

The generic Encrypted ERC source stores one current auditor address/public key per token-contract instance, selected by the contract owner. This is not a global L1 regulator role. Oumla's actual deployed token contract owners, auditor assignments, verifier addresses and key custody remain unknown. The public Encrypted ERC repository also records a verifier-key/circuit consistency concern at its August 31, 2026 commit; no evidence currently ties that source state to Oumla's deployed contracts.

## Current evidence boundary

The comparison matrix is populated at the provider/product/source level. It is not a final deployment adjudication. Remaining blockers are named-deployment configuration: Rayls governance API/Explorer perimeter and CTS deployment metadata; Kaleido/BI sandbox and selected Paladin domains; AvaCloud/Oumla VM, validator/key control, auditor/verifier deployment, and structured-pilot status.
