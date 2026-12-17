# AvaCloud / Avalanche governance and access-control review — source extracts

**Review date:** 2026-12-17  
**Scope:** Avalanche Evergreen L1 and AvaCloud portal/managed validator workflows. This is a product/source review, not a review of Oumla's tenant configuration.

## AVA-009 — Avalanche Evergreen
URL: https://evergreen.avax.network/

The page describes Evergreen L1s as institutional blockchain deployments with built-in user and validator permissioning based on KYC/KYB, jurisdiction/geofencing and other policy requirements. It describes out-of-the-box EVM compatibility while also allowing custom execution environments.

The page distinguishes an **L1 Operator** from an **Administrator**:
- The L1 Operator holds the L1 control keys and has administrator privileges on precompiles and L1 configuration.
- The operator can grant Admin or User privileges to other addresses.
- The operator and delegated administrators can be different entities.
- For permissioned proof-of-authority L1s, admission of validators is determined by the L1 Operator.

The page also describes two separate protocol allowlists:
- Transaction AllowList: controls which wallet addresses can submit transactions.
- Contract AllowList / deployer allowlist: controls which wallets can deploy smart contracts.

For privacy, the Evergreen FAQ says transaction data is visible to the L1's validators by default. It says more granular transaction-level privacy requires additional mechanisms, such as data encryption or other designs. This must not be presented as confidential transaction payloads between selected counterparties by default.

The page describes AvaCloud managed validator services, including deployment assistance, software updates, backups, security patching and scaling.

**Limit:** these are platform-level and product claims. They do not prove which features are enabled on the Oumla L1 or who holds that deployment's control keys.

## AVA-016 — AvaCloud Organization Management
URL: https://docs.avacloud.io/portal/account/how-to-manage-an-organization

The portal documentation defines two organization roles:
- Account Owner: the organization has one Account Owner; that owner can invite or remove team members and transfer ownership.
- User: a team member with access to AvaCloud features, monitoring and resource configuration, but cannot add/remove team members unless promoted to Account Owner.

The feature is documented as available to customers with an active paid subscription.

**Important distinction:** these are AvaCloud portal/account roles. They are not the same as an on-chain Avalanche L1 Operator, an EVM precompile Admin, a transaction-allowlist entry, or a Validator Manager owner.

## AVA-017 — AvaCloud Portal: Add/Remove a Validator
URL: https://docs.avacloud.io/portal/l1-creation/add-remove-a-validator

The guide says the customer must connect the Core wallet account that is the Validator Manager owner before managing validators through the portal.

For additions, the guide supports both:
- AvaCloud Managed Validator
- Third-Party Validator

For removals, the guide says the portal can remove validators that were not in the original validator set. To remove a validator in the original set, the customer must contact AvaCloud support.

**Limit:** this describes the portal's documented workflow, not the actual ownership or operating arrangement for any named customer L1. It raises a vendor-support dependency for changes to the initial validator set but does not establish the contractual approval model or support SLA.

## AVA-010 — Avalanche L1 allowlist configuration
URL: https://build.avax.network/docs/avalanche-l1s/evm-configuration/customize-avalanche-l1

The documentation describes AllowList roles used by selected EVM precompiles:
- Admin can manage Admin, Manager and Enabled roles.
- Manager can manage Enabled addresses.
- Enabled addresses can use the relevant precompile function.
- Each precompile's AllowList configuration is separate; an Admin for one precompile does not automatically become an Admin for another.

The Contract Deployer AllowList and Transaction AllowList are separate precompiles, so deploy permissions and transaction-submission permissions can be configured separately.

**Limit:** configuration must be enabled and set for each deployment. Platform documentation does not prove the Oumla L1 uses any particular allowlist configuration.

## AVA-003 — AvaCloud Private L1
URL: https://docs.avacloud.io/portal/l1-creation/private-l1

AvaCloud's Private L1 documentation describes infrastructure-level privacy:
- data synchronization only among approved nodes;
- hidden/authenticated Explorer access for users belonging to the same AvaCloud organization;
- public RPC disabled, with wallet access through a developer RPC endpoint.

The page explicitly distinguishes this from eERC transaction-level privacy.

**Limit:** network isolation and authenticated Explorer access are not equivalent to encrypted transaction payloads, selective counterparty visibility, or a separate auditor key.

## Working interpretation

AvaCloud/Avalanche separates at least four control layers:
1. AvaCloud portal team access (Account Owner/User).
2. L1 Operator control keys and delegated administrator rights.
3. On-chain precompile allowlists for transaction senders and contract deployers.
4. Validator Manager ownership and AvaCloud's managed/third-party validator operations.

The default Evergreen privacy description is validator-level visibility. A customer requiring transaction data to be hidden from some validators needs additional transaction-level privacy design and corresponding evidence. The Oumla deployment's exact VM, operator key holder, Validator Manager owner, allowlist configuration and private-data design remain unverified.
