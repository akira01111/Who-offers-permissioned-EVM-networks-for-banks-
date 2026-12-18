# Open research questions

Unresolved questions are not findings. Close them only with evidence.

## Rayls
- Which components are operated by the network operator versus each Sovereign institution?
- What permissions exist at Hub, Sovereign, governance-service, and contract levels?
- Which identities/workloads can access keys and decryption operations?
- What can the auditor inspect, and what remains visible as public metadata?
- Standard Private Network docs now explicitly say there is no separate auditor key and no scoped view keys. Which specific deployment/product does the Enygma Institutional page's scoped regulator key describe, and can its customer, architecture, key custody, scope and revocation be independently established?
- The Auditor Explorer docs say there is no login or role system. What external authentication, VPN/network ACL, API gateway and audit logging are applied in each production operator deployment?
- Production installation docs call for KMS-backed CTS key services. Which KMS backend, key policy, workload principal and rotation/backup controls are used in a named deployment?
- Núclea's IR publication confirms a Parfin/Mobiup EVM-compatible infrastructure partnership, and its current website markets Núclea Chain. Can a customer-side technical source confirm that the current Núclea Chain is specifically Rayls and verify the reported June 2024 production go-live?
- Can Access Manager implementation and deployed configuration be independently inspected?

## Kaleido
- What exact voting mechanism, threshold/quorum, veto or appeal rights apply when consortium members approve new participants; is the vote on-chain or an off-chain/platform workflow?
- Which permissions are controlled by consortium members versus Kaleido platform administrators, and how are `manage_envs`, `invite_orgs` and `create_signers` assigned in a live bank consortium?
- Does the EVM Gateway enforce only application/RPC access, or is Besu node/transaction-sender permissioning also configured? Obtain the actual ACL and genesis/permissioning configuration.
- Which privacy component (e.g. Paladin) is used in a named deployment, what payloads does it conceal, and who can audit/decrypt them?
- What is the concrete auditor/regulator access model? Current sources do not establish a standard scoped auditor key or regulatory view.
- Which Besu permissioning mechanisms are part of the current product and which are deployment-specific?
- Who controls validator admission, member onboarding, and network governance in a customer deployment?
- What exactly did the Bank Indonesia PoC demonstrate and not demonstrate?
- Kaleido currently claims BI is running an industry sandbox with a dozen commercial banks. Can BI independently confirm the sandbox, its launch/status, participants and technology stack?
- Does any current BI industry sandbox reuse Kaleido's Besu PoC platform, or only use the business flows learned from the cash-ledger experiment? BI says the technologies in the immediate-state PoC do not commit it to reuse in later phases.
- Which privacy functions are platform-provided versus customer-configured?
- For Paladin, which privacy domains (Zeto, Noto, Pente) are used in the target deployment, and which parties hold private-state data?
- Who defines each Pente privacy group and its membership; who endorses transactions, and are all members required to approve every transition?
- If notary/endorsement is used, who is trusted as notary, what does that party see, and what independent audit/regulator mechanism exists?
- How are privacy-group membership changes and historical-data access governed over the lifecycle of a bank relationship?
- Pente's pinned source says its current endorsement threshold is 100%. What transaction timeout, outage recovery, member replacement and continuity process applies when one group member cannot endorse?
- Does any newer Paladin release or non-Pente domain offer M-of-N endorsement, and how does that differ from the Pente implementation inspected at the Dec 15, 2026 main commit?


### Additional Kaleido evidence questions (18 Dec 2026)
- Which purchased plan does each named bank use? The current pricing matrix gates Decentralized Consortium Networks to Business/Enterprise and organization-governance policies plus validator customization to Enterprise.
- What are the exact current admission-vote quorum, veto/appeal rights and validator-change rules? Does a current deployment still use the 2018 announcement's private-chain voting policy and Ethereum anchoring, or is that historical only?
- Is BAF deployed for a named bank tenant? Is it the same component as EVM Gateway, a separate service or an adjacent layer? Obtain a redacted configuration for OIDC/IAM, JWT claims, RPC endpoint/namespace rules, privileged management APIs and per-connection signing-key policies.
- For the BI PoC, how were event subscriptions permissioned or filtered after BI observed that encrypted transaction details could still be seen through event subscriptions? Do not assume the PDM transport itself resolved this exposure.
- Is the historical Tether Monitor Node/Notary/Sentry design still supported or deployed? Can a current product release/architecture map these components to a named customer?
- What data can a Monitor Node actually inspect in a selected Paladin domain? The Tether paper documents state-integrity observation, not a transaction-level regulator decryption key.
- If a current regulator/auditor role exists, who appoints it, what keys/data scope does it hold, how are disclosures authorized, and can access be revoked?
- Archive the original BI PDF and secondary-Codespace HTML captures into this canonical repository with SHA-256 values. The current source review records URLs and page references but does not claim those raw bytes are present here.

## AvaCloud
- For Oumla, which entity holds the L1 Operator control keys and Validator Manager owner wallet? Are these roles held by Oumla, AvaCloud or another custodian?
- Which validators are AvaCloud-managed versus third-party, and what customer approval/support process applies to changing the original validator set?
- What exact VM is configured on Oumla's L1 (Subnet-EVM or a custom VM), and can that be confirmed from chain configuration or a deployed contract/explorer artifact?
- Are Transaction AllowList and ContractDeployerAllowList precompiles enabled on Oumla, and what addresses/roles are configured in the live chain?
- Which parties can see transaction payloads? Does Oumla rely only on validator-level privacy, or is transaction-level encryption/selective disclosure deployed?
- Does Oumla provide a distinct auditor/regulator role or key, and what is its scope, revocation and read-only boundary?
- Keep AvaCloud portal Account Owner/User roles separate from L1 Operator, precompile Admin/Manager/Enabled, and Validator Manager owner.
- Which controls are native to Evergreen and which depend on application/deployment configuration?
- Who operates validators and controls upgrades in the Oumla example?
- What exact VM is configured on Oumla's L1 (Subnet-EVM or a custom VM), and can that be confirmed from chain configuration, explorer metadata or deployed contract evidence?
- What is the status of the institutional network and which functions were actually tested?
- What transaction-data privacy and auditor/regulator access are documented?
- For Oumla, can a later independent source confirm completion and scope of the structured pilot after the June 8, 2026 SAB interview?
- Which settlement legs became real rather than simulated after the POC: cash, securities/collateral, or both?
- What evidence identifies the Oumla L1 VM, chain configuration, L1 Operator control-key holder and Validator Manager owner?

## Cross-provider
- Compare access-control layers separately: platform/portal identity, consortium membership, validator admission, transaction-sender allowlists, RPC method authorization, contract function authorization, and transaction-payload confidentiality.
- For every privacy claim, map visibility for participants, validators, network operator, platform provider, auditor and regulator separately.
- Are the products comparable, or do they represent different managed-service/network-software categories?
- Which institutional examples are production, pilot, PoC, testnet, announced, or product-only?
- Are privacy controls based on data-plane confidentiality (selective disclosure/crypto), validator-only ledger visibility, RPC policy, or merely organization membership?
- Which facts can be independently inspected rather than repeated from vendor documentation?
- For Rayls, keep standard Private Network auditor access separate from Enygma Institutional's scoped-regulator product claim until customer/deployment evidence reconciles them.
- For Kaleido, keep the 2024 BI PoC and the vendor-claimed later industry sandbox as separate events unless BI identifies a technology lineage.
- For the Oumla PoC, do not equate the ICMA-reported SAR110m simulated POC amount with real cash settlement or commercial production volume.


## Oumla September 2026 follow-up
- Oumla's September 9, 2026 blog says the August 2025 Islamic repo POC "settled" nine trades, but ICMA classifies the exercise as POC with simulated cash and sukuk legs. Is there independent evidence that a later structured pilot moved either leg to real cash/securities?
- Can a later independent source confirm completion and scope of the structured pilot described as being progressed by SAB's CIO on June 8, 2026? The September Oumla blog retells the earlier POC and does not establish completion of this separate pilot.
- What exact VM is configured on Oumla's specific AvaCloud private L1? Oumla's general stack claims EVM compatibility but does not establish the VM on this chain.
- Who controls the deployed L1 Operator keys and Validator Manager? AvaCloud says Oumla currently runs the platform, while bank-operated validators are a roadmap capability.
- Which hardware-backed key-management controls are deployed on Oumla Financial Chain, and are institution-held keys actually in use there? Oumla says the multi-signature architecture was still in build on September 9, 2026.


## AvaCloud Encrypted ERC — deployment-level assurance blockers
- Who owns each EncryptedERC token contract on Oumla, and who has authority to set/rotate the auditor via the owner-only setAuditorPublicKey function?
- Which regulator/address is the current designated auditor for each token contract? Is the auditor per token, per bank or shared across a set of contracts?
- What is the custody and rotation procedure for auditor private keys, including continued access to historical auditor-encrypted summaries after an auditor change?
- Can Oumla provide deployed EncryptedERC and verifier contract addresses, bytecode, source version and configuration so the actual auditor assignments can be checked?
- Does Oumla use the Encrypted ERC source/version pinned at ava-labs/EncryptedERC commit 8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1, or a later/earlier fork?
- The pinned public repository's 2026-08-31 commit message records five production verifier keys stale against updated circuits, a one-contribution generated setup that the author says is not sufficient for production, and reversion of the CI freshness check. What verifier contracts are deployed in Oumla, do their verification keys match the circuits, and is there a multi-party ceremony transcript/public beacon?
- Do not state Oumla is affected by the repository-level key issue unless a deployed verifier/contract match is established.


## Paladin domain-specific oversight blockers
- For any target Kaleido/Paladin network, which privacy domain is actually selected for each regulated asset: Pente, Noto, Zeto standard, or a Zeto KYC/non-repudiation variant?
- Noto: who is the designated notary, who controls its signing identity, how is front-running/conflict of interest prevented, and is it the issuer/custodian or an independent regulator? What happens if the notary is unavailable?
- Pente: who are the privacy-group members and which legal entities control their node identities? The pinned implementation requires 100% endorsement. What are the timeout, outage, member-removal and recovery procedures?
- Pente documentation distinction: verify whether product/deployment versions treat the submitting-node transaction signature and all-member state-transition endorsements as separate steps; do not collapse them into a single signer count.
- Zeto: does the deployment use standard no-co-signer contracts, KYC variants, or Zeto_AnonEncNullifierNonRepudiation? If non-repudiation is used, who is the owner and which authority public key is set as arbiter?
- Zeto arbiter: how is the private key held and rotated, who can decrypt historical authority envelopes, and is the arbiter a regulator or merely an owner-selected authority?
- Can a customer or product architecture source confirm which of these mechanisms is actually deployed in a bank use case rather than merely supported by the Paladin/Zeto codebase?


## Rayls — production boundary and trusted-setup verification (17 Dec 2026)
- **Governance API perimeter:** the reference audit endpoints /audit/* and /flagged have no app-level JWT auth. In a named production deployment, which ingress policy, private network/VPN, API gateway authentication, source allowlist, rate limits and audit logs protect these endpoints? Can the operator provide redacted policy evidence and a route-level access matrix?
- **CTS gRPC identity:** mTLS/TLS 1.3 is present in source, but the inspected NewServer has no client-certificate-to-RPC method authorization. Which workloads hold trusted client certificates, are distinct CAs or SAN identities used, and what network/service-mesh policy limits access to GetSignKeys and GetPaymentSpendKey?
- **Key custody and workload boundary:** what non-secret evidence shows CTS, governance listener and Hub validators run in separate workloads/process boundaries? Which KMS backend, key-policy principals, service identities, secret-injection mechanism, rotation and access logs are configured in production?
- **Enygma Institutional scope:** which named customer/deployment implements the product-page claim of an external regulator's account/time-scoped read-only key? Is it a custom deployment distinct from standard Private Network, and can the key-scope architecture, revocation and historical disclosure process be verified?
- **Trusted setup:** can an authorized release owner provide a reproducible ./ceremony.sh verify result for epoch 2 and the paired contracts/gnark-api commits? Which verifier/proving-key release is currently deployed on each named production Hub/Sovereign environment?
- **Verifier matching:** can contract addresses, bytecode/source versions and proof-service release IDs be matched to the epoch 2 verifier set? No RPC or deployment bytecode match was performed in this review.
- **API authorization semantics:** does any external gateway translate customer identity or regulator mandate into row/transaction-level filtering, or does every authenticated operator-network user who reaches the audit API receive network-wide decrypted data?


## Rayls — auditor UI and cryptographic view-key distinction (17 Dec 2026)
- Which exact Auditor Explorer release is deployed in each named customer environment? The older official Explorer guide says the tool is private and only accessible by a Private Network Auditor, while current architecture documents say the operator grants access to governance services/Explorer and that no separate auditor key is part of the standard production release. What is the actual application login/SSO/role model?
- Does a deployed Auditor identity receive network-wide decrypted records, or a custom cryptographically scoped view key? Do not infer scope from the role name or Explorer login.
- The current architecture/design docs say custom auditor-access levels can be developed for a client-specific deployment. Which named customer has this feature, what is its release/version, and can a regulator key's scope, rotation, revocation and historical disclosure be evidenced?
- For audit API access, what external gateway/network policy protects the no-JWT `/audit/*` and `/flagged` routes in the actual production deployment? Does the gateway enforce user identity, transaction-level filtering and access logs?

## Rayls — Enygma epoch 2 trust establishment
- Run `./ceremony.sh verify` on a compatible environment with the LFS payloads and official Drand endpoints available. The current evidence verifies six SSHSIG commits and pointer-to-manifest OID equality but does not replay the full MPC transcript.
- Fetch the exact Quicknet beacon responses for rounds 33088141 and 33090682 from an official relay and verify the BLS signatures/randomness values, not just scheduled round times.
- Obtain each named deployment's Hub/Sovereign verifier addresses, bytecode/source versions and proving service release ID. Establish whether all participants upgraded together to epoch 2.
- The epoch 2 contributors have distinct SSH keys and recorded email domains; can the contributor/organization relationship and contribution independence be independently established?


## Rayls — customer attribution and public deployment-verification boundary (17 Dec 2026)
- Núclea's Aug 5, 2024 article says Núclea Chain launched as a private blockchain for regulated finance. Its Oct 16, 2024 article says Rayls, developed by Parfin, is a crucial infrastructure partner for Núclea Chain. What exact Rayls product/client version (Sovereign/Private Network/other) was selected, and what were the chain ID, EVM client and consensus configuration at launch and today?
- Can Núclea or Rayls provide a non-secret deployment architecture pack: Hub chain ID, participant Sovereign chain IDs, node-client versions, validator/operator identities, contract addresses, deployed bytecode/source commit, and a read-only explorer/RPC accessible under authorization?
- Rayls says its public CLI stack is local-only demo and that public repositories do not include a production installation package; production is customer-specific and arranged with Rayls. Which authorized institution can supply evidence for a named live deployment? Do not substitute the public Rayls Mainnet explorer (chain ID 72957) for private Hub/Sovereign/Núclea Chain evidence.
- What independent evidence supports current operational activity and transaction/receivable counts on Núclea Chain? Current vendor/provider metrics and the 2024 launch/partnership articles do not prove today's live transaction volume or legal settlement.


## Rayls / Núclea — exact customer technology and deployment mapping
- Núclea's Head of Technology Digital Assets says Rayls provides its EVM infrastructure and current blockchain components. Which specific Rayls product version/repositories, execution client, consensus/client pair and Private Network topology were deployed on Núclea Chain at launch and today?
- Does Núclea Chain run a full Rayls Private Network with a shared Hub and multiple institution-run Sovereign chains, or a customer-specific/standalone Rayls architecture? Obtain a customer architecture diagram or exact product description before using the full reference PN topology to describe Núclea.
- Can Núclea/Rayls provide a non-secret network profile with chain IDs, deployed contract addresses, bytecode/source version, Hub operator, validator/node operators, authorized participant organizations and read-only explorer/RPC access?
- Which components are operated by Núclea, Rayls/Parfin, Mobiup or other institutions? What is the division of responsibility for upgrades, validator administration, key custody, governance and audit?


## Rayls — Enygma Institutional scoped-audit implementation gap (17 Dec 2026)
- The public Rayls Enygma repository maps Enygma Institutional Payments to the account-based enygma_payments variant and Retail Payments to a separate UTXO variant. Which exact codebase, build tag, release or private branch is deployed for the Enygma Institutional product page's account/time/transaction-scoped regulator view?
- The public account-based enygma_payments protocol marks all auditing design-only/not implemented and says the written design cannot provide scoped/revocable auditing as written. Does the product-page feature use a separate implementation not present in this repository? Obtain architecture/source/release evidence before treating it as independently verified.
- The separate Retail Payments package has an implemented per-user view-key escrow path but its README says demo-only, and its Single Transaction Auditing and Long-Term Auditing sections remain TBD. Is any part of this code reused in a production institutional deployment? If so, how is user-level full-history view-key access limited to a time period or transaction?
- What key model actually enables account/time/transaction scope: separate one-time view keys, epoch-bounded keys, selective re-encryption, a query proxy, or another mechanism? Who controls key generation, distribution, revocation and historical disclosure?
- Which named bank/regulator environment has a deployed release matching the scoped-view product claim? Request non-secret build/version identifiers, deployed contract addresses/bytecode, and a customer architecture description. Do not infer implementation from the marketing page or a different Enygma variant.


## Rayls — Enygma Institutional demo versus production scoped auditor feature
- The public Institutional browser demo models a bank disclosing one pairwise channel key to the Regulator; the Regulator decapsulates and verifies the channelId. Is this the exact mechanism used by the production Enygma Institutional product, or only an explanatory prototype?
- Does production regulator visibility scope by pairwise bank channel, individual user/account, time period, or transaction? The public demo verifies a bank-pair channel only; it does not demonstrate time-window or individual-transaction key scope.
- Which production code/build implements the real ML-KEM-768 delegation and production Poseidon/BN254/Groth16 path? The browser demo explicitly substitutes these components and has no network access.
- Can a named production customer provide a non-secret release identifier, key-disclosure lifecycle diagram, deployed contract/verifier addresses and evidence of key rotation/revocation? Distinguish key revocation from a regulator already having recovered a full view key.

## Additional networks and operators — 18 Dec 2026

### RL1 / SWIAT
- What exact execution client, Besu version, consensus configuration and chain release are running on the current RL1 network after its July 2026 cooperative launch?
- Does the RL1 production network preserve the exact SWIAT Besu/PoA configuration described in the ECB's 2025 exploratory-work annex, or has it been upgraded/reconfigured?
- Which organizations operate the eight validators currently listed on RL1's public site, and how are validator admission, removal, upgrades and emergency powers governed?
- Which of the 11 listed members have production node access, and which participate only through applications or other access points? Do not infer validator operation from cooperative membership.
- What transaction privacy, regulator/auditor access, identity, key custody and data-retention controls are implemented in the current RL1 network?

### Swift Shared Ledger
- What is the exact Besu version, consensus engine, validator topology, node operator allocation and production deployment architecture?
- What are the formal admission, participant eligibility, suspension and removal rules for institutions joining the ledger?
- Do participating banks run ledger nodes/validators, or do they connect through bank environments, gateways or APIs? The initial cohort is not proof of validator roles.
- What transaction-level data can Swift, participants, node operators and regulators see? Is there any independent auditor view or scoped disclosure?
- Which exact funding/settlement rail completes the cash leg for each live use case, and what is recorded on the ledger versus on existing systems?

### Fnality
- What execution client, EVM compatibility level, consensus engine and client version are used by the current Sterling FnPS after the 2021 Besu/Adhara statement?
- Does the current production stack still use Hyperledger Besu, or has the execution/consensus architecture changed?
- What are the participant node responsibilities, key custody boundaries, regulator access model and operational limits currently in force?

### Partior
- Which execution client, smart-contract runtime and consensus engine does the current production Partior platform use?
- Has the platform retained Quorum/EVM since the 2022 Project Dunbar prototype, or moved to another architecture?
- Which banks operate validators/full nodes, and which participate through API/gateway connections?
- What are the current network privacy, auditor/regulator visibility and key-custody arrangements?

### Kinexys Digital Payments
- Does the current 2026 Kinexys Digital Payments platform still use Quorum, or has its execution stack changed?
- Has the 2024 plan to externalize nodes been implemented, and can any non-J.P. Morgan bank operate a consensus node on the core network?
- What are the current node operator, governance, participant admission and transaction-audit boundaries?
- Keep the product classified as a bank-operated platform unless primary evidence shows it is offered to third-party banks as reusable infrastructure.

## RL1 — validator migration and operating model (18 Dec 2026)
- RL1's current website lists eight validators but footnotes that they are still on the SWIAT Network and that migration to RL1 Network is intended. What is the actual migration schedule and has any validator migrated since the page was last updated?
- Which legal entities operate each of the eight listed validator nodes, and which are technical operators acting for members rather than member-owned validators?
- What is the exact execution-client version, consensus implementation and chain configuration after migration to RL1 Network?
- Which of the 11 cooperative members operate validators, use application/API access only, or participate through another institution? Do not infer validator roles from membership.

## Rayls — named-customer architecture mapping (18 Dec 2026)
- Rayls' current reference architecture separates institution-run Sovereign chains (Axyl node, Reth execution), the operator-run Private Network Hub (Besu PoA), and the permissionless Public Chain. Which exact Hub/Sovereign clients and release versions are used on Núclea Chain?
- Can Núclea confirm the product topology, chain IDs, validators, operator responsibilities, and whether it operates a full multi-institution Private Network or a customer-specific Sovereign environment?

