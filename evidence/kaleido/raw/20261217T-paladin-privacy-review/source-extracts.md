# Paladin privacy architecture review — Kaleido ecosystem

**Review date:** 2026-12-17  
**Pinned upstream repository:** `LFDT-Paladin/paladin`  
**Pinned commit:** `67b3c0cf35193a4baa56995d4d843f531d35beb9` (main, observed 2026-12-17)  
**Scope:** Paladin's EVM privacy model and relationship to Kaleido. This is a documentation/source review, not a running deployment test.

## KAL-008 — Kaleido's Paladin product page
URL: https://www.kaleido.io/paladin

Kaleido describes Paladin as an open-source framework for programmable privacy on EVM. The page identifies Paladin as an LF Decentralized Trust project, says the code is Apache 2.0 licensed, and says Kaleido was an original creator and lead maintainer. It says Paladin runs natively on the Kaleido platform and integrates with Digital Asset, Web3 Middleware and Chain Infrastructure products.

The page lists three privacy approaches:
- Zeto — ZK-based private token transfers;
- Noto — notary-based transfers;
- Pente — private EVM execution.

Kaleido describes programmable privacy rules in smart contracts, confidential transactions and selective disclosure.

**Limit:** this is a vendor product page. It establishes Kaleido's claimed role and platform integration, not a specific bank's deployed Paladin topology or privacy policy.

## KAL-009 — Paladin programming model (pinned source documentation)
Repository URL: https://github.com/LFDT-Paladin/paladin/tree/67b3c0cf35193a4baa56995d4d843f531d35beb9

File: `doc-site/docs/architecture/programming_model.md`  
Blob SHA: `72245a98b8b2c68a16bf6c31c4556cf8aed855e6`

The documentation describes three layers:

1. **Base EVM ledger.** Privacy-preserving contracts are backed by EVM smart contracts on a base ledger, which may be Hyperledger Besu or another EVM-compatible ledger. The base contract must not need the private data. State transitions can be finalized through an on-chain ZKP verification or by recording off-chain pre-verification / endorsement.
2. **Private state and transaction management.** An off-chain runtime uses private state to assemble transactions, collect endorsements/signatures and create proofs or notarization certificates. The base EVM remains the source of truth for finalization. The documentation describes private state as selectively distributed only to parties with rights to see it.
3. **Private EVM / privacy groups.** A privacy group supports a chain of private smart-contract transactions on one shared base ledger. The documentation says all parties in the privacy group pre-verify and endorse all transitions, with the transaction's required data kept confidential to the group.

The documentation says a base-ledger transition may be finalized either through a ZKP verified during execution or through an off-chain verifier/notary/endorsement model whose authorization is checked by the base smart contract. These are distinct privacy and trust models and should not be collapsed into one claim.

## KAL-009A — Pente private EVM architecture (same pinned commit)
File: `doc-site/docs/architecture/pente.md`  
Blob SHA: `e78a9b66441ed2c4867e3e2b61c9b228c1a1f288`

The Pente documentation says:
- Private smart contracts exist within a privacy group.
- Full transaction execution is endorsed off-chain before submission.
- Signed transaction inputs/outputs and execution results are represented on the base EVM as commitments (salted hashes).
- Each privacy group is represented by a unique EVM smart contract on the base ledger.
- The Pente private domain uses the Besu EVM as a code module for pre-execution inside the Paladin runtime; a local Besu node does not have to be co-located with Paladin.
- Private transactions can interoperate atomically with other privacy-preserving token contracts through Paladin.

This supports an important distinction: the public/permissioned EVM ledger can retain verifiable commitments while the detailed execution state is confined to the privacy group. The base chain does not simply become invisible; it remains the finalization and integrity layer.

## KAL-010 — Pente implementation source at the same pinned commit

Source repository: https://github.com/LFDT-Paladin/paladin/tree/67b3c0cf35193a4baa56995d4d843f531d35beb9

Files inspected:
- `domains/pente/src/main/java/io/kaleido/paladin/pente/domain/PenteDomain.java` — blob SHA `2fc967b11c67ad66bf6f05c8b0bc63a29ea003d5`
- `domains/pente/src/main/java/io/kaleido/paladin/pente/domain/PenteConfiguration.java` — blob SHA `bf4b7f19a8da7ed5d8fc806e12e6cbfd29f1a2b8`
- `domains/pente/src/test/java/io/kaleido/paladin/pente/domain/PentePrivacyGroupTest.java` — blob SHA `45989f58e7e41c042de2cf24beec9188c0f89411`

Direct implementation observations:
- `PenteDomain.initDeploy` accepts the `group_scoped_identities` endorsement type in the inspected Pente path.
- The implementation comment says the Pente endorsement threshold is 100% at this point in the source, citing architectural concerns around members missing transitions when not required to endorse.
- During transaction assembly, Pente builds the required endorser list from the privacy group's members and adds all of them to the endorsement attestation plan.
- The configuration object also carries a threshold field, but the inspected Pente deployment path explicitly documents the current 100% behavior.

**Narrow conclusion:** for the Pente implementation at this pinned commit, the described privacy-group transaction model requires endorsement from every group member. This is a source-level property of the inspected Pente path, not proof that every Paladin domain or every customer deployment uses Pente.

**Operational implication (inference):** unanimity can create a liveness/availability dependency on every configured group member. Actual timeout, recovery, member replacement and business-continuity behavior require separate verification.

## Version context

GitHub's latest Paladin release endpoint returned `v1.0.0`, published `2026-06-25T14:32:59Z`. The working `main` snapshot reviewed here is commit `67b3c0cf35193a4baa56995d4d843f531d35beb9`, committed 2026-12-15, and is newer than that release tag. Release tag and moving `main` should not be conflated.

## Working interpretation and limitations

Paladin adds a transaction-data privacy layer on top of an EVM base chain. It is not itself the same thing as Kaleido's consortium-membership governance or EVM Gateway RPC authentication.

A compliance analysis must identify, for each Paladin domain:
- which entities are members of the privacy group;
- who can endorse or pre-verify transactions;
- whether the model uses ZKP or a trusted notary/endorsement path;
- who operates the off-chain Paladin nodes and stores private state;
- whether a separate regulator/auditor view is deployed, and what data/key scope it has.

A notary or privacy-group member is not automatically an independent external auditor. The sources reviewed do not establish a universal Kaleido/Paladin regulator access model.

No Paladin runtime, customer tenant, bank deployment, transaction, or RPC endpoint was accessed in this review. All conclusions are documentation/source-level only.
