# Open research questions

Unresolved questions are not findings. Close them only with evidence.

## Rayls
- Which components are operated by the network operator versus each Sovereign institution?
- What permissions exist at Hub, Sovereign, governance-service, and contract levels?
- Which identities/workloads can access keys and decryption operations?
- What can the auditor inspect, and what remains visible as public metadata?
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
- Which privacy functions are platform-provided versus customer-configured?
- For Paladin, which privacy domains (Zeto, Noto, Pente) are used in the target deployment, and which parties hold private-state data?
- Who defines each Pente privacy group and its membership; who endorses transactions, and are all members required to approve every transition?
- If notary/endorsement is used, who is trusted as notary, what does that party see, and what independent audit/regulator mechanism exists?
- How are privacy-group membership changes and historical-data access governed over the lifecycle of a bank relationship?
- Pente's pinned source says its current endorsement threshold is 100%. What transaction timeout, outage recovery, member replacement and continuity process applies when one group member cannot endorse?
- Does any newer Paladin release or non-Pente domain offer M-of-N endorsement, and how does that differ from the Pente implementation inspected at the Dec 15, 2026 main commit?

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
- For the Oumla PoC, do not equate the ICMA-reported SAR110m simulated POC amount with real cash settlement or commercial production volume.
