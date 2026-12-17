# Paladin / Zeto privacy-domain, signing and oversight comparison

**Review date:** 2026-12-17  
**Paladin source snapshot:** LFDT-Paladin/paladin commit 67b3c0cf35193a4baa56995d4d843f531d35beb9 (2026-12-15)  
**Zeto source snapshot:** LFDT-Paladin/zeto commit acc6e96a1b719b9e57a0ca6b609ebe88ac469557 (2026-12-14)  
**Besu documentation snapshot:** besu-eth/besu-docs commit 47b0ea54f653f02fbedb8f04cea5cdea4efb8767 (2026-12-16)  
**Scope:** compare confidentiality recipients, transaction submission signers, execution endorsers, notary and audit authority. Static documentation/source review only.

## KAL-013 — Noto: designated notary is the transaction processor and full-visibility trust anchor

Pinned source file:
- Paladin doc-site/docs/architecture/noto.md, blob d150dea2e5c4027fba99e51b2d2f1de8065daa4e

Direct documentation observations:
- Noto is a confidential UTXO token managed by one designated notary.
- On the base ledger, UTXO states appear as hashes; private ownership/value data is exchanged through private channels.
- The notary validates every transaction proposal, including sender authenticity, input/output ownership and value conservation, and submits all transactions to the shared base ledger.
- Every request includes a sender EIP-712 signature validated by the notary.
- Besu's current privacy overview says the notary co-signs every transfer, has full visibility into all balances and transfers, while each participant sees only transactions they are involved in.
- In basic mode, mint restriction defaults to notary-only. In hooks mode, a private Pente contract applies custom policy; the hook's privacy group may be visible only to the notary or may include additional parties for observability. The docs warn that hook mode disables the basic notary constraints, so custom hooks must enforce relevant policies themselves.
- The notary is a transaction processor/trusted intermediary, not automatically an independent regulator or external auditor. It may be an issuer/custodian selected to maintain oversight of the token.

**Narrow conclusion:** Noto provides built-in notary oversight with full token-level balance/transfer visibility, at the cost of trusting the notary to validate and not front-run transfers. This differs from a separate read-only auditor key: the notary is part of every transaction's authorization/submission path.

## KAL-014 — Pente: group visibility versus submitter signature and member endorsement

Pinned Paladin files:
- doc-site/docs/architecture/pente.md, blob e78a9b66441ed2c4867e3e2b61c9b228c1a1f288
- domains/pente/src/main/java/io/kaleido/paladin/pente/domain/PenteDomain.java, blob 2fc967b11c67ad66bf6f05c8b0bc63a29ea003d5
- domains/pente/src/main/java/io/kaleido/paladin/pente/domain/PenteConfiguration.java, blob bf4b7f19a8da7ed5d8fc806e12e6cbfd29f1a2b8

Direct observations:
- Private EVM state and contract history are confined to a Pente privacy group; members share an encrypted EVM environment and non-members cannot see the group's private state.
- The base EVM records salted-hash commitments and verifies signatures; the detailed private state stays with the group.
- The Pente architecture documentation says all privacy-group parties endorse exact state transitions, and the transition ABI accepts EIP-712 signatures from all parties in the group.
- The Java implementation's transaction assembly builds the required endorser list from every member of the privacy group and uses AttestationType.ENDORSE.
- The same implementation says its current endorsement threshold is 100%; the source comments cite recovery/gap-fill complexity if a member were not required to endorse.
- Any privacy-group member can initiate/submit a transaction, but the current Pente path still builds an endorsement plan involving all group members.

### Why the Besu comparison table appears different

The Besu documentation page Privacy with Paladin (pinned to commit 47b0ea54f653f02fbedb8f04cea5cdea4efb8767) says, in its summary table, "Who must sign: Submitting node" for Pente. The same page's Pente narrative says other group members endorse each EVM execution, and the pinned Pente source explicitly creates an all-member endorsement plan.

These statements describe different stages/terminology:
1. The submitting node signs and submits the transaction request.
2. The privacy-group members provide off-chain endorsements for the exact private state transition.

The summary table's "Who must sign" label is therefore under-specified if read as the complete execution-approval policy. The Pente architecture and source are clearer about group-member endorsements. Do not quote the table alone to claim only one member authorizes a Pente state transition.

**Narrow conclusion:** Pente has no external trusted notary by default; confidentiality is group-scoped, and group members participate in approving transitions. At the pinned implementation, the threshold is unanimity (100%), which creates a potential availability dependency on each group member. This is a source-level Pente fact, not a universal statement about all Paladin domains.

## KAL-015 — Zeto: standard ZK transfers versus non-repudiation/arbiter variant

Pinned Zeto repository:
- README blob 6e1f860450074b099bce5c1a122c20143a76fb07
- doc-site/docs/implementations/anon_enc_nullifier_non_repudiation.md, blob 184b2ea735e0640daaef7601813b562672560f05
- doc-site/docs/implementations/anon_enc_nullifier_kyc.md, blob 860b0d8bd2f19d600cda132d5325fa1a34c161da
- solidity/contracts/zeto_anon_enc_nullifier_non_repudiation.sol, blob 1cd8bb017c7d0a2b14037f5c45c3bac6678c6b7e
- solidity/contracts/zeto_anon_enc_nullifier_kyc.sol, blob 57d9675fa1f0f576421b76f37931291f23c477e6

### Standard Zeto privacy model
Paladin's generic Zeto architecture says Zeto uses UTXO commitments and Groth16 proofs; the proof demonstrates ownership and value conservation without revealing amounts. It describes no trusted third party/co-signer in the base Zeto model. The generic visibility summary says sender and receiver can see amounts.

### KYC variant
Zeto_AnonEncNullifierKyc adds registry-membership proofs for sender and receiver public keys. The implementation checks that both input/output owners are present in the identity registry. This is an eligibility/KYC policy, not evidence of a regulator seeing every transaction's plaintext details.

### Non-repudiation variant
The separate Zeto_AnonEncNullifierNonRepudiation pattern introduces a trusted auditing authority:
- Its documentation says ownership information for UTXOs is encrypted to an authority's registered public key so only the designated authority can decrypt the ownership information.
- The contract stores an arbiter public key. setArbiter(uint256[2]) is onlyOwner.
- Its source comments say a second encryption envelope is added to the receiver-bound envelope, with the same plaintext encrypted to the arbiter public key; the arbiter can later decrypt transfer envelopes visible on-chain.
- A separate non-repudiation transfer event exposes the authority-bound encrypted envelope along with the receiver-bound envelope and public metadata.

**Narrow conclusion:** Paladin's default Zeto domain does not require a trusted notary; however, a specific Zeto implementation variant can introduce a designated authority/arbiter key for non-repudiation. Do not generalize "Zeto has no auditor" or "all Zeto transfers are visible only to sender and receiver" across every implementation. Also do not generalize the non-repudiation arbiter feature to all Zeto token contracts.

## Cross-domain oversight model

| Domain / variant | Who can see private details? | Who authorizes or endorses? | Oversight interpretation |
|---|---|---|---|
| Pente | Members of the privacy group; non-members do not receive group state | Submitting node signs/submits; group members endorse the exact state transition in the pinned implementation | Shared private compute; membership grants data visibility, not a separate regulator key |
| Noto basic | Designated notary has full visibility; each participant sees only own transactions | Sender signs request; notary validates/co-signs/submits | Notary is trusted transaction processor and oversight point, not independent read-only auditor |
| Zeto standard | Sender and receiver for private values; base chain has commitments/nullifiers | Sender submits with ZK proof; no trusted co-signer | No trusted oversight party by default |
| Zeto KYC variant | Eligibility is checked against identity registry; this alone is not plaintext auditor access | Sender proof plus registry-membership proof | KYC gate is not synonymous with transaction auditor visibility |
| Zeto non-repudiation variant | Receiver gets receiver-bound envelope; designated authority can decrypt authority-bound ownership/transfer envelope | Owner sets arbiter public key; proof ensures both encrypted envelopes correspond to same transfer | Explicit authority/arbiter oversight exists only in this selected implementation variant |

## Limitations

- Paladin/Zeto sources are pinned source/documentation only; no customer deployment, privacy-group membership, notary address, token contract, arbiter key or transaction was inspected.
- The current Paladin Pente implementation says 100% member endorsement. Besu's summary table's "submitting node" label is under-specified; the narrative and Pente source distinguish submission signing from group endorsement.
- Zeto authority visibility is variant-specific. The reviewed non-repudiation contract encrypts ownership/transfer envelope data to an arbiter; this must not be generalized to standard Zeto, every KYC token or every Paladin deployment.
- No conclusion is drawn that a Zeto arbiter is an independent regulator; it is an authority designated by the token contract owner.
