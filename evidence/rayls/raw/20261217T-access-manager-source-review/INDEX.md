# Rayls Access Manager source snapshot

This folder preserves exact upstream Solidity source files fetched read-only from:

- Repository: https://github.com/raylsnetwork/rayls-sovereign-contracts
- Pinned commit: `ed8863885c8ed5d5d317d47a34c063907192687a`
- Access date: 2026-12-17

## Preserved source files

| Upstream path | Upstream Git blob ID | Bytes | Preserved filename |
|---|---|---:|---|
| `src/privateHub/AccessControl/RaylsAccessManagerV1.sol` | `a6c653aa667875a80b5e76e22479118aa62dce09` | 16,145 | `RaylsAccessManagerV1.sol` |
| `src/privateHub/AccessControl/AccessManagerTypes.sol` | `a42c1194f4c261ece1232f78061d260af5a503d4` | 7,985 | `AccessManagerTypes.sol` |
| `src/privateHub/ParticipantStorage/ParticipantStorageV1.sol` | `bb928c3b816d57fff7344f352cf800810c68a50c` | 13,657 | `ParticipantStorageV1.sol` |
| `src/privateHub/ParticipantStorage/modules/AuditManager/AuditManagerV1.sol` | `4008b400d34d4b95e35ea2a2c0550b3661731b09` | 11,864 | `AuditManagerV1.sol` |
| `src/privateHub/AccessControl/RaylsAccessManaged.sol` | `92cac7c0d66e14605e4bd8d451721aabef570bd4` | 5,517 | `RaylsAccessManaged.sol` |
| `src/privateHub/AccessControl/libraries/AccessManagerAuthLib.sol` | `7162ea6c8a3341a870c4f683ba9b75d2441d3c8f` | 5,196 | `AccessManagerAuthLib.sol` |
| `src/privateHub/AccessControl/libraries/AccessManagerRoleConfigLib.sol` | `59947fa45dacdc66aa276830cf01d883c906a5b5` | 13,933 | `AccessManagerRoleConfigLib.sol` |
| `src/privateHub/AccessControl/libraries/AccessManagerContractScopedLib.sol` | `4a21bcb06487d206c018c1cb55b383d854acd64e` | 8,679 | `AccessManagerContractScopedLib.sol` |
| `src/test/unit/access-control/RaylsAccessManagerV1.t.sol` | `bdac563b73cf78ce348bb1556d8854c403b0b32a` | 26,385 | `RaylsAccessManagerV1.t.sol` |

All files are stored in this directory. The original upstream relative paths are recorded above because the preserved snapshot uses short filenames.

## Integrity and interpretation

- Upstream Git blob IDs are recorded as source identifiers. They are **not SHA-256 file hashes**.
- SHA-256 digests have not yet been computed.
- These are source snapshots at a pinned public Git commit, not proof of deployed bytecode.
- The presence of a test file does not mean the tests were executed.
- No Foundry or Hardhat tests were run in this collection.
- This is an initial read-only static source review, not a complete security audit.
