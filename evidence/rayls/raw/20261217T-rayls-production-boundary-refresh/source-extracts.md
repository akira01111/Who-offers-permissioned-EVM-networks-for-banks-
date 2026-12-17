# Rayls production-boundary refresh — audit API, CTS authorization and Enygma trusted setup

**Review date:** 2026-12-17  
**Scope:** refresh the standard Private Network auditor model, governance API access boundary, CTS gRPC key-method authorization, and current public Enygma trusted-setup artefacts. Documentary/source inspection only.

## 1. Standard Private Network audit access and API perimeter

### Official documentation reviewed

- Interacting with Rayls: https://docs.rayls.com/docs/interacting-with-rayls
- Running a Private Network: https://docs.rayls.com/docs/running-a-private-network
- Private Network design options: https://docs.rayls.com/docs/private-network-design-options
- Private Network architecture: https://docs.rayls.com/docs/private-network-architecture
- Enygma privacy and auditing: https://docs.rayls.com/docs/enygma-privacy-and-auditing
- Installing a Private Network: https://docs.rayls.com/docs/installing-a-private-network
- Enygma Institutional product page: https://www.rayls.com/products/enygma-institutional

### Current official documentation claims

The standard Rayls Private Network reference design has an operator-run Hub and governance stack. The operator's governance listener uses its operator view secret to recover participant view-key material and decrypt cross-network messages, Enygma transfers and DvP terms. This access is read-only; it does not grant spend authority. Transactions that stay within one Sovereign chain remain local to that institution.

The standard Private Network documentation states that:
- the operator's view is network-wide for cross-chain traffic;
- there is no separate auditor key in the standard production release;
- there are no account-, time-, or transaction-scoped view keys in the standard release;
- the optional `NETWORK_AUDITOR` role is not assigned function selectors in the reference role setup;
- Auditor Explorer and governance API access is controlled by the operator's deployment perimeter.

The documentation describes scoped or configurable auditor access as a possible client-specific/custom development capability, not as a standard production-release default.

### Governance API endpoint authentication

The current Interacting with Rayls documentation separates audit endpoints from authenticated governance/balance endpoints. It marks the following audit routes as requiring no application authentication:
- `GET /audit/transactions` and transaction detail/batch variants;
- `GET /audit/participants`;
- `GET /audit/tokens`;
- `GET /audit/header-proofs`;
- `GET /flagged`.

The page explains that audit responses can contain decrypted transaction details, including addresses and amounts. It explicitly instructs operators to keep the API on the operator's network or put it behind an authentication gateway. Therefore, the absence of application-level authentication on these routes is a documented design choice paired with a deployment-network boundary. It is not evidence that a named deployment exposes the API to the public internet.

Balance and operational governance routes (for example resource balances, participant information and token status) use the separate login/JWT flow described in the documentation.

### Source-code corroboration — pinned governance repository

Repository: https://github.com/raylsnetwork/rayls-sovereign-pnh-governance/tree/2f2bf83ab08805e42c7d4f0f60cbb232572c6ac3  
Pinned commit: `2f2bf83ab08805e42c7d4f0f60cbb232572c6ac3` (2026-08-20).

Files:
- `cmd/api/app/app.go` — blob `79e2688c802c530cfc78eaeea0ad15d52907a483`
- `cmd/api/middleware/require_auth.go` — blob `274d26d06d9ca2249766b55e985b81bafe7b8e59`
- `cmd/api/adapters/handlers/transaction_handler.go` — blob `d25108d1d0a696ebe987b46a1ea46ea2721f1412`
- `cmd/api/adapters/handlers/participant_handler.go` — blob `3006c877add243d3a20c64a117d339af392b4b48`
- `cmd/api/adapters/handlers/token_handler.go` — blob `a48d03c01b440122ec1b8aba18a51c6a953f860a`
- `cmd/api/adapters/handlers/balance_handler.go` — blob `5c48aea6df6b84a2467ccae8847f8cc891425e1e`

In `app.go`, the audit route group and `/flagged` are registered without `RequireAuth`. The separate resource/balance/status routes pass `authMiddleware`. `RequireAuth` reads the `Authorization` cookie and validates its JWT. This source matches the documentation's division between unauthenticated audit routes and login-protected governance/balance routes.

**Security interpretation:** The application itself does not authenticate callers of the listed audit routes. The intended security boundary is network isolation or an external gateway. This is a meaningful operational dependency, but it is not proof of exposure in any customer deployment.

## 2. CTS gRPC mTLS and key-returning methods — current pinned relayer source

Repository: https://github.com/raylsnetwork/rayls-sovereign-relayer/tree/b01b427de4cfc2ac66e75eba0d5070b73a3b137c  
Pinned commit: `b01b427de4cfc2ac66e75eba0d5070b73a3b137c` (2026-10-15).

Files:
- `cts/grpc/server.go` — blob `65d9b890ac04f037b6ac7a34ec7caa13c6532ecc`
- `cts/grpc/keys_handler.go` — blob `0d8e284708237484364378a42634c783e7b5e222`
- `cts/proto/keys.proto` — blob `22aa1d2c50cbfa00dd1267333b9e45f0b0986225`
- `mtls/mtls.go` — blob `984f19d7d388f410bfb3c336f1e7e229d2fa9983`
- `cts/config/config.go` — blob `862ced175311a9777b061ca97e587746b773f363`

Direct source observations:
- CTS gRPC config requires CA, server certificate and key files.
- The TLS server requires and verifies client certificates and sets minimum TLS version to 1.3.
- Source package comments say peers trust the same CA.
- CTS `NewServer` creates the gRPC server with TLS credentials and registers EncryptService, KeysService and TxOps services.
- The inspected `NewServer` does not wire a unary/stream interceptor, peer-certificate-to-method authorization map, or other per-RPC identity authorization.
- `GetSignKeys` returns serialized private signing-key material for selected public/private relayer service types.
- `GetPaymentSpendKey` returns `SecretKey` bytes and public key bytes.
- The inspected handlers do not show method-specific authorization before calling the service layer.

### Narrow conclusion

CTS protects the gRPC transport with mTLS/TLS 1.3. In the inspected public server/handler path, there is no visible least-privilege mapping from a client certificate identity to the sensitive key-returning RPC methods.

This is a source-level access-control assurance question, not a confirmed exploitable vulnerability. Production certificate issuance, service identities, firewalls/network policy, sidecars, service mesh, API gateways, container/VM isolation or other external controls may further restrict reachability. None of those customer deployment controls has been inspected here.

The `CTS_API_KEY` and `CTS_SECRET` configuration variables must not be conflated with gRPC per-method authorization: the source search found them used in HTTP API client configuration/wrappers, not as a visible interceptor or authorization guard on the CTS gRPC KeysService.

## 3. Enygma trusted-setup ceremony — positive repository evidence and its boundary

### Current pinned repositories

- Proving API: https://github.com/raylsnetwork/rayls-sovereign-gnark-api/tree/be20e7fb1fcbafccbc5450d0b5900e27c2e53788
- Contracts: https://github.com/raylsnetwork/rayls-sovereign-contracts/tree/ed8863885c8ed5d5d317d47a34c063907192687a

Proving API main commit: `be20e7fb1fcbafccbc5450d0b5900e27c2e53788` (2026-10-15).  
Contracts main commit: `ed8863885c8ed5d5d317d47a34c063907192687a` (2026-10-15).

### Manifest and contributions

The proving API repository contains `ceremony/manifest.json` (blob `7480d14be0b8134949e454ae67aa2e721684f9f2`) recording:
- ceremony manifest version 2;
- epoch 2;
- curve BN254 and gnark v0.14.0;
- 18 Enygma/DvP circuits, with R1CS SHA-256 values;
- Phase 1 imported from Perpetual Powers of Tau file `ppot_0080_17.ptau`, with source and hashes recorded;
- two Phase 2 contributions:
  1. `pp-rayls`, contribution hash `b478885044bbde2e74d5612506960f67f52ac6aa6d03c142ea7442f8876d40f0`, drand quicknet round 33088141;
  2. `ar-lime`, contribution hash `799cd2f453601445b4799cfa2da9e6196c64840ba672e53ace181d7d6297f744`, drand quicknet round 33090682.
- release v2 associated with the second beacon and output hashes.

Signed attestations are present:
- `ceremony/attestations/0001-pp-rayls.md`, blob `bd5c15590229a3ccddd0758aa520f89ab4b5f1df`, dated 2026-10-15 11:53:53 UTC;
- `ceremony/attestations/0002-ar-lime.md`, blob `4f63c9d46830452ae3684b48d676d76326e77afb`, dated 2026-10-15 13:59:41 UTC.

The attestation files state that each contributor's randomness was generated in memory using `crypto/rand`, not written to disk, and discarded when the process exited. This is a declared procedure recorded in signed repository artefacts; it is not independently witnessed by this review.

The pinned Contracts repository commit message says Enygma verifier contracts were updated through trusted-setup ceremony releases, including epoch 2 v1/v2 with contributions 1-1 and 1-2 and Drand quicknet rounds 33088141 and 33090682. It also says proofs generated with previous proving keys will not verify against the new verifier release and that matching proving keys/verifiers must be deployed together.

### Important limitations and documentation inconsistency

- The ceremony manifest, signed attestations and verifier artifacts are evidence that a two-contributor Phase 2 process was recorded in the public repository.
- This review did **not** execute `./ceremony.sh verify`, independently replay the transcript, or run the ceremony verification suite.
- No deployed bank/Hub/Sovereign verifier addresses or bytecode were matched to the epoch 2 verifier release.
- A paragraph near the top of `docs/trusted-setup-ceremony.md` still says no production release has been made, although the same repository contains epoch 2 releases and its README describes those releases. This documentation line is stale/inconsistent with the manifest and commit history; it should not override the stronger manifest/attestation evidence.
- No conclusion is made that every Rayls production network currently runs the latest epoch 2 verifier set.

## 4. Enygma Institutional versus standard Private Network

The Enygma Institutional product page claims a production institutional product with a designated regulator holding read-only view access scoped to an account or time period, with per-transaction disclosure.

The standard Private Network documentation says the documented production release has a network-wide operator view key, no separate auditor key and no scoped view keys. It also describes scoped/configurable auditor access as a possible client-specific/custom development capability.

Keep these as separate models until a named customer deployment and its architecture/key configuration are identified. Do not generalize the Enygma Institutional scoped-key product claim to every standard Rayls Private Network.

## 5. Overall Rayls assurance status

**Documented/source-level:** standard operator-wide cross-chain audit visibility; unauthenticated audit API application routes; operator-network/gateway perimeter requirement; CTS mTLS/TLS 1.3 transport; key-returning CTS RPCs with no visible method-level client identity authorization in the inspected source; epoch 2 two-contributor trusted-setup artefacts.

**Still deployment-unknown:** production audit API ingress and gateway policy; CTS client certificate issuance and per-workload reachability; any external per-RPC authorization; KMS selection and IAM/workload identity; separation of governance listener from Hub validators; the exact Enygma Institutional scoped-regulator implementation in a named customer deployment; deployed verifier addresses and bytecode matched to epoch 2; actual regulator/auditor identities and key custody.

No live network, public RPC endpoint, customer Kubernetes/VM environment, production gateway, KMS policy, certificate inventory, key material or deployment-specific verifier contract was accessed.
