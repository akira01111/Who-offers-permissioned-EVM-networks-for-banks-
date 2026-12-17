# Collection log — Rayls access control, deployment, and role audit source

- Run ID: `20261217T-access-manager-source-review`
- Access date: 2026-12-17
- Method: read-only GitHub repository tree and source-file retrieval through connected GitHub integration
- Upstream repository: https://github.com/raylsnetwork/rayls-sovereign-contracts
- Pinned upstream commit: `ed8863885c8ed5d5d317d47a34c063907192687a`
- No local compilation, deployment, RPC calls, or tests performed.

## Retrieved artifacts

See `../raw/20261217T-access-manager-source-review/INDEX.md` for the full list of 14 upstream paths, Git blob identifiers, byte sizes, and preserved filenames.

## Static source observations

### Access manager

- `RaylsAccessManagerV1` defines ADMIN, PUBLIC, and TOKEN_OWNER role identifiers; exposes global role grant/revoke/renounce, selector-to-role configuration, contract-scoped grants, role-admin/guardian configuration, execution/grant delays, scheduling, pause, and enumeration.
- `AccessManagerTypes` represents global and contract-scoped grants, role hierarchy, delays, managed-contract authority, emergency pause, and selector-to-role mappings.
- `RaylsAccessManaged.restricted` calls the authority's authorization check for the caller and function selector.
- `AccessManagerAuthLib.canCall` checks ADMIN, PUBLIC access for explicitly mapped selectors, global grants, and contract-scoped grants. A selector without a configured allowed-role mapping is denied to a non-admin caller (the source comment describes this as ADMIN-only).
- `AccessManagerRoleConfigLib` checks role-admin authority for grants/revocations and selector permission configuration.
- `AccessManagerContractScopedLib` checks the configured managed-contract authority for contract-scoped role operations.

### Participant, audit, and upgrade paths

- `ParticipantStorageV1` marks participant/module management, participant status/role updates, audit-info setters, and key-agreement initiation as restricted.
- `ParticipantCoreV1` restricts module operations to the ParticipantStorage contract and checks access-manager authorization for implementation upgrades.
- `AuditManagerV1` accepts encrypted view-key data through the parent storage contract and stores view-key public metadata.
- `ParticipantStructs` defines audit-info and privacy-node-view data structures, including encrypted view private-key material and public-key metadata.

### Deployment script

In `hardhat/tasks/deploy/private-hub.ts`:
- The deployment signer address is assigned to `initialOwner`.
- `RaylsAccessManagerV1` is deployed with `initialOwner` passed to `initialize(address)`.
- The script defines operator chain ID `999`.
- The final configuration adds a participant named `Auditor` with `ownerId: initialOwner`, then sets chain view data using the generated/configured view public key.
- The script also registers business roles and configures selector mappings/grants for Hub contracts.

This is behavior encoded in the pinned deployment script. It does not prove every deployed network uses identical operator addresses, keys, roles, or configuration.

### Role audit tooling

In `hardhat/tasks/audit/check-roles.ts`:
- The source defines distinct audit tasks for PNH, PN, and PC AccessManagers.
- It compares expected role grants with on-chain role membership.
- Its relayer audit compares CTS-advertised relayer addresses against on-chain RELAYER role holders.
- The expected PNH role module notes that ADMIN is granted to the deployer signer and that RELAYER is dynamically granted from CTS-advertised Hub addresses.

This establishes the repository's audit-tool design, not that an audit was run or that a production deployment passed.

### Tests

The preserved Foundry test source includes cases for admin initialization, unauthorized callers, PUBLIC selectors, unmapped selector denial, role-specific access, execution/grant delays, and role-grant authorization. These are test definitions only; they have not been executed.

## What this establishes

The pinned repository source contains a role-based, selector-aware authorization design, distinct chain-side role-audit paths, and a Hub deployment routine that assigns its initial access-manager admin to the deployment signer and registers an Auditor participant.

## What this does not establish

- That these exact source files correspond to deployed bytecode on a live Rayls Hub or Sovereign chain.
- Which addresses or roles are configured in any customer production deployment.
- Which people, service identities, or workloads can access CTS, governance listeners, or key material.
- That tests pass in a given runtime.
- That the deployment script's default configuration matches all customer deployments.
- That the auditor view key is independently held by a regulator in every deployment.

## Limitations

- No deployed contract address was supplied or matched to this commit.
- No bytecode/source verification was performed.
- No Foundry/Hardhat tests or role-audit tasks were executed.
- No SHA-256 digest has yet been computed; Git blob IDs are not SHA-256 checksums.
- Source presence does not establish production configuration or runtime access boundaries.
- This is not a complete security audit.
