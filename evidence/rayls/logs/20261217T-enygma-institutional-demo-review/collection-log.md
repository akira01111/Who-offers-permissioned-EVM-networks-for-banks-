# Collection log — Enygma Institutional browser demo audit review

Date: 2026-12-17
Upstream repository: raylsnetwork/Enygma
Pinned commit: a2f3930b574609e384463b1510ef6755fcc4de03

Reviewed:
- enygma_demo/README.md;
- enygma_demo/tests/aud-test.cjs;
- enygma_demo/tests/bridge-test.cjs;
- enygma_payments/protocol_description.md implementation-status warning.

Actions:
- Confirmed the demo README says it is a single-file browser walkthrough with no server/network access.
- Recorded the listed production-to-demo cryptographic substitutions: Poseidon→SHA-256, BN254→secp256k1, ML-KEM-768→consistent pairwise secret, Groth16→placeholder digest.
- Inspected the Institutional aud-test: a bank discloses one pairwise channel key to the Regulator; the Regulator decapsulates, recomputes the channelId and checks equality; mismatched channel IDs are not marked audited; a bank's own opening is not an audit.
- Inspected the Bridge test: network perspective cannot attribute notes, bank sees its own notes, regulator sees all seeded leaves through delegated view keys.
- Reconciled the demo with enygma_payments' explicit statement that its formal auditing subsystem is design-only/not implemented.

Not performed:
- no Chromium/browser test run by this research review;
- no real network call or production deployment match;
- no full production ML-KEM/Groth16 verification;
- no proof of time-period or single-transaction scope;
- no key custody or revocation configuration inspected.

Interpretation: this demonstrates a pairwise selective-disclosure model in an interactive demo only. It is not evidence of a production deployment or of the exact scoped regulator features claimed on the Enygma Institutional product page.


Execution clarification: the two Playwright test files were read as source evidence only; this review did not run Chromium, npm test or any test suite.
