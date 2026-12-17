# Rayls Enygma auditing implementation review

**Review date:** 2026-12-17  
**Pinned upstream repository:** https://github.com/raylsnetwork/Enygma/tree/a2f3930b574609e384463b1510ef6755fcc4de03  
**Pinned commit:** `a2f3930b574609e384463b1510ef6755fcc4de03`  
**Upstream commit date:** 2026-12-05 23:49:22 UTC  
**Method:** static read-only inspection of repository README, protocol documents, Go implementation and Solidity UserRegistry at the pinned commit. No tests, deployment or RPC calls were run.

## 1. First distinguish the Enygma variants

The top-level Enygma README separates four protocol variants:
- Enygma Institutional Payments — account-based;
- Enygma Retail Payments — UTXO-based;
- Enygma DvP — UTXO-based;
- Enygma DvP Auctions — UTXO-based.

This distinction matters for the Enygma Institutional product claim. Evidence from Retail Payments must not be presented as implementation evidence for the account-based Institutional Payments variant unless a product/deployment link is established.

Source:
- `README.md`, blob `b2baecaade4ed32b3955c91d811a0f6543addb80`.

## 2. Account-based Enygma Institutional Payments: auditing is marked design-only

### Files inspected
- `enygma_payments/README.md`, blob `689e675a338f2e9c31ba9002a6575e74ede7c544`.
- `enygma_payments/protocol_description.md`, blob `c243f77297da136e821c104239fa1627e4ec4fe0`.

The `enygma_payments` README labels the package as the account-based Enygma Payments variant and includes a Fix M-12 implementation-status notice. It states the AES-GCM-256/HKDF transaction-ciphertext mechanism and the auditing subsystem are design, not implemented.

The protocol description repeats an explicit warning at its beginning:
- all of Section 7 (Auditing), including long-term view-key sharing, ephemeral view-key sharing and universal auditing, is design-only;
- the repository has no auditor role, address, escrow, key-sharing mechanism or auditor event for this variant;
- the ciphertext payload and tag-scanning retrieval path required for that design are not implemented in this package.

The beginning of Section 7 repeats the same status: no auditor role, address, escrow or key-sharing mechanism exists in `enygma_payments` at this commit.

### Scoped-audit limitation in the written design

The same top-level warning explains that even the described design would not provide scoped/revocable auditing as written. It says the value needed to open a transaction is a Pedersen blinding shared by both parties and the epoch anchor means one disclosure opens all transactions between that pair for the whole epoch window in both directions. The document's stated conclusion is that this design would be permanent and universal, not per-transaction and revocable.

### Narrow conclusion

At the pinned public source snapshot, the **account-based `enygma_payments` implementation explicitly marks its auditing subsystem as not implemented**. Its design document also says its described construction cannot implement the product page's transaction/time-scoped audit model as written.

This is a finding about this public repository variant and version. It does **not** prove that Enygma Institutional has no other private implementation, later branch, customer-specific implementation or separate production codebase. No product build identifier or named customer deployment was matched to this repository commit.

## 3. UTXO-based Enygma Retail Payments: per-user audit escrow exists, but the repository says demo-only

### Files inspected
- `enygma_retail_payments/README.md`, blob `adf98f8bb9de9b64f1237e430f9c15c9816e86c3`.
- `enygma_retail_payments/protocol_description.md`, blob `0949d37b027bbf6bc86b1dd3ee08e7cd0af662a8`.
- `enygma_retail_payments/src/core/auditor/auditor.go`, blob `dc15766cb125f7dce036c4c24b485df6bd86347d`.
- `enygma_retail_payments/src/core/user_registry/audit.go`, blob `cfe57b38a3ee39214af4f261e8efb3149e674838`.
- `enygma_retail_payments/contracts/user_registry/UserRegistry.sol`, blob `41549804297cf2dc51bd53afe8e83efe4968354a`.

The Retail README begins with **“WARNING: Demo purposes only”**. It warns that the repository contains publicly known development mnemonic private keys and that they must never be used on a real network or to hold real funds. Its deploy/init scripts refuse to sign using those development keys except on a local chain.

The implementation itself contains a real per-user audit-escrow code path:
1. Each user generates a spend keypair and a view keypair.
2. At registration, the user encrypts its view private key to the auditor's public ML-KEM-768 key.
3. The resulting audit ciphertext pair (ML-KEM capsule plus AES-256-GCM-encrypted view-key seed) is written to the UserRegistry.
4. The auditor decrypts the escrow and checks that the recovered view key matches the public view key registered by the user.
5. The auditor signs an EIP-712 attestation over that user's registration; the registry accepts the registration only when the signature recovers to its current `auditorSigner`.
6. The auditor's `AuditRegistrations` function iterates through the registry and attempts to recover each user's view key.

The recovered view key is a user's full ML-KEM view key. The demo's auditor then scans the relevant records and decrypts notes visible to those keys. This creates a **per-user selection boundary**: the auditor can read the notes of users whose view keys were escrowed to that auditor. The code does not show a time-bounded or individual-transaction-scoped key in this path.

The registry has one `auditorSigner` setting, replaceable by the registry owner. The per-user attester is recorded and can remain associated with an earlier signer after the current signer is replaced. This is an auditor identity/registration attestation mechanism; it is not itself a cryptographic scope or a revocation mechanism for an already recovered user's full view key.

The Retail protocol document has headings for “Single Transaction Auditing” and “Long-Term Auditing”, but both sections remain `TBD` at the pinned commit. Do not infer transaction-specific or time-window disclosure from the presence of the escrow mechanism.

### Narrow conclusion

The public Retail Payments code demonstrates an implemented **per-user view-key escrow** mechanism in a repository whose README labels the package demo-only. It is evidence of an account/user-level audit construction, not evidence that the product is production-ready or that it implements the Enygma Institutional page's time/transaction-scoped regulator view.

## 4. Reconcile the evidence with Enygma Institutional product claims

The Enygma Institutional product page claims that a designated regulator can receive read-only view access scoped to an account or time period, with individual-transaction disclosure also described.

The public Enygma source snapshot reviewed here produces three separate statements:
- account-based Institutional Payments: auditing is explicitly design-only and the written design says it cannot provide scoped/revocable audit;
- UTXO-based Retail Payments: demo-only package with implemented per-user view-key escrow; transaction-specific and long-term auditing sections are still TBD;
- the top-level Enygma repository lists these as separate protocol variants.

Therefore, **the product-page claim is not mapped to an implementation in the inspected public source snapshot**. There may be a distinct institutional codebase, more recent customer-specific branch, private implementation or service layer. That remains unknown. Request the exact deployed product/version and a source or architecture artefact that implements scoped regulator disclosure before treating the product-page feature as independently verified.

## 5. Questions for production/product adjudication

- Which codebase, release tag or commit implements Enygma Institutional's account-based scoped regulator view?
- Is the product-page model implemented outside the public `enygma_payments` package, or in a later/private version?
- Does the deployed model use a distinct per-transaction/per-period key, selective re-encryption, key derivation with bounded epochs, or another mechanism? Do not assume the Retail per-user escrow implements this.
- Who issues, stores, rotates and revokes the regulator key? Can historical access be revoked or is the full user view key already recoverable?
- Can a named bank/regulator deployment provide an architecture diagram, deployed verifier/contract IDs and a non-secret release identifier matching the scoped-view implementation?
- If Retail-style escrow is reused, how is the user-level full-history visibility limited to an account or period? The reviewed Retail code does not establish such limits.

No customer production environment, contract deployment, regulator key, private key, transaction history or RPC endpoint was accessed.
