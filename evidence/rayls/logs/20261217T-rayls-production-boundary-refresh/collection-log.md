# Collection log — Rayls production boundary refresh

Date: 2026-12-17  
Run: 20261217T-rayls-production-boundary-refresh

Reviewed official documentation:
- Interacting with Rayls.
- Running a Private Network.
- Private Network design options.
- Installing a Private Network.
- Existing Enygma privacy/auditing and Enygma Institutional product documentation.

Reviewed pinned source repositories:
- rayls-sovereign-pnh-governance commit 2f2bf83ab08805e42c7d4f0f60cbb232572c6ac3.
- rayls-sovereign-relayer commit b01b427de4cfc2ac66e75eba0d5070b73a3b137c.
- rayls-sovereign-gnark-api commit be20e7fb1fcbafccbc5450d0b5900e27c2e53788.
- rayls-sovereign-contracts commit ed8863885c8ed5d5d317d47a34c063907192687a.

Actions:
- Reconciled standard Private Network operator-wide audit visibility against the separate Enygma Institutional scoped-regulator product claim.
- Confirmed the governance API reference router registers /audit/* and /flagged without JWT middleware while selected governance/balance routes use RequireAuth.
- Cross-checked documentation's operator-network/authentication-gateway deployment requirement.
- Rechecked CTS gRPC server mTLS/TLS 1.3 setup, lack of visible per-RPC identity authorization wiring, and key-returning GetSignKeys/GetPaymentSpendKey handler methods.
- Inspected current epoch 2 trusted-setup manifest, contributor records, signed attestations, Drand beacon rounds and matching verifier-update claims in the contracts repository.
- Recorded that the public ceremony verification command and on-chain verifier matching were not run.

No production API, customer network, RPC endpoint, CTS credentials, certificate private key, KMS secret, view key or other secret material was accessed. No tests or deployment changes were performed.
