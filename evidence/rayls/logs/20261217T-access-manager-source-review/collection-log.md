# Collection log — Rayls access control, deployment, role activation, and audit source

- Run ID: `20261217T-access-manager-source-review`
- Access date: 2026-12-17
- Method: read-only GitHub repository tree and source-file retrieval through connected GitHub integration
- Upstream repository: https://github.com/raylsnetwork/rayls-sovereign-contracts
- Pinned upstream commit: `ed8863885c8ed5d5d317d47a34c063907192687a`
- No local compilation, deployment, RPC calls, or tests performed.

## Retrieved artifacts

See `../raw/20261217T-access-manager-source-review/INDEX.md` for the full list of 16 upstream paths, Git blob IDs, byte sizes, and preserved filenames.

## Static source observations

### Access manager

- `RaylsAccessManagerV1` defines ADMIN, PUBLIC, and TOKEN_OWNER role identifiers; exposes global role grant/revoke/renounce, selector-to-role configuration, contract-scoped grants, role-admin/guardian configuration, execution/grant delays, scheduling, pause, and enumeration.
- `AccessManagerTypes` represents global and contract-scoped grants, role hierarchy, delays, managed-contract authority, emergency pause, and selector-to-role mappings.
- `RaylsAccessManaged.restricted` calls the authority's authorization check for the caller and function selector.
- `AccessManagerAuthLib.canCall` checks ADMIN, PUBLIC access for explicitly mapped selectors, global grants, and contract-scoped grants. A selector without a configured allowed-role mapping is denied to a non-admin caller (the source comment describes this as ADMIN-only).
- `AccessManagerRoleConfigLib` checks role-admin authority for grants/revocations and selector permission configuration.
- `AccessManagerContractScopedLib` checks the configured managed-contract authority for contract-scoped role operations.

### Participant and auditor data

- `ParticipantStructs.Role` enumerates PARTICIPANT (0), ISSUER (1), and AUDITOR (2). The participant registry role field is distinct from AccessManager business roles.
- `ParticipantCoreV1.verifyParticipant` and `_validateParticipantStatus` check participant registration and ACTIVE status; the inspected message path does not gate message validity on the participant's role field.
- `ParticipantStorageV1` marks participant/module management, participant status/role updates, audit-info setters, and key-agreement initiation as restricted.
- `ParticipantCoreV1` restricts module operations to the ParticipantStorage contract and checks access-manager authorization for implementation upgrades.
- `AuditManagerV1` accepts encrypted view-key data through the parent storage contract and stores view-key public metadata.

### Hub deployment script

In `hardhat/tasks/deploy/private-hub.ts`:
- The deployment signer address is assigned to `initialOwner`.
- `RaylsAccessManagerV1` is deployed with `initialOwner` passed to `initialize(address)`.
- The script defines operator chain ID `999`.
- Its reference final configuration adds a participant named `Auditor`, with role value `2` (AUDITOR), `ownerId: initialOwner`, and then sets chain view data using the operator view public key.
- The script also registers system roles and configures selector mappings/grants for Hub contracts.

This is behavior encoded in the pinned deployment script. It does not prove every deployed network uses identical operator addresses, keys, roles, or configuration.

### Business-role activation scripts

In `activate-business-roles-pnh.ts`:
- The script registers `PRIVATE_NETWORK_OPERATOR`, `NETWORK_AUDITOR`, `COMPLIANCE_OFFICER`, and `TOKEN_MANAGER`.
- Function selectors are mapped to `PRIVATE_NETWORK_OPERATOR` for token status, bulk participant management, and template approval/revocation.
- `COMPLIANCE_OFFICER` is mapped to freeze/unfreeze token functions.
- No function selector is mapped to `NETWORK_AUDITOR` or `TOKEN_MANAGER` in this script. They are registered, placed in the role hierarchy, and labelled.

In `activate-business-roles-pn.ts`:
- The script registers `PRIVACY_NODE_OPERATOR`, `BANK_EMPLOYEE`, `AUDITOR`, and `COMPLIANCE_OFFICER`.
- `PRIVACY_NODE_OPERATOR` is mapped to token authorization/submission/freezing and user-governance functions.
- `BANK_EMPLOYEE` is mapped to token registration and day-to-day user address-pair operations.
- No function selector is mapped to the `AUDITOR` or `COMPLIANCE_OFFICER` role in this script. They are registered, assigned role-admin relationships, and labelled.

This does not mean custom role mappings are impossible; it describes the checked-in reference activation scripts at the pinned commit.

### Role audit tooling

In `hardhat/tasks/audit/check-roles.ts`:
- The source defines separate role-audit paths for PNH, PN, and PC AccessManagers.
- It compares expected role grants with on-chain role membership.
- Its relayer audit compares CTS-advertised relayer addresses against on-chain `RELAYER` role holders.
- The expected PNH role module notes that ADMIN is granted to the deployer signer and that RELAYER is granted dynamically from CTS-advertised Hub addresses.

This establishes the repository's audit-tool design, not that an audit was run or that a production deployment passed.

### Tests

The preserved Foundry test source includes cases for admin initialization, unauthorized callers, PUBLIC selectors, unmapped selector denial, role-specific access, execution/grant delays, and role-grant authorization. These are test definitions only; they have not been executed.

## What this establishes

The pinned repository source contains a selector-aware authorization design, a reference Hub deployment that registers the operator as an Auditor participant, separate Hub/Sovereign business-role activation routines, and separate PNH/PN/PC role-audit paths.

## What this does not establish

- That these exact source files correspond to deployed bytecode on a live Rayls Hub or Sovereign chain.
- Which addresses or roles are configured in any customer production deployment.
- Which people, service identities, or workloads can access CTS, governance listeners, or key material.
- That tests or role-audit tools pass in a given runtime.
- That the deployment and activation scripts' reference configurations match all customer deployments.
- That a regulator has an independently held, scoped, read-only view key in every deployment.

## Limitations

- No deployed contract address was supplied or matched to this commit.
- No bytecode/source verification was performed.
- No Foundry/Hardhat tests, deployment scripts, or role-audit tasks were executed.
- No SHA-256 digest has yet been computed; Git blob IDs are not SHA-256 checksums.
- Source presence does not establish production configuration or runtime access boundaries.
- This is not a complete security audit.
