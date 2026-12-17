# Rayls Enygma Institutional browser demo — delegated channel-key audit

**Review date:** 2026-12-17  
**Upstream repository:** https://github.com/raylsnetwork/Enygma  
**Pinned commit:** `a2f3930b574609e384463b1510ef6755fcc4de03`  
**Method:** static inspection of the interactive-demo README and its headless test suites. No production network, API or RPC is accessed.

## 1. What the browser demo claims

The `enygma_demo` README describes a single-file browser walkthrough with no build step, no server and **no network access of any kind**. It presents Institutional Payments through four perspectives: Bank, Private Network Hub, Regulator and Operator. The README explains that the same ledger is rendered differently according to the keys held by each party, rather than a UI permission flag.

The README distinguishes what is computed from what is substituted:
- real in-browser computations include Pedersen commitments, HKDF-SHA256 derivations and AES-256-GCM payloads;
- production Poseidon is replaced with SHA-256;
- BN254 is replaced with secp256k1;
- ML-KEM-768 encapsulation is replaced with a consistent pairwise secret;
- Groth16 proofs are represented by a placeholder digest.

This is a computational browser demo/prototype, not a client connected to a private bank network or a deployed verifier.

Source:
- `enygma_demo/README.md`, blob `eba8cd4902141e0befba08a5fb8c7be53b66c7ea`.

## 2. Institutional demo: pairwise channel-key disclosure to the Regulator

The test source `enygma_demo/tests/aud-test.cjs` (blob `d3b45cb5d8ce62eb28042a12e298f55b9f207fbc`) defines assertions for a specific Institutional demo audit flow. This review inspected the test source but did not execute Chromium or run the suite:

1. Bank 1 and Bank 2 have a pairwise channel that begins unaudited.
2. Bank 1 discloses its B1↔B2 channel key to the Regulator.
3. The Regulator selects that pair and decapsulates the disclosed channel ciphertext using the delegated view key.
4. The demo recomputes `SHA256(0x01 || ss)` and compares it with the stored `channelId`.
5. Only a matching result is marked verified. The test deliberately changes a channel ID to a mismatch and verifies it is not marked audited.
6. A bank opening its own channel is explicitly not treated as an audit; the test says only the Regulator marks the pair as verified.

This is a **per-bank-pair selective disclosure model** in the browser demo: a bank delegates a channel key for a specific counterparty pair, and the Regulator can verify that pair. The test also shows remaining agreed-but-unaudited pairs still need their own audit action.

### What the demo does not establish

- It does not show a production chain call, deployed contract, real ML-KEM-768 encapsulation or Groth16 verification; the README describes the substitutions.
- It does not show a regulator key scoped to a calendar period or a single transaction. The disclosed object in this flow is the pairwise channel key.
- It does not prove the demo's mechanism is shipped in the account-based `enygma_payments` package or used by a named bank.
- It does not prove how the key is held, rotated or revoked in production.
- It does not reconcile the demo's pairwise channel disclosure with the product page's account/time/individual-transaction wording.

## 3. Institutional Bridge demo corroboration

The `enygma_demo/tests/bridge-test.cjs` source (blob `964b34dd836e58316f5f90fdd519f1a9985692cf`) defines assertions switching among Private Network, Bank 1 and Regulator perspectives. This review did not execute the suite. Its assertions state that:
- the Private Network cannot attribute any seeded note leaves or read their amounts;
- Bank 1 recognises and reads only its own notes;
- the Regulator attributes all seeded note leaves via delegated view keys.

This corroborates a **key-holder-based perspective model** in the interactive Institutional demo. It is still an in-browser demonstration, with the substitutions and no-network limitation described above.

## 4. Reconciliation with the account-based package

The same pinned Enygma repository has a separate `enygma_payments` account-based package. Its README and protocol document explicitly mark the formal Section 7 auditing subsystem as design-only/not implemented in that package, and state that its written auditing design cannot provide scoped/revocable auditing as written.

The existence of the separate browser demo should therefore be recorded accurately:
- **conceptual/demo evidence:** pairwise channel-key disclosure to a Regulator is implemented and tested in a no-network browser demo;
- **account-based package implementation status:** formal auditing mechanisms in `enygma_payments` remain marked design-only at this public source commit;
- **product/deployment status:** no build/version or named production deployment has been matched to the demo or the product page's scoped-view claim.

The demo narrows the public-source gap: it shows a proposed selective-disclosure workflow at the channel-pair level. It does not establish production implementation or the advertised account/time/transaction-scoped disclosure.

## 5. Questions for product/deployment adjudication

- Is the production Enygma Institutional auditor mechanism based on the demo's pairwise channel-key disclosure, or on another implementation?
- What exact code version implements the actual ML-KEM-768 key delegation and verification? Where is its production verifier/client build?
- Does the product support account-level, time-window and single-transaction scopes separately? The demo suite only verifies pairwise channel disclosure.
- What is the lifecycle of a delegated pairwise channel key: custody, rotation, revocation and treatment of historical transactions?
- Which named institutional deployment can provide a non-secret build/version ID, architecture diagram and deployed contract/verification addresses?

No customer production environment, private key, regulator key, live RPC or network endpoint was accessed.
