# Who offers permissioned EVM networks for banks?

Among third-party providers, Rayls (Parfin), Kaleido, and AvaCloud (Ava Labs) are the three offerings assessed for banks seeking permissioned EVM infrastructure. SWIAT, RL1, Swift Shared Ledger, Fnality, Partior, and J.P. Morgan Kinexys are relevant institutional networks or bank-operated platforms rather than direct equivalents to those infrastructure vendors; Rayls' distinct fit is its institution-operated Sovereign EVM environments connected through permissioned Private Networks.

**Independent, evidence-led research into permissioned EVM infrastructure, institutional networks, governance, privacy, and auditability.**

Research question: **Who offers permissioned EVM networks for banks?**

Research cut-off: **18 December 2026**  
Primary providers: **Rayls (Parfin), Kaleido, and AvaCloud (Ava Labs)**  
Research repository: [GitHub](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-)

---

## Executive summary

The comparison focuses on network models, consortium and validator governance, transaction privacy, and the institutional evidence supporting each provider:

| Provider | Infrastructure model | Main institutional evidence reviewed |
|---|---|---|
| **Rayls / Parfin** | Institution-operated EVM environments connected through permissioned infrastructure | Núclea partnership and Rayls-reported production use |
| **Kaleido** | Managed permissioned Hyperledger Besu infrastructure and consortium tooling | Bank Indonesia's December 2024 Project Garuda PoC |
| **AvaCloud / Ava Labs** | Managed Avalanche Layer 1 infrastructure | Oumla's private financial-market network and its reported Islamic repo PoC |

These providers are not identical products. They differ in network architecture, operator responsibilities, governance, transaction privacy, and institutional evidence.

The research also covers SWIAT, RL1, Swift Shared Ledger, Fnality, Partior, and J.P. Morgan Kinexys. These are relevant institutional technology providers, shared-network operators, regulated financial-market infrastructures, or bank-operated platforms. They should not be presented as equivalent third-party infrastructure vendors.

The objective is not to rank providers by marketing claims. It is to establish what the public evidence supports, what has been independently inspected, and what remains deployment-specific or unknown.

## Research scope

The comparison examines:

1. EVM execution architecture and network topology.
2. Network membership, validator admission, and governance.
3. Application, RPC, transaction, and contract-level permissioning.
4. Transaction confidentiality and data visibility.
5. Auditor and regulator access, including key custody.
6. Institutional evidence and deployment status.
7. The distinction between product capability, source-code implementation, PoC, pilot, and production operation.

The primary shortlist remains Rayls, Kaleido, and AvaCloud. Secondary networks and platforms are included to explain the broader institutional landscape, not to expand the primary provider comparison indiscriminately.

## Key research findings

### Rayls / Parfin

Rayls documents three interoperable environments: institution-operated Sovereign/Privacy Nodes, permissioned Private Networks, and a separate permissionless Public Chain.

The current architecture documentation describes Reth execution with Axyl consensus on Sovereign, while the Private Network Hub continues to use Hyperledger Besu with Proof of Authority in the documented reference architecture.

The privacy review distinguishes operator visibility from regulator-designated auditor access. Current standard Private Network documentation describes network-wide operator visibility into cross-network messages and Enygma transfers, without a separate cryptographically scoped auditor key in the standard production reference model. Activity confined to an institution's own Sovereign chain remains local to that chain.

**Enygma Public is a testnet pilot.** It must not be presented as proof of a production bank deployment or as evidence of the regulator-access configuration of a private institutional network.

The Núclea evidence is triangulated through customer-side partnership material, a named Núclea executive's technical attribution, and Rayls-hosted publications. Rayls reports production use since June 2024 and tokenisation activity approaching R$1 billion. The reported metrics and exact production topology have not been independently verified on-chain.

Technical reviews cover AccessManager roles and selector-based permissions, governance services, CTS/key-handling paths, and Enygma implementation variants. These are source- and documentation-level findings; they are not a deployed-contract or named-customer configuration audit.

Detailed records:
- [Rayls findings register](research/FINDINGS_REGISTER.csv)
- [Rayls provider governance review](research/PROVIDER_GOVERNANCE_REVIEW.md)
- [CTS key-custody review](research/CTS_KEY_CUSTODY_REVIEW.md)
- [Núclea source review](evidence/rayls/raw/20261217T-nuclea-chain-attribution-review/source-extracts.md)
- [Enygma implementation review](evidence/rayls/raw/20261217T-enygma-audit-implementation-review/source-extracts.md)
- [Follow-up Rayls architecture review](evidence/derived/20261218T-followup-source-recheck/recheck.md)

### Kaleido

Kaleido provides managed permissioned Hyperledger Besu infrastructure, network provisioning, and consortium-management capabilities.

Bank Indonesia's December 2024 Project Garuda report independently documents a Kaleido-supported Besu implementation tested in a wholesale Rupiah Digital cash-ledger PoC. The reviewed report covers QBFT consensus, node and account permissioning, Private Data Manager/mTLS, and a transaction-event privacy limitation.

This is evidence of a central-bank-led PoC, not production adoption.

The additional review covers Kaleido's published plan-tier restrictions, Blockchain Application Firewall, historical Tether monitor/notary/sentry design, and Paladin's domain-specific privacy and oversight models.

Paladin's Noto, Pente, and Zeto models have different trust and visibility assumptions. They should not be described as one universal auditor or regulator-access mechanism.

Detailed records:
- [Kaleido findings register](research/FINDINGS_REGISTER.csv)
- [Canonical Kaleido source review](evidence/kaleido/derived/20261218T-canonical-source-review/source-review.md)
- [Provider governance review](research/PROVIDER_GOVERNANCE_REVIEW.md)
- [Open Kaleido research questions](analysis/OPEN_QUESTIONS.md)

### AvaCloud / Ava Labs

AvaCloud provides managed Avalanche Layer 1 infrastructure. Its Oumla case study describes a private permissioned network for an institutional financial-market use case involving banks and regulators.

The August 2025 Islamic repo exercise is classified as a proof of concept. ICMA's June 2026 report records the reported SAR 110 million exercise with simulated tokenised-deposit cash and sukuk collateral legs. This must not be represented as verified real-money settlement or commercial production volume.

The EncryptedERC source review identifies an owner-controlled auditor assignment and update mechanism, with one current auditor address and public key stored per token-contract instance. This is a generic source-code finding, not proof of Oumla's deployed contract configuration.

The exact Oumla VM, chain configuration, validator control, auditor identity, key custody, and completion status of the later structured pilot remain unknown in the reviewed public evidence.

Detailed records:
- [AvaCloud findings register](research/FINDINGS_REGISTER.csv)
- [EncryptedERC source review](evidence/avacloud/raw/20261217T-encrypted-erc-auditor-and-verifier-review/source-extracts.md)
- [Oumla and ICMA evidence](evidence/avacloud/raw/20261217T-icma-oumla-status-review/ICMA-2026-Oumla-extract.md)
- [Open AvaCloud research questions](analysis/OPEN_QUESTIONS.md)

## Institutional networks and operators

The following entities are included as secondary comparators, not as equivalent third-party managed-EVM providers:

| Entity | Research classification | Main evidence boundary |
|---|---|---|
| **SWIAT** | Financial-sector DLT software and technology provider | ECB annex documents Besu/EVM architecture; technical details are attributed stakeholder information |
| **RL1** | Member-owned cooperative network operator | Current public information distinguishes cooperative members from validators; listed validators remain on the SWIAT Network pending intended migration |
| **Swift Shared Ledger** | Shared institutional ledger operator | Swift documents an EVM/Besu architecture and reports early-adopter use; settlement remains under bank control |
| **Fnality** | Regulated wholesale payment-system operator | Current regulated operation is documented; present-day EVM execution client remains unverified |
| **Partior** | Bank-consortium payments network | Quorum/EVM is verified for the 2022 Project Dunbar prototype; current production execution client remains unknown |
| **J.P. Morgan Kinexys** | Bank-operated deposit and payments platform | The 2024 whitepaper describes a Quorum-based, single-bank-operated platform |

Detailed source review:
- [Additional institutional EVM networks review](evidence/derived/20261218T-additional-networks-review/review.md)
- [Additional network findings](research/FINDINGS_REGISTER.csv)
- [Open research questions](analysis/OPEN_QUESTIONS.md)

## Cross-provider conclusions

Several distinctions recur across the research:

- EVM compatibility describes execution compatibility; it does not establish transaction confidentiality.
- Permissioned membership does not automatically mean that transaction payloads are private.
- Platform identity, consortium membership, validator admission, RPC authorization, contract permissions, and transaction privacy are separate control layers.
- Operator visibility must not be conflated with a regulator-controlled auditor role.
- A source-code inspection establishes what a particular source revision contains, not what is deployed in a named customer's production environment.
- A PoC, pilot, product announcement, or partnership does not independently establish production adoption.
- Token transfer, cash movement, settlement finality, and legal ownership records must be evaluated separately.

The comparison matrix records these layers separately and preserves unresolved questions rather than filling them with assumptions.

## Evidence and verification status

Research records use the following classifications:

| Classification | Meaning |
|---|---|
| `VERIFIED_FACT` | A specific document, source revision, or artifact was directly inspected |
| `OFFICIAL_CLAIM` | A provider, operator, bank, or institution publicly states the claim |
| `INDEPENDENT_EVIDENCE` | An institutional or independent source supports the claim |
| `POC_PILOT` | Evidence concerns a proof of concept or pilot |
| `INFERENCE` | A reasoned interpretation, not a directly observed fact |
| `UNKNOWN` | The reviewed evidence does not establish the detail |
| `CONTRADICTED` | Available evidence conflicts with or materially narrows the claim |

A source marked `SCREENED` has been reviewed, but its raw HTML or PDF binary may not yet be archived in this repository. A source marked `CAPTURED` has an associated collection record or archived artifact. See the source register and collection manifests for provenance.

### Evidence collected and inspected

- Sixteen Rayls Solidity, TypeScript, and test source files were preserved at a pinned upstream commit for the AccessManager review.
- Twenty-nine governance-listener and CTS/relayer source snapshots were collected in a secondary Codespace and archived with manifests, checksum records, metadata, and logs.
- Static source inspection covers AccessManager roles, selector permissions, ParticipantStorage governance gates, Hub deployment setup, and role-audit paths.
- The Bank Indonesia Project Garuda report was visually reviewed at relevant pages, including consensus, node onboarding, permissioning, and privacy sections. Its original PDF binary is not yet archived in the canonical repository.
- Kaleido documentation and source material were reviewed for consortium governance, plan eligibility, BAF, Paladin, and historical Tether oversight.
- Oumla's PoC status was cross-checked against the ICMA report and the SAB executive interview.
- Six epoch 2 SSHSIG commits were verified against the repository's `allowed_signers`.
- Manifest pointer OIDs matched 36/36 Phase 2 files, 4/4 Phase 1 SRS files, and 54/54 release raw-verifier/key files.

### Verification limitations

The following checks have not been completed:

- No Foundry or Hardhat test suite was run for the reviewed AccessManager source.
- No live Rayls Private Network RPC query or named customer deployment role audit was completed.
- No deployed contract bytecode was matched against the reviewed source revisions.
- No public testnet transaction was independently executed as part of this repository's Week 3 evidence run.
- The full epoch 2 ceremony verification command, raw LFS payload hashing, direct Drand BLS verification, and production deployed-verifier matching remain incomplete.
- No named production KMS, workload identity, certificate, network ACL, or key-custody configuration was inspected.
- Oumla's exact L1 VM, validator allocation, deployed EncryptedERC addresses, auditor identity, and later structured-pilot completion remain unverified.
- The original Bank Indonesia PDF binary and some secondary Codespace raw HTML captures have not been transferred to this canonical repository.

These limitations do not invalidate the inspected findings. They define the boundary between source-level or institutional evidence and deployment-specific verification.

## Research files

### Publication companion material

- [Table 1 — Third-party infrastructure providers](publication/TABLE_1_PRIMARY_INFRASTRUCTURE_PROVIDERS.md)
- [Table 2 — Institutional networks and operators](publication/TABLE_2_INSTITUTIONAL_NETWORKS_AND_OPERATORS.md)
- [Table 3 — Evidence status key](publication/TABLE_3_EVIDENCE_STATUS_KEY.md)
- [Companion table index](publication/MEDIUM_COMPARISON_TABLE.md)
- [Repository evidence map](publication/REPOSITORY_EVIDENCE_MAP.md)
- [Article outline](publication/ARTICLE_OUTLINE.md)
- [Quest self-check record](publication/SELF_CHECK.md)

The complete Medium article draft is intentionally maintained outside this repository. It is not a committed publication or final adjudication.

### Research registers and analysis

- [Provider register](research/PROVIDER_REGISTER.csv)
- [Findings register](research/FINDINGS_REGISTER.csv)
- [Claim ledger](research/CLAIM_LEDGER.csv)
- [Source register](sources/SOURCE_REGISTER.csv)
- [Comparison matrix](analysis/COMPARISON_MATRIX.csv)
- [Open research questions](analysis/OPEN_QUESTIONS.md)
- [Research methodology](research/METHODOLOGY.md)
- [Scope and criteria](research/SCOPE_AND_CRITERIA.md)
- [Stage 1 status](research/STAGE1_STATUS.md)

## Current project status — 18 December 2026

- Primary provider research, cross-provider comparison, and additional institutional network/operator reviews are documented in the repository.
- Findings, source records, and evidence reviews remain traceable through their registers and commit history.
- Three separate Medium companion tables and a repository evidence map are prepared.
- Research findings remain traceable through provider, source, and findings registers.
- The full article draft is maintained separately from the evidence repository; it is not presented as a committed or published artifact.
- Discord Self-check has not yet been completed on the final article draft.

## Integrity rules

1. Do not describe a PoC or pilot as production deployment.
2. Do not infer EVM compatibility from a generic blockchain or enterprise label.
3. Do not treat permissioned participation as proof of confidential transaction data.
4. Attribute provider-reported metrics and deployment claims to their publisher.
5. State source-code and deployment limitations alongside positive findings.
6. Preserve raw evidence, collection logs, manifests, and hashes.
7. Do not commit API keys, private keys, credentials, or sensitive personal data.
8. Do not turn source-level observations into claims of production vulnerabilities without deployment evidence and appropriate review.

## Repository structure

```text
.
├── README.md
├── research/
│   ├── RESEARCH_BRIEF.md
│   ├── SCOPE_AND_CRITERIA.md
│   ├── METHODOLOGY.md
│   ├── PROVIDER_REGISTER.csv
│   ├── FINDINGS_REGISTER.csv
│   ├── CLAIM_LEDGER.csv
│   ├── PROVIDER_GOVERNANCE_REVIEW.md
│   └── CTS_KEY_CUSTODY_REVIEW.md
├── sources/
│   └── SOURCE_REGISTER.csv
├── evidence/
│   ├── rayls/
│   ├── kaleido/
│   ├── avacloud/
│   ├── derived/
│   └── MANIFEST_TEMPLATE.json
├── analysis/
│   ├── COMPARISON_MATRIX.csv
│   └── OPEN_QUESTIONS.md
├── publication/
│   ├── ARTICLE_OUTLINE.md
│   ├── SELF_CHECK.md
│   ├── TABLE_1_PRIMARY_INFRASTRUCTURE_PROVIDERS.md
│   ├── TABLE_2_INSTITUTIONAL_NETWORKS_AND_OPERATORS.md
│   ├── TABLE_3_EVIDENCE_STATUS_KEY.md
│   ├── MEDIUM_COMPARISON_TABLE.md
│   └── REPOSITORY_EVIDENCE_MAP.md
└── tools/
    └── verify/
```

For the full file tree, see the repository's directory listing.
