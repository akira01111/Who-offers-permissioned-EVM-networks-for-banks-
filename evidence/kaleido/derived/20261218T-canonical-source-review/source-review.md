# Kaleido source review — canonical integration

**Review date:** 2026-12-18  
**Repository branch:** `research/kaleido-evidence-integration-2026-12-18`  
**Scope:** Project Garuda PoC evidence; plan-tier governance; Blockchain Application Firewall; historical Tether monitor/notary/sentry design.

## Provenance note

This review is based on the official sources listed below and source content inspected on 2026-12-18. The user collected original HTML files and derived text in a separate Codespaces environment under account `akira2240`. Those raw bytes have **not** been transferred into this canonical repository in this change. The SHA-256 values printed by the secondary Codespace are therefore not represented here as canonical archived-file hashes.

The Bank Indonesia PDF was reviewed from its official public URL, including page images and extracted text. Its original PDF binary is **not yet archived in this repository**. This review note records page references and interpretation limits; it is not a substitute for the original PDF archive.

## Source register additions

| Source ID | Source | Publisher | Access date | Status in canonical repository |
|---|---|---|---|---|
| KAL-016 | https://www.kaleido.io/pricing | Kaleido | 2026-12-18 | SCREENED; raw HTML remains in secondary Codespace |
| KAL-017 | https://www.kaleido.io/blockchain-platform/blockchain-application-firewall | Kaleido | 2026-12-18 | SCREENED; raw HTML remains in secondary Codespace |
| KAL-018 | https://docs.kaleido.io/kaleido-services/tether/whitepaper.pdf | Azeem Ahmed and Jim Zhang; hosted by Kaleido Docs | 2026-12-18 | SCREENED; PDF inspected online, binary not archived here |
| KAL-019 | https://www.kaleido.io/blockchain-blog/consensys-unveils-kaleido-in-collaboration-with-aws-to-simplify-enterprise-blockchain-adoption | Kaleido | 2018-05-15 | SCREENED; raw HTML remains in secondary Codespace |

## A. Bank Indonesia Project Garuda — source KAL-003

**Report:** *Project Garuda: Proof of Concept (PoC) Report — Wholesale Rupiah Digital Cash Ledger*, December 2024.  
**Official URL:** https://www.bi.go.id/en/rupiah/digital-rupiah/Documents/Laporan_POC_Proyek_Garuda_EN.pdf

### Printed page 16 — onboarding and bootnode authority

The report says Kaleido Hyperledger Besu adds a new node using a bootnode and genesis file. It states that both the Corda CENM and the Besu bootnode are under Bank Indonesia's authority. A new Besu node is initiated from a genesis file owned by the bootnode; the bank modifies the network configuration and establishes communication with the new node so the configuration can be synchronized.

### Printed page 17 — QBFT and tested privacy options

The report identifies Kaleido Hyperledger Besu's consensus as QBFT, a proof-of-authority algorithm, with validation rights assigned to participants predetermined by the central bank. It says a trusted-validator supermajority is required. The report also says a confidential UTXO model with a Notary was implemented in the PoC, while ZKP is a possible further-exploration approach.

### Printed page 33 — validator threshold

The report describes trusted validators and states that a supermajority of **more than two-thirds** of the trusted validators not assigned to block creation must sign before the created block can be added to the blockchain.

### Printed page 35 — permissioning and private-data transport

The report distinguishes node-based and account-based access control. Node-based control manages whether a node can connect. Account-based controls govern onboarding, account freezing and limits on transaction activity. It also distinguishes local node whitelists from on-chain smart contracts that regulate account roles.

The Private Data Manager connects to the private-transaction network using mutual TLS for secure point-to-point data transmission.

### Printed pages 36–37 — privacy limitation

The report describes the encrypted-data/Private Data Manager approach, but explicitly says transaction events can reveal details of encrypted transactions through event subscriptions. The report therefore states that this approach failed its first privacy criterion: only the sender and receiver should know the transaction.

The report separately describes Confidential UTXO with a Notary as explored in the PoC and ZKP as a further privacy exploration. Do not represent ZKP as a production feature.

## B. Pricing and plan entitlement — source KAL-016

The current Kaleido pricing matrix places the following features at these plan levels:

| Feature | Starter | Developer | Business | Enterprise |
|---|---|---|---|---|
| Decentralized Consortium Networks | No | No | Yes | Yes |
| Manage Governance Policies by Org | No | No | No | Yes |
| Customize the Network Validators | No | No | No | Yes |

This is a vendor-published feature matrix. It does not identify the plan bought by a named bank or prove the feature is enabled in a customer tenant. The plan matrix should be described as current published plan eligibility, not deployment evidence.

## C. Blockchain Application Firewall — source KAL-017

Kaleido describes BAF as an application authentication and authorization layer for blockchain resources. Its documentation states that BAF:
- integrates with OpenID Connect / IAM identity providers;
- allows low-level blockchain permissions to be embedded in user-authentication tokens;
- supports OAuth-based application authentication;
- provides an Ethereum JSON-RPC API surface;
- accepts or rejects JSON-RPC calls using rules at individual API endpoint or namespace level;
- can restrict privileged management APIs to administrative roles; and
- checks signing attempts against a rule set identifying which keys a connection may use, with static rules or dynamic rules based on JWTs from the application tier or IAM provider.

This is evidence of a documented product capability. It does not prove that BAF is deployed in any named bank tenant, and it is not evidence of on-chain sender allowlisting or transaction-payload confidentiality.

The reviewed material does not establish whether BAF and the EVM Gateway described in KAL-007 are the same component, separate components, or adjacent product layers. Do not merge their architectures without further evidence.

## D. Historical Tether state-integrity design — source KAL-018

**Paper:** *Enhanced Immutability of Permissioned Blockchain Networks by Tethering Provenance with a Public Blockchain Network*, by Azeem Ahmed and Jim Zhang. The PDF is marked “Consensys Confidential”; the hosted document does not establish a publication date in the reviewed copy.

The paper is a historical technical design for anchoring permissioned-chain state commitments to an Ethereum mainnet smart contract. Its roles must be kept distinct:

- **Monitor Node:** a read-only node within the permissioned network, described as run by an auditor or platform provider in a security-hardened container with no external access and audited maintenance access.
- **Notary:** an optional service that checks whether node-state commitments agree, announces discrepancies, and exposes APIs for verifying a block number/hash proof against an anchored state root. The paper says an auditor may deploy a subscriber to receive Notary announcements.
- **Sentry:** a separate analytics and policy-enforcement service. It consumes Notary announcements and protocol events, can trigger actions such as pausing an environment or notifying administrators, and records actions on mainnet.

The design supports a historical **state-integrity oversight** model. It does not establish an auditor key that decrypts private transaction payloads, nor does it prove that the design remains a current Kaleido product or was deployed for a named bank.

## E. Historical consortium voting announcement — source KAL-019

Kaleido's May 15, 2018 launch announcement says member organizations are onboarded under agreed governing policies and describes a new member joining through a voting policy enforced on the private chain. It says proof of the membership decision, including signatures and timestamps, could be anchored to the public Ethereum mainnet.

The announcement does not specify a numeric voting threshold, quorum, veto or appeal process. It is historical vendor material and does not prove that the same workflow remains the current product implementation.

## Finding disposition

| Finding | Disposition | Evidence scope |
|---|---|---|
| KAL-F016 | Added | BI PoC; node/account permissioning |
| KAL-F017 | Added | BI PoC; PDM/mTLS and event-subscription privacy failure |
| KAL-F018 | Added | BI PoC; QBFT trusted-validator threshold |
| KAL-F019 | Added | BI PoC; bootnode/genesis onboarding under BI authority |
| KAL-F020 | Added | BAF product capability |
| KAL-F021 | Added | Historical Monitor Node/Notary state-integrity design |
| KAL-F022 | Added | Historical Sentry policy-enforcement design |
| KAL-F023 | Added | Pricing-plan feature availability |
| KAL-F007 | Clarified | Member voting, historical announcement and plan-tier gating |
| KAL-F009 | Clarified | Historical state-integrity observer distinguished from transaction auditor |

## Evidence limitations still open

1. Original Bank Indonesia PDF binary and its SHA-256 are not yet archived in this repository.
2. Secondary Codespace raw HTML captures have not been mirrored into this repository.
3. No named Kaleido bank tenant, plan entitlement, BAF configuration or signing-key policy was inspected.
4. The current relationship between BAF and EVM Gateway is unresolved.
5. No current customer deployment of Tether Monitor Node, Notary or Sentry was established.
6. No current transaction-level scoped auditor key is established by these sources.
7. No voting quorum or veto rule is established by the 2018 announcement or current pricing matrix.
