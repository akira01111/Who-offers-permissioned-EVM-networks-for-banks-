# Provider governance, permissioning and privacy review

**Status:** initial evidence-led comparison; not final provider adjudication.  
**As of:** 2026-12-17.

## Why the control layers must be separated

A permissioned EVM network can have several distinct control layers:
1. consortium or organization membership;
2. node and validator admission;
3. application/API or RPC authentication;
4. transaction-sender and contract-deployer allowlists;
5. smart-contract function authorization;
6. transaction-payload confidentiality and selective disclosure;
7. auditor/regulator access and key custody.

A provider offering one layer does not automatically provide all the others. The matrix in `analysis/COMPARISON_MATRIX.csv` records the source-supported differences.

## Rayls

Rayls documents a multi-ledger design: institution-operated Sovereign chains connect through an operator-run Private Network Hub. The Hub and each Sovereign have independent AccessManager instances. Reference source assigns the Hub deployer as initial owner and registers the operator participant as Auditor; that source-level role must not be equated with a separately scoped regulator identity.

The current standard Private Network docs are explicit: the operator can read every cross-chain message and Enygma transfer through participant view keys; there is no separate auditor key and no scoped view key in the documented production release. Same-Sovereign activity stays local to the institution's chain. The Auditor Explorer itself has no login or role system; anyone able to reach it or the governance API can see all decrypted cross-chain records, so the operator must put those services behind its own network and authentication controls. This is an external deployment responsibility, not a UI-level permission model.

Source review of governance/CTS shows the operator listener loads its PNH ML-KEM key and reconstructs participant view keys in process memory. CTS code supports plaintext, AWS KMS and GCP KMS modes, but official production installation guidance says production key services must use KMS; the plaintext backend is part of the explicitly development-only local stack. The exact production KMS, IAM, secret-injection, certificate and network configuration remain unknown. CTS gRPC enforces mTLS/TLS 1.3, but the inspected server path does not wire method-level client identity authorization. The production docs' operator-network-only guidance for the governance API is a separate external control; it does not prove per-RPC auth on CTS.

There is a product-scope issue to preserve: Enygma Institutional marketing says a designated regulator can hold a scoped read-only view key by account or time period and claims the product is in production. That differs from the standard Private Network docs, which say no separate auditor key or scoped view keys exist in the production reference release. Until a named deployment and its key architecture are independently identified, do not describe scoped regulator access as a default feature of every Rayls Private Network.

**Interpretation:** Rayls differentiates itself through a multi-ledger bank network and a documented operator audit path. The key question is not whether an auditor label exists, but precisely which service has decryption capability, which chains/data it can inspect, and how that capability is constrained operationally.

## Kaleido

Kaleido combines managed Besu infrastructure, consortium membership/governance tools and the Paladin programmable EVM privacy stack. The evidence must be separated by layer and deployment status.

### Consortium membership and plan eligibility

Kaleido's Permissioned Chains product says existing consortium members can vote on new participants. The Platform API documents organization-scoped resources and delegated permissions such as `manage_envs`, `invite_orgs` and `create_signers`. The current public pricing matrix adds a material plan restriction:

| Feature | Starter | Developer | Business | Enterprise |
|---|---:|---:|---:|---:|
| Decentralized Consortium Networks | No | No | Yes | Yes |
| Manage Governance Policies by Org | No | No | No | Yes |
| Customize the Network Validators | No | No | No | Yes |

The feature matrix is vendor-published plan eligibility, not proof of which plan a named bank bought or what is activated in its tenant. The public sources still do not specify the current voting quorum, veto rights, appeal process or exact implementation of the vote.

Kaleido's May 15, 2018 launch announcement historically described new-member onboarding through a voting policy enforced on the private chain, with decision signatures and timestamps anchored to Ethereum mainnet. It does not state a numeric threshold or prove that this exact design is the current implementation.

### Project Garuda: independent PoC and its technical limits

Bank Indonesia's December 2024 Project Garuda report independently confirms testing of Kaleido-supported Hyperledger Besu. The report provides concrete detail:
- On printed page 16, BI says the Besu bootnode is under BI's authority and describes new-node onboarding using a genesis file owned by the bootnode.
- On printed page 17 and page 33, BI describes QBFT as PoA with trusted validators predetermined by the central bank; more than two-thirds of trusted validators not assigned to block creation must sign before a block is added.
- On printed page 35, BI distinguishes node-based permissioning from account-based permissioning. Node connection is controlled through local node whitelists; account roles are governed by on-chain smart contracts. The Private Data Manager connects to the private-transaction network using mutual TLS.
- On printed pages 36–37, BI says event subscriptions could still expose details of encrypted transactions, causing the tested encrypted-data/PDM model to fail its first privacy criterion.

The report also describes Confidential UTXO with a Notary as implemented/explored within the PoC and ZKP as a further-exploration approach. None of this is evidence of a production BI network. BI independently documents the 2024 PoC but does not thereby confirm Kaleido's separate later industry-sandbox claim or a commitment to reuse the PoC stack.

### Application and RPC authorization: EVM Gateway and BAF

Kaleido's infrastructure article describes an EVM Gateway that authenticates applications and enforces permissions on RPC calls. A separate Blockchain Application Firewall (BAF) product page describes OIDC/IAM integration, OAuth-based authentication, JWT-backed permissions, per-JSON-RPC endpoint or namespace rules, restrictions on privileged management APIs, and static or JWT-derived signing-key authorization.

Both descriptions concern application/RPC access boundaries. The reviewed public evidence does not establish whether BAF and EVM Gateway are the same component, separate services or adjacent product layers. Neither description by itself proves an on-chain transaction-sender allowlist or confidential transaction payloads. No named bank BAF configuration or signing-key policy was inspected.

### Paladin privacy and oversight models

Paladin remains an open-source LF Decentralized Trust project with Kaleido's claimed creator/lead-maintainer role and native platform integration. Its domains have different trust/visibility models:
- **Noto:** a designated notary validates and submits transactions and has full visibility into token balances/transfers; this is a transaction-path trust role, not automatically an independent read-only regulator.
- **Pente:** private EVM state is visible to privacy-group members. At the pinned implementation commit, all privacy-group members are in the endorsement set and the source comment states a 100% endorsement threshold. This is a Pente-specific source observation, not universal across Paladin domains.
- **Zeto:** standard ZK patterns do not require a trusted co-signer, while a specific non-repudiation variant encrypts an ownership/transfer envelope to an owner-selected arbiter key. This is variant-specific and does not prove a regulator controls the key.

### Historical Tether monitor/notary/sentry design

A Kaleido-hosted historical paper by Azeem Ahmed and Jim Zhang describes a **read-only Monitor Node** within a permissioned network, operated by an auditor or platform provider, and an Ethereum-mainnet Arbitrator contract that stores chain-state commitments. An optional **Notary** checks state agreement, emits signed discrepancy announcements and exposes block/hash-proof verification APIs. The paper says an auditor may subscribe to Notary announcements.

The paper describes **Sentry** separately as a real-time analytics and network-policy enforcement service that can take actions such as pausing an environment or notifying administrators, with actions recorded on mainnet. Sentry is not the auditor.

This is a historical state-integrity oversight design. It is not evidence that the Monitor Node decrypts private transaction payloads, provides a scoped regulatory view key, remains a current Kaleido feature, or was deployed for a named bank.

**Interpretation:** Kaleido's evidenced offering is broader than managed Besu hosting: it includes tiered consortium governance, application/RPC controls and a programmable EVM privacy stack. But the BI case is a PoC, BAF/Gateway evidence is product-level, and Tether is historical design material. A bank-grade conclusion still needs a named deployment's purchased plan, voting policy, gateway/BAF configuration, selected Paladin domain, key custody and any actual auditor/regulator disclosure model.


## Ava Labs / AvaCloud

Avalanche Evergreen documents EVM compatibility out of the box but also permits custom execution environments. Thus the platform can support permissioned EVM networks, but a named chain such as Oumla still needs deployment-specific proof of its VM.

Its control model separates the L1 Operator (control keys and administrator privileges), delegated precompile Admin/User roles, transaction-sender and contract-deployer allowlists, Validator Manager ownership, and AvaCloud portal Account Owner/User roles. AvaCloud documentation also distinguishes managed from third-party validators. These roles are not interchangeable.

Evergreen's default privacy description says transaction data is visible to the L1's validators. More granular transaction-level privacy requires additional mechanisms. AvaCloud's Private L1 options restrict node synchronization and Explorer/RPC access, but infrastructure-level access restrictions are not the same as encrypted transaction payloads or a separate auditor key.

Institutionally, AvaCloud's case study describes Oumla's private permissioned L1 and claims a private mainnet launch in July 2025. That must be kept separate from the banking workflow. ICMA's June 2026 report catalogues the August 2025 Oumla repo exercise as a POC: nine intraday repo trades including CCP-cleared Islamic repo, SAR 110 million, a simulated tokenised deposit cash leg and simulated sukuk collateral. SAB's CIO later said a structured pilot was being progressed as of June 8, 2026. Public sources reviewed through December 17, 2026 do not confirm its completion.

**Interpretation:** Oumla is credible institutional evidence for a bank-focused permissioned L1 and a multi-bank repo POC, but the evidence does not establish a commercial production repo workflow, live cash settlement, or the specific L1 VM.

## Comparative conclusion at this stage

- **Rayls:** strongest current evidence for multi-ledger bank architecture and a documented operator cross-chain audit capability; greatest remaining questions concern operational key custody, service isolation and production RPC authorization.
- **Kaleido:** strongest current evidence for managed Besu infrastructure combined with consortium governance and an integrated programmable EVM privacy stack (Paladin); remaining questions concern customer-specific governance, notary trust, group membership and auditor access.
- **AvaCloud:** strongest current evidence for an institution-facing permissioned L1 service with protocol-level allowlists and separable validator/operator roles; remaining questions concern Oumla's VM, key/validator control and post-POC business workflow status.

This is a product/source-level comparison only. It does not establish that any particular bank deployment has the exact features described by the provider documentation. See `analysis/OPEN_QUESTIONS.md` for deployment-level blockers and the corresponding raw/derived evidence folders for source details.


## Oumla September 2026 source reconciliation

Two Oumla company articles dated September 9, 2026 materially update the earlier status check. The repo article says the August 2025 exercise involving nine trades and more than SAR110m "settled". This is the same exercise ICMA classifies as a POC and for which ICMA records a simulated tokenised-deposit cash leg and simulated sukuk collateral. The company wording therefore documents Oumla's later description of the POC workflow; it does not independently establish actual cash movement through Edaa or legal transfer of the underlying sukuk. It also does not announce completion of the separate structured pilot that SAB's CIO said was being progressed in June 2026.

Oumla's other September article describes its overall stack as EVM-compatible and claims institution-held keys, hardware-backed key controls and transaction-approval workflows. It explicitly says its multi-signature architecture is still in build. These are general product claims; they do not prove the VM, genesis, key owners or validator configuration of the specific AvaCloud Oumla Financial Chain L1. AvaCloud's case study says Oumla currently runs the platform and that bank-operated validators are on the roadmap. Keep the actual Oumla chain VM, deployed key custody and validator control, and post-POC structured-pilot status as open questions.


## Núclea Chain product and underlying technology attribution

The apparent naming difference between Núclea Chain and Rayls should not be treated as evidence that they are unrelated. Núclea's own 2024 Sustainability Report says receivables tokenisation on Núclea Chain began in 2024 with AmFi. A 2025 Nexa/Fintrender industry report describes Núclea Chain as powered by Rayls zero-knowledge technology and using segregated EVM-compatible ledgers on permissioned DLT. A December 2025 Rayls-hosted AMA featuring Núclea's Head of Digital Assets says Núclea selected Rayls and that production began in June 2024. Together, these sources support a layered description: Núclea Chain is the customer-branded platform; Rayls/Parfin is the described underlying EVM/permissioned infrastructure; AmFi is named as a receivables-tokenisation partner.

This is credible triangulation, but not an independent chain-state or transaction-volume audit. The R$1bn cumulative figure and current 40,000 receivables/month figure remain attributed company/provider claims until matched to dated issuance records, contracts or a customer technical report. Do not describe them as independently verified on-chain metrics.


## Encrypted ERC auditor model and verifier-key assurance

AvaCloud's generic Encrypted ERC documentation says a designated regulator/auditor receives a separate encrypted transaction summary. Pinned source at ava-labs/EncryptedERC commit 8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1 shows one current auditor address and public key in each EncryptedERC contract instance. The contract owner assigns a registered user as auditor through an owner-only function; changing the auditor emits an AuditorChanged event. The transfer circuit checks the current auditor public key and includes an auditor-encrypted transaction summary. Therefore the source model is per token/contract instance, not a single global auditor for the whole Avalanche L1.

This is a more explicit designated-auditor mechanism than the standard Rayls Private Network's operator-wide key model. It is not yet proof of Oumla's live assignment. The Oumla case study says regulators see what their mandate covers, but the deployed contract owners, auditor addresses, token-contract boundaries and key-custody procedures are not public in the evidence collected.

A separate assurance concern exists in the public Encrypted ERC repository. Its main commit dated August 31, 2026 records that five committed production verifier keys were stale against the updated circuit source; the same commit says the attempted CI check was reverted and that newly generated keys using one contribution were not sufficient as a trusted production ceremony. The deployment scripts select production verifier factories, while the inspected CI workflow runs coverage and lint but no verifier/circuit consistency check. This is a repository-level assurance blocker, not proof that Oumla's deployed contracts are affected. Before claiming the Oumla deployment inherits this source, obtain its actual token/verifier addresses, bytecode, source version and multi-party trusted-setup transcript.


## Paladin's domain-specific oversight models

A single "Paladin auditor model" would be inaccurate. The pinned documentation/source review identifies three different trust models:

- **Noto:** a designated notary is built into the transaction path. It validates sender signatures and UTXO/value rules, submits every transaction and has full visibility over all balances/transfers. Participants see only transactions in which they are involved. The notary may be an issuer/custodian, but it is not automatically an independent read-only auditor.
- **Pente:** a subset of nodes shares an encrypted EVM environment. Only privacy-group members see state; non-members do not receive the group's private state. At Paladin commit 67b3c0c, transaction assembly collects endorsements from every group member and the code comment states a 100% threshold. Any member can submit, but all members endorse the exact state transition. A Besu docs comparison table abbreviates "who must sign" as "submitting node"; its Pente narrative and source distinguish the submitter signature from member endorsements. Do not quote the table alone.
- **Zeto:** standard ZK token transfers do not require a trusted co-signer. But Zeto is a family of token implementations, not one uniform visibility mode. The specific Zeto_AnonEncNullifierNonRepudiation variant encrypts ownership/transfer envelope data to a designated authority/arbiter key, set by the contract owner; only that authority can decrypt the protected ownership information. The KYC variant adds registry-membership proof and is not by itself an auditor decryption role.

Thus Paladin offers multiple options: notary oversight (Noto), shared group governance/data visibility (Pente), proof-based privacy without a trusted party (standard Zeto), and an authority-decryptable non-repudiation variant (selected Zeto implementation). These are product/source capabilities; no named bank deployment's actual domain, notary, privacy group, arbiter key or access scope has been verified.


## Rayls production API and CTS authorization boundary — 17 December 2026

The reference governance API route configuration is now corroborated by both current official endpoint documentation and pinned public source. The `/audit/*` route group and `/flagged` are registered without the JWT `RequireAuth` middleware; selected governance/balance/status routes use a JWT cookie. The current documentation marks the audit routes as requiring no application authentication and says audit responses include decrypted addresses and amounts. It instructs operators to keep the API on the operator network or put it behind an authentication gateway. Therefore, the application-level API boundary is not an independent per-user regulator identity layer. The external network/gateway boundary is critical. We have not inspected a named operator's actual ingress, firewall, gateway, source allowlist, rate limit, logging or transaction-level data filtering.

The CTS gRPC source still presents a distinct boundary: mTLS/TLS 1.3 with required client certificates, but no per-RPC certificate-identity/method authorization visible in the inspected server construction. The KeysService exposes methods returning private signing-key material and payment-spend secret bytes. This should be treated as a least-privilege assurance requirement: identify which relayer/governance workloads possess trusted certificates and what network/service-mesh policies constrain them. It is not evidence that an internet client or arbitrary peer can reach these methods.

## Positive Enygma trusted-setup evidence and production matching gap

The current public gnark API repository records epoch 2 of a Groth16 trusted-setup ceremony for 18 circuits, including a Phase 1 source from Perpetual Powers of Tau, two Phase 2 contributions (pp-rayls and ar-lime), signed attestations, contribution hashes and Drand quicknet beacon rounds 33088141 and 33090682. The contracts repository commit records verifier regeneration corresponding to the epoch 2 releases. This is positive repository-level evidence that a multi-contributor ceremony process was recorded, and it improves on treating the proving keys as merely single-party dev artifacts.

However, this review did not run `./ceremony.sh verify`, inspect the full cryptographic output independently, or match the latest verifier bytecode to any named bank's live Hub/Sovereign deployment. A stale line near the top of `docs/trusted-setup-ceremony.md` still says no production release has been made despite the repository manifest/releases; that documentation should be corrected or treated as stale. Do not state that all Rayls deployments use epoch 2 until release IDs and verifier bytecode are matched in a named environment.


## Rayls auditor application access versus cryptographic view-key scope — 17 December 2026

Current Rayls architecture and design-options documentation now makes the intended standard production boundary clearer: the operator's governance listener has the network-wide view secret and can decrypt all cross-chain messages and Enygma transfers; there is no separate auditor key or scoped decryption in the standard production release. The same current architecture page says configurable auditor-access levels or custom governance rules can be developed for a client's own deployment.

An older official Auditor Explorer guide describes the Explorer as a private tool accessible only by a Private Network Auditor and mentions privacy customization/delegation during setup. This does not by itself establish a separate cryptographic view key: it may describe application/user access, an earlier release or a client-specific configuration. We therefore distinguish (a) a user allowed to open the Explorer, (b) the gateway/API policy that lets the user query decrypted records, and (c) the cryptographic scope of the view key. The current standard release is network-wide; custom scoped access remains a named-deployment proof requirement.

The current search-indexed `Interacting with Rayls` API result describes `/audit/*` and `/flagged` as no-application-auth endpoints with decrypted response data and operator-network/authentication-gateway guidance. Direct opening in this review returned an older generic interaction overview. The pinned governance API router source independently shows those audit routes are registered without JWT middleware. This remains a reference API boundary, not proof of public internet exposure.

## Rayls Enygma epoch 2 — stronger repository verification

The public epoch 2 ceremony has now undergone a second, independent evidence pass:
- 6/6 SSHSIG commits (two registrations, two Phase 2 contributions, two epoch 2 release commits) were locally verified against the repository's custom `allowed_signers` Ed25519 keys;
- 36/36 Phase 2 LFS pointer OIDs match the corresponding per-circuit contribution hashes in the manifest;
- 4/4 Phase 1 SRS pointer OIDs match the manifest;
- 54/54 release raw-verifier and proving/verifying-key LFS pointer OIDs match the epoch 2 release output hashes;
- the two release commit timestamps occur after their respective Quicknet scheduled round slots.

The repository PR that introduced the ceremony records the important baseline: epoch 1/v1 had only one Phase 2 contributor and was described as trustworthy only if Rayls itself was trusted until independent contributors joined. Epoch 2 has two distinct registered contributor identities. Their SSH commit signatures are verifiable against the repository allowlist, but organisational independence and randomness disposal are not independently witnessed here.

This still is **not** a full `./ceremony.sh verify`: LFS payload bytes were not downloaded, transcript replay was not executed, and actual Drand BLS signatures were not fetched/verified. No epoch 2 verifier bytecode was matched to a named production bank deployment.


## Rayls public deployment-verification boundary and Núclea customer attribution — 17 December 2026

Rayls' current Installing a Private Network documentation says the public CLI stack is a local development/demo setup, with all services listening on `127.0.0.1`; its sample Hub and Sovereign RPCs and Auditor Explorer are localhost-only. The same documentation says public repositories include component source but no production installation package or tools for production sizing, HA or DR; production networks must be arranged with Rayls. The current Running a Private Network documentation similarly says the operator runs the Hub and governance stack and production deployment is coordinated with Rayls. This does not show that production networks do not exist. It explains why public repository evidence does not yield a generic production Hub/Sovereign RPC endpoint.

The documented public mainnet RPC and Explorer (chain ID 72957) belong to the separate Rayls Public Chain. It must not be used as evidence for a bank's private Hub, institution-run Sovereign chain or Núclea Chain.

Customer-side attribution to Núclea Chain is stronger than previously recorded:
- Núclea's August 5, 2024 launch article says Núclea Chain was launched as a private blockchain for regulated finance.
- Núclea's October 16, 2024 TOKEN2049 article directly identifies Rayls, developed by Parfin, as a crucial infrastructure partner for Núclea Chain.
- The 2024 Núclea sustainability report links Núclea Chain tokenisation with AmFi; the 2025 industry report and Rayls-hosted AMA remain further corroboration.

This supports Rayls/Parfin as a named infrastructure partner of the customer-branded Núclea Chain, but still does not disclose the exact product/version, Hub/Sovereign topology, live contract addresses, validator set, on-chain volume, or current network activity.


## Núclea: stronger customer-side attribution of Rayls EVM infrastructure

Núclea's own 5 August 2024 launch article states that Núclea Chain was launched as a private blockchain for the regulated financial market. Its own 16 October 2024 TOKEN2049 article identifies Rayls, developed by Parfin, as a crucial infrastructure partner of Núclea Chain. A separate Rayls-hosted case study quotes Núclea's named Head of Technology Digital Assets: he says interoperability was a key reason for selecting Rayls, Rayls' EVM infrastructure enables smart contracts and asset management, and the blockchain components Núclea currently uses are provided by Rayls technology.

These customer-side statements materially strengthen attribution of Núclea Chain to Rayls/Parfin's EVM/private-network infrastructure. But they do not disclose whether Núclea Chain runs the complete standard Rayls Private Network topology (central Hub plus several independent Sovereign ledgers), a custom/standalone configuration, or exactly which Rayls client/version is deployed. Do not transfer the entire standard reference architecture to Núclea without deployment-level evidence.


## Enygma Institutional scoped auditor claim versus public implementation — 17 December 2026

A new check of the public `raylsnetwork/Enygma` repository (pinned to commit `a2f3930b574609e384463b1510ef6755fcc4de03`, 2026-12-05) provides a significant product/source reconciliation point.

The top-level Enygma README separates **Institutional Payments (account-based)** from **Retail Payments (UTXO-based)**. They are different protocol variants and cannot be used interchangeably as implementation evidence.

For the account-based `enygma_payments` package:
- its README Fix M-12 notice says the AES-GCM/HKDF payload mechanism and auditing subsystem are design-only;
- the protocol's opening implementation-status warning says all of Section 7 Auditing is not implemented and there is no auditor role, address, escrow or key-sharing mechanism in that package snapshot;
- the same warning says its written design cannot provide scoped/revocable audit as written, because a disclosure opens all pairwise activity for the epoch window.

For the separate UTXO `enygma_retail_payments` package:
- its README begins with **“WARNING: Demo purposes only”** and warns against using the published development keys on real networks;
- it implements ML-KEM-768/AES-GCM escrow of each user's full view private key to an auditor, with EIP-712 registration attestation and one registry-level `auditorSigner`;
- its `AuditRegistrations` path iterates all registered users and attempts to recover each view key;
- its protocol's “Single Transaction Auditing” and “Long-Term Auditing” sections remain TBD.

This Retail path demonstrates a per-user selection boundary (which users' view keys are escrowed to the auditor), not a time-limited or individual-transaction key. The source repository itself says the package is demo-only.

**Adjudication:** the Enygma Institutional product page's account/time/transaction-scoped regulator view claim is not mapped to an implementation in the inspected public source snapshot. The account-based package says auditing is unimplemented; the Retail escrow is a separate demo-only variant. This is a material source/product mapping gap, not proof the product feature is absent from a different private, later or customer-specific implementation. Obtain the exact deployed product build and scoped-view key architecture before treating the product claim as independently verified.


## Enygma Institutional browser demo adds a pairwise disclosure prototype — not production evidence

The public `enygma_demo` has a Bank/Hub/Regulator/Operator perspective selector. Its README states it is a single-file browser walkthrough with no server or network access. It documents the cryptographic substitutions: Poseidon→SHA-256, BN254→secp256k1, ML-KEM-768→a consistent pairwise secret, and Groth16→placeholder digest.

The Institutional `aud-test.cjs` test explicitly models Bank 1 disclosing its B1-B2 pairwise channel key to the Regulator. The Regulator decapsulates with the delegated view key, recomputes `SHA256(0x01 || ss)`, checks it against the channel ID, and marks that pair audited only on equality. A mismatched ID is not audited, and a bank opening its own channel is not considered an audit. The Bridge test further models the network seeing no leaf attribution, Bank 1 seeing its own leaves, and Regulator seeing all seeded leaves via delegated view keys.

This clarifies that the public demo contains an account-based **per-pair delegated channel-key disclosure prototype**, even though `enygma_payments` Section 7 remains explicitly design-only/not implemented. The demo is not connected to a network and uses substitute cryptography; it cannot establish that production uses this mechanism. It also does not demonstrate the product page's account/time/individual-transaction scoped key lifecycle.

The correct current classification is:
- formal account-based public package: audit Section 7 marked design-only/not implemented;
- separate Institutional browser demo: per-pair channel key disclosure prototype with substitutions and no network;
- Retail UTXO package: per-user full view-key escrow in a demo-only package;
- product page: claims account/time/individual-transaction scoped regulator access, not yet matched to a named production build.
