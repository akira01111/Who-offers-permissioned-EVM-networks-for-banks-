# Rayls access-control and deployment source snapshot

This directory preserves exact upstream source files fetched read-only from:

- Repository: https://github.com/raylsnetwork/rayls-sovereign-contracts
- Pinned commit: `ed8863885c8ed5d5d317d47a34c063907192687a`
- Access date: 2026-12-17

## Preserved files

| Upstream path | Git blob ID | Bytes | Preserved filename |
|---|---|---:|---|
| `src/privateHub/AccessControl/RaylsAccessManagerV1.sol` | `a6c653aa667875a80b5e76e22479118aa62dce09` | 16,145 | `RaylsAccessManagerV1.sol` |
| `src/privateHub/AccessControl/AccessManagerTypes.sol` | `a42c1194f4c261ece1232f78061d260af5a503d4` | 7,985 | `AccessManagerTypes.sol` |
| `src/privateHub/AccessControl/RaylsAccessManaged.sol` | `92cac7c0d66e14605e4bd8d451721aabef570bd4` | 5,517 | `RaylsAccessManaged.sol` |
| `src/privateHub/AccessControl/libraries/AccessManagerAuthLib.sol` | `7162ea6c8a3341a870c4f683ba9b75d2441d3c8f` | 5,196 | `AccessManagerAuthLib.sol` |
| `src/privateHub/AccessControl/libraries/AccessManagerRoleConfigLib.sol` | `59947fa45dacdc66aa276830cf01d883c906a5b5` | 13,933 | `AccessManagerRoleConfigLib.sol` |
| `src/privateHub/AccessControl/libraries/AccessManagerContractScopedLib.sol` | `4a21bcb06487d206c018c1cb55b383d854acd64e` | 8,679 | `AccessManagerContractScopedLib.sol` |
| `src/privateHub/ParticipantStorage/ParticipantStorageV1.sol` | `bb928c3b816d57fff7344f352cf800810c68a50c` | 13,657 | `ParticipantStorageV1.sol` |
| `src/privateHub/ParticipantStorage/modules/AuditManager/AuditManagerV1.sol` | `4008b400d34d4b95e35ea2a2c0550b3661731b09` | 11,864 | `AuditManagerV1.sol` |
| `src/privateHub/ParticipantStorage/modules/ParticipantCore/ParticipantCoreV1.sol` | `4eedbb25d5dd1faaf57d4deb7eb1cc8fa483e271` | 13,429 | `ParticipantCoreV1.sol` |
| `src/privateHub/ParticipantStorage/libraries/ParticipantStructs.sol` | `21aaa62aa7ce7947cfbcd3963a47182d2b57088f` | 1,483 | `ParticipantStructs.sol` |
| `src/test/unit/access-control/RaylsAccessManagerV1.t.sol` | `bdac563b73cf78ce348bb1556d8854c403b0b32a` | 26,385 | `RaylsAccessManagerV1.t.sol` |
| `hardhat/tasks/deploy/private-hub.ts` | `f5f9a0f989d6e24c8ffd8bd356211283529aa0bc` | 44,631 | `private-hub.ts` |
| `hardhat/tasks/audit/check-roles.ts` | `455b67e7493506606a66f1fe8db3d3cd99bf8580` | 33,933 | `check-roles.ts` |
| `hardhat/tasks/audit/expected-roles/pnh.ts` | `5d6da717a7f9ab84d085c622853da6351325d44d` | 3,480 | `expected-roles-pnh.ts` |
| `hardhat/tasks/interact/access-control/activate-business-roles-pnh.ts` | `27d7dda63ee8b09107c74b569f8a4e3e19ed539c` | 12,731 | `activate-business-roles-pnh.ts` |
| `hardhat/tasks/interact/access-control/activate-business-roles-pn.ts` | `d6c72ca2c74cca35a468fede971868789129fa1c` | 11,945 | `activate-business-roles-pn.ts` |

## Integrity and interpretation

- Git blob IDs are upstream Git object identifiers, **not SHA-256 file hashes**.
- SHA-256 digests have not yet been computed.
- These are public source snapshots at one pinned commit, not proof of deployed bytecode.
- The Foundry test file is a test definition; it has not been executed.
- The Hardhat deployment, role activation, and audit files describe repository implementation and intended workflows; they do not prove a particular customer deployment used these exact settings.
- No Foundry or Hardhat commands were executed in this collection.
- This is an initial read-only static source review, not a complete security audit.
