# Independent review adjudication — 19 December 2026

**Scope:** Reconcile the three findings raised for independent review: Rayls auditor scope, AvaCloud EncryptedERC auditor assignment, and Kaleido Project Garuda privacy evidence.

This note records the adjudication and precise evidence boundaries. It does not change the underlying research classifications or claim customer-deployment verification where none exists.

## 1. Rayls — standard Private Network and Enygma Institutional

**Disposition: Partially agree; preserve the distinction.**

The standard Rayls Private Network documentation describes the operator as the Auditor, with network-wide read-only visibility into cross-chain traffic and Enygma transfers. It explicitly says there are no scoped view keys in the standard model. Same-Sovereign activity remains local.

The separate Enygma Institutional product page claims production use and a designated regulator's read-only view scoped to an account or time period, with individual-transaction disclosure also described. This is a product-level claim. It is not evidence that scoped access is a standard feature of every Private Network, nor does it independently identify a customer deployment or establish its implementation.

The public Enygma source snapshot and demo evidence remain version-specific and are not mapped to the product page's claimed production deployment. They must not be used to categorically deny that a separate private, later or customer-specific implementation exists.

**Publication wording:**

> The standard Rayls Private Network documentation describes a network-wide, read-only operator view and explicitly says that scoped view keys are not part of that standard model. Separately, Rayls markets Enygma Institutional with scoped regulator access. The product claim is not mapped in the public evidence reviewed to a named deployment or a verifiable implementation, so it should not be treated as a standard feature of every Private Network.

**Status:** Standard model documented; separate product claim recorded; named deployment and implementation mapping unresolved.

Sources:
- https://docs.rayls.com/docs/enygma-privacy-and-auditing
- https://docs.rayls.com/docs/operating-a-rayls-private-network
- https://www.rayls.com/products/enygma-institutional
- https://github.com/raylsnetwork/Enygma/tree/a2f3930b574609e384463b1510ef6755fcc4de03

## 2. AvaCloud — EncryptedERC auditor assignment

**Disposition: Agree; source-level evidence supports the fuller wording.**

At pinned commit `8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1`, the inspected `AuditorManager.sol` stores one current auditor address and public key per EncryptedERC contract instance. In `EncryptedERC.sol`, `setAuditorPublicKey(address user)` is `onlyOwner` and `onlyIfUserRegistered(user)`; it retrieves the registered user's public key and calls `_updateAuditor(user, publicKey_)`. That update changes both the auditor address and public key and emits `AuditorChanged`.

The source therefore supports saying that the owner can designate or replace the registered user serving as auditor, with the corresponding registered public key. The assignment is per EncryptedERC contract instance, not one global auditor role for the entire Avalanche L1.

The SDK's `auditorDecrypt` documents client-side decryption by the designated auditor. Neither the SDK nor the inspected contract establishes account-, time-window- or transaction-scoped cryptographic access. No Oumla contract address, deployed version, owner, auditor assignment or auditor key custody was verified.

**Publication wording:**

> In the inspected EncryptedERC source revision, the contract owner can designate a registered user as the auditor through `setAuditorPublicKey`. The function retrieves that user's registered public key and updates both the auditor address and key for that EncryptedERC contract instance. The inspected source does not establish account-, time-window- or transaction-scoped auditor access, and it does not verify the auditor configuration used by Oumla.

**Status:** Generic contract-level assignment verified at pinned source; Oumla deployment configuration unresolved.

Sources:
- https://github.com/ava-labs/EncryptedERC/tree/8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1
- https://github.com/ava-labs/EncryptedERC/blob/8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1/contracts/auditor/AuditorManager.sol
- https://github.com/ava-labs/EncryptedERC/blob/8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1/contracts/EncryptedERC.sol
- https://docs.avacloud.io/encrypted-erc/usage/useEERC

## 3. Kaleido — Bank Indonesia Project Garuda PoC

**Disposition: Agree on the scope; resolve page numbers by language edition.**

The BI report describes the tested Kaleido Hyperledger Besu PoC, including QBFT, PDM/mTLS, and an event-subscription privacy limitation. The event limitation is specific to the tested PoC configuration. It is not evidence of a general flaw in every Kaleido product or deployment.

The independent review's printed page 37 reference is correct for the **English** PDF linked in Source Register record KAL-003. The Indonesian-language edition has different printed pagination: the event-subscription passage continues across printed pages 35–36, with the conclusion on printed page 36. These are two language editions of the same report, not contradictory findings.

For consistency, the article and the existing KAL-003 record should cite the English PDF and printed page 37. If the Indonesian PDF is cited, use printed page 36 for the conclusion. Do not replace the English reference with page 35.

**Publication wording:**

> In Bank Indonesia's December 2024 Project Garuda PoC, the tested Kaleido Hyperledger Besu privacy model used a Private Data Manager with mutual-TLS point-to-point delivery. BI also reported that event subscriptions could expose details of encrypted transactions, causing the tested model to fail its first privacy criterion (English report, printed p.37). This finding is specific to the PoC configuration, not evidence of a general limitation across all Kaleido deployments.

**Status:** PoC configuration and limitation documented by BI; no generalization to non-PoC deployments.

Sources:
- English report: https://www.bi.go.id/en/rupiah/digital-rupiah/Documents/Laporan_POC_Proyek_Garuda_EN.pdf
- Indonesian report: https://www.bi.go.id/id/rupiah/digital-rupiah/Documents/Laporan_POC_Proyek_Garuda_ID.pdf

## Final adjudication

| Topic | Decision |
|---|---|
| Rayls standard Private Network vs Enygma Institutional | Preserve distinction; do not equate product claim with standard implementation |
| AvaCloud EncryptedERC | State owner-controlled auditor address and registered public key assignment per contract instance |
| Oumla auditor configuration | Remains unverified |
| Kaleido Project Garuda event-subscription limitation | Cite English report printed p.37; Indonesian edition printed p.36 |
| General Kaleido deployment limitation | Not established |

No claim is made that the unresolved deployment questions have been answered. No repository code, deployment or customer configuration was changed or inferred.
