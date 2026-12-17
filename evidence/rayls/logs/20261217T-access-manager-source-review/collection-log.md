# Collection log — Rayls access-control source

- Run ID: `20261217T-access-manager-source-review`
- Access date: 2026-12-17
- Method: read-only GitHub repository tree and file retrieval via connected GitHub integration
- Upstream repository: https://github.com/raylsnetwork/rayls-sovereign-contracts
- Pinned upstream commit: `ed8863885c8ed5d5d317d47a34c063907192687a`
- No local compilation, runtime execution, or tests performed.

## Retrieved artifacts

| Upstream path | Upstream blob ID | Bytes | Preserved path |
|---|---|---:|---|
| src/privateHub/AccessControl/RaylsAccessManagerV1.sol | a6c653aa667875a80b5e76e22479118aa62dce09 | 16145 | evidence/rayls/raw/20261217T-access-manager-source-review/RaylsAccessManagerV1.sol |
| src/privateHub/AccessControl/AccessManagerTypes.sol | a42c1194f4c261ece1232f78061d260af5a503d4 | 7985 | evidence/rayls/raw/20261217T-access-manager-source-review/AccessManagerTypes.sol |
| src/privateHub/ParticipantStorage/ParticipantStorageV1.sol | bb928c3b816d57fff7344f352cf800810c68a50c | 13657 | evidence/rayls/raw/20261217T-access-manager-source-review/ParticipantStorageV1.sol |
| src/privateHub/ParticipantStorage/modules/AuditManager/AuditManagerV1.sol | 4008b400d34d4b95e35ea2a2c0550b3661731b09 | 11864 | evidence/rayls/raw/20261217T-access-manager-source-review/AuditManagerV1.sol |
| src/privateHub/AccessControl/RaylsAccessManaged.sol | 92cac7c0d66e14605e4bd8d451721aabef570bd4 | 5517 | evidence/rayls/raw/20261217T-access-manager-source-review/RaylsAccessManaged.sol |
| src/privateHub/AccessControl/libraries/AccessManagerAuthLib.sol | 7162ea6c8a3341a870c4f683ba9b75d2441d3c8f | 5196 | evidence/rayls/raw/20261217T-access-manager-source-review/AccessManagerAuthLib.sol |
| src/privateHub/AccessControl/libraries/AccessManagerRoleConfigLib.sol | 59947fa45dacdc66aa276830cf01d883c906a5b5 | 13933 | evidence/rayls/raw/20261217T-access-manager-source-review/AccessManagerRoleConfigLib.sol |
| src/privateHub/AccessControl/libraries/AccessManagerContractScopedLib.sol | 4a21bcb06487d206c018c1cb55b383d854acd64e | 8679 | evidence/rayls/raw/20261217T-access-manager-source-review/AccessManagerContractScopedLib.sol |
| src/test/unit/access-control/RaylsAccessManagerV1.t.sol | bdac563b73cf78ce348bb1556d8854c403b0b32a | 26385 | evidence/rayls/raw/20261217T-access-manager-source-review/RaylsAccessManagerV1.t.sol |

## Static source observations

- `RaylsAccessManagerV1` defines ADMIN, PUBLIC, and TOKEN_OWNER role identifiers; exposes role grant/revoke/renounce, selector-to-role configuration, contract-scoped roles, role hierarchy, grant/execution delays, scheduling, pause, and enumeration functions.
- `AccessManagerTypes` defines global and contract-scoped grants, role admin/guardian relationships, execution delays, managed-contract authorities, emergency pause state, and selector-to-role mappings.
- `RaylsAccessManaged.restricted` calls the authority's authorization check for the calling address and function selector.
- `AccessManagerAuthLib.canCall` checks ADMIN, PUBLIC selector access, global grants, and contract-scoped grants. A selector with no configured allowed-role summary is documented in code as ADMIN-only and returns denied for a non-admin caller.
- `AccessManagerRoleConfigLib` applies admin checks for role grants/revocations and changes to selector permission configuration.
- `AccessManagerContractScopedLib` checks the managed contract's configured contract authority for contract-scoped role operations.
- `ParticipantStorageV1` marks participant management, module configuration, participant status/role updates, audit-info setters, and key-agreement initiation as restricted.
- `ParticipantCoreV1` restricts module operations to the ParticipantStorage contract and checks access-manager authorization for implementation upgrades.
- `AuditManagerV1` accepts encrypted view-key data through the parent storage contract and stores view public-key metadata.
- The upstream Foundry test file includes cases for admin initialization, non-admin denial, public selectors, unmapped selector denial, role-specific access, execution/grant delays, and unauthorized role grants. These are test definitions only; they have not been run in this research.

## What this establishes

The pinned source revision contains a role-based, selector-aware authorization design with both global and contract-scoped grants, time delays, and a restricted governance path for participant/audit-related functions.

## What this does not establish

- That these exact source files correspond to deployed bytecode on a live Rayls Hub or Sovereign chain.
- Which addresses or roles are configured in any production deployment.
- Which operational identities can access CTS, governance listeners, or key material.
- That the test suite passes in the current runtime.
- That the deployed configuration provides a particular bank or regulator with a specific auditor scope.

## Limitations

- No deployed contract address was supplied or matched to this commit.
- No bytecode/source verification was performed.
- No Foundry/Hardhat tests were executed.
- No SHA-256 digest has yet been computed; Git blob IDs are not SHA-256 checksums.
- Source presence does not establish production configuration or runtime access boundaries.
- This is not a complete security audit.
