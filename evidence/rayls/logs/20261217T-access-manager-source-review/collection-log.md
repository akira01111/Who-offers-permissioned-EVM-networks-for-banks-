# Collection log — Rayls access-control source

- Run ID: `20261217T-access-manager-source-review`
- Access date: 2026-12-17
- Method: read-only GitHub repository tree and file retrieval via connected GitHub integration
- Upstream repository: https://github.com/raylsnetwork/rayls-sovereign-contracts
- Pinned upstream commit: `ed8863885c8ed5d5d317d47a34c063907192687a`
- No local execution or tests performed.

## Retrieved artifacts

| Upstream path | Upstream blob ID | Preserved path |
|---|---|---|
| src/privateHub/AccessControl/RaylsAccessManagerV1.sol | a6c653aa667875a80b5e76e22479118aa62dce09 | evidence/rayls/raw/20261217T-access-manager-source-review/RaylsAccessManagerV1.sol |
| src/privateHub/AccessControl/AccessManagerTypes.sol | a42c1194f4c261ece1232f78061d260af5a503d4 | evidence/rayls/raw/20261217T-access-manager-source-review/AccessManagerTypes.sol |
| src/privateHub/ParticipantStorage/ParticipantStorageV1.sol | bb928c3b816d57fff7344f352cf800810c68a50c | evidence/rayls/raw/20261217T-access-manager-source-review/ParticipantStorageV1.sol |
| src/privateHub/ParticipantStorage/modules/AuditManager/AuditManagerV1.sol | 4008b400d34d4b95e35ea2a2c0550b3661731b09 | evidence/rayls/raw/20261217T-access-manager-source-review/AuditManagerV1.sol |

## Static observations

- RaylsAccessManagerV1 provides role administration, per-function allowed-role configuration, contract-scoped roles, role hierarchy, scheduled operations, and contract pause functions.
- AccessManagerTypes defines global grants and contract-scoped grants; it also records admin/guardian roles, grant delay, and execution delay.
- ParticipantStorageV1 marks governance and participant-management operations with the `restricted` modifier, including audit-info setters and participant status/role updates.
- AuditManagerV1 accepts encrypted view-key data through a parent storage contract and stores view public-key metadata.

## Limitations

- No deployed address was supplied or matched to this commit.
- No bytecode/source verification was performed.
- No tests were executed.
- Source presence does not establish production configuration or runtime access boundaries.
- Git blob IDs are not SHA-256 checksums.
