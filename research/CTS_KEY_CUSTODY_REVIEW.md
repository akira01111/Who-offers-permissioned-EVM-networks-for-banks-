# CTS key custody and governance-listener access boundary — initial review

**Review date:** 2026-12-17  
**Collection run:** `20261217T083745Z_cts_access_boundary`  
**Upstream commits:** governance `2f2bf83ab08805e42c7d4f0f60cbb232572c6ac3`; relayer/CTS `b01b427de4cfc2ac66e75eba0d5070b73a3b137c`.

## Executive result

The public source code supports three distinct conclusions:

1. **The governance listener is configured with the operator's PNH ML-KEM-768 view secret key.** Its decryptor uses that key to recover shared secrets with participants and decrypt participant view private-key material read from ParticipantStorage. The listener reconstructs participant ML-KEM decapsulation keys in its own process to support cross-network auditing.
2. **CTS encrypts stored participant view private keys using a configurable encryption backend.** AWS KMS and GCP KMS backends exist, but the code also permits a `plaintext` backend. The public source alone does not establish which backend a production deployment actually uses.
3. **CTS gRPC uses mutual TLS, but the inspected server does not wire a per-RPC authorization interceptor or map client certificate identities to individual RPC permissions.** The server verifies certificates against a configured CA. The same gRPC server registers key and encryption services. Further controls may exist outside the inspected code path, such as network ACLs, certificate issuance restrictions, or deployment-specific gateways; these have not been inspected.

These are source-level findings, not proof of production deployment configuration, process isolation, or exploitable exposure.

## 1. Evidence collection record

The collection ran in Codespaces under account `akira2240`, using read-only source snapshots from two pinned upstream repositories:

- 10 governance-listener files captured.
- 19 relayer/CTS files captured.
- 29 SHA-256 checksums generated.
- No RPC calls, tests, or deployment mutations (also recorded in the run manifest).
- The terminal output records `sha256sum -c SHA256SUMS` returning `OK` for all 29 source files. This is the operator-run validation captured in the log; it was not a runtime test.

### Durable archive status

The full run is now archived in the source-of-truth repository at:

`evidence/rayls/raw/20261217T083745Z_cts_access_boundary/`

The folder contains 36 files: 29 source snapshots, two derived static-search outputs, two upstream commit identifiers, the run manifest, SHA-256 list, and collection log. The files were synchronized from the secondary-account fork commit `1885e8f3ad6e1057e5ffe56bfde0f7ae8667fd2e` into the primary repository's `main` branch in commit `536a15bca313c967e7e4c877b10c06e84755f6eb`. A post-commit tree check confirmed all 36 expected paths, including all 29 source snapshots, are present on primary `main`.

The collection log is preserved unmodified. Its tail also contains subsequent shell-command echoes and terminal control sequences because the session's output redirection remained active after the collection finished. Treat it as an unfiltered console capture, not as a clean collection-only transcript. The pinned commit identifiers, source snapshots, manifest, and `SHA256SUMS` define the evidence set.

## 2. Operator key in governance listener

### Direct source observations

In `rayls-sovereign-pnh-governance/config/config.go`, the `PrivateHub` config struct includes `PNH_RAYLS_VIEW_SECRET_KEY`.

In `cmd/listener/adapters/crypto/decryptor.go`:
- `getOperatorDK()` passes `d.config.PrivateHub.RaylsViewSecretKey` to `cryptography.ImportDecapsulationKey`.
- The resulting ML-KEM-768 decapsulation key is cached in the decryptor.
- `GatherParticipantsData()` reads participant data and key-agreement ciphertexts from the ParticipantStorage contract.
- It decapsulates key agreements directed to the operator using the operator decapsulation key.
- `processAuditEntry()` uses the resulting shared secret with `DecryptAuditPrivateKey()` to decrypt a participant's `EncryptedRaylsViewPrivateKey`, then reconstructs that participant's ML-KEM-768 decapsulation key.
- The listener stores shared-secret and participant-key material in its in-memory data structures for later payload decryption.

### Narrow conclusion

The governance-listener process has direct access to the configured operator PNH view secret key and, during its audit-data processing, reconstructs participant view private-key material in process memory. This is the implementation path that gives the operator's governance service the cryptographic ability to inspect cross-chain payloads.

### What this does not prove

- It does not prove that Hub validator processes can access the operator key.
- It does not prove the governance listener is isolated from Hub validators at the host, VM, container, Kubernetes, IAM, or network layer.
- It does not establish who can read the `PNH_RAYLS_VIEW_SECRET_KEY` environment/configuration value in production.
- It does not establish HSM-backed custody or secret injection controls for the operator's PNH key.

## 3. CTS view-key storage and KMS boundary

### Direct source observations

In `cts/service/keys.go`, CTS generates view key pairs, calls the configured encryptor on the private-key bytes, and stores the encrypted key pair through the view-key repository.

In `cts/repo/rayls_view_keys.go`, the DB model stores `encrypted_secret_key` alongside the public key.

In `cts/config/config.go`, `CTS_ENCRYPTORSERVICE` accepts `plaintext`, `aws`, or `gcp`.

- AWS implementation calls the AWS KMS Encrypt/Decrypt APIs using a configured key identifier.
- GCP implementation calls Cloud KMS Encrypt/Decrypt APIs.
- The plaintext implementation returns input bytes unchanged; it is available as a code-supported backend.

The CTS service decrypts the stored view-key bytes inside its process when it needs the key. The source comment in `RecoverViewSalt` says the view secret key does not leave that process. That comment applies to the CTS `RecoverViewSalt` path; it must not be generalized to every use of participant view keys across the entire Rayls Private Network. The governance listener has the separate operator-key/audit-key reconstruction path described above.

### Narrow conclusion

The code provides KMS-backed encryption-at-rest options for CTS-managed view keys, and the plaintext backend exists in code. However, the official production installation guide distinguishes the local demonstration stack (where keys are unencrypted) from production requirements and says production key services must encrypt keys with KMS. Therefore, do not imply plaintext is an approved production configuration merely because the code supports it. Production assurance still requires the actual `CTS_ENCRYPTORSERVICE` value, KMS key policy, workload identity, and database access configuration.

## 4. CTS gRPC transport authentication and authorization

### Direct source observations

In `mtls/mtls.go`:
- Server TLS loads a certificate/key pair and a configured CA pool.
- It sets `ClientAuth: tls.RequireAndVerifyClientCert`.
- It sets minimum TLS version to TLS 1.3.
- Package comments state that all peers trust the same CA.

In `cts/grpc/server.go`:
- The server creates gRPC with `grpc.NewServer(grpc.Creds(credentials.NewTLS(tlsConf)))`.
- It registers both `EncryptService` and `KeysService`, plus the relevant TxOps services.
- The inspected `NewServer` does not add unary or stream interceptors.

No client certificate subject/SAN-to-method authorization mapping is visible in this server initialization path. This establishes transport-level certificate verification, not RPC-level least-privilege authorization. Current production installation docs separately say the governance API should be reachable only from the operator's own network; that recommendation is not evidence of per-RPC authorization on CTS.

### Sensitive methods in the same service

The inspected `cts/grpc/keys_handler.go` and `cts/proto/keys.proto` show:
- `GetSignKeys` returns serialized ECDSA key material for the requested relayer service type.
- `GetPaymentSpendKey` returns a response containing `secretKey` and `publicKey`.
- The handlers do not show a method-specific authorization check before invoking the service methods.

### Narrow conclusion

A valid client certificate trusted by the configured CA is required to establish the CTS gRPC connection. In the inspected source path, that certificate check is not followed by a visible identity-based allowlist or method-level permission check. Because sensitive key-returning methods share the service, production controls around certificate issuance, CA trust, network reachability, and service identity become material.

### What remains unknown

- Whether production deployments issue distinct client certificates and restrict their use by network policy.
- Whether separate CAs are used in practice despite the shared-CA design in the repository source.
- Whether an API gateway, service mesh, sidecar, firewall, or orchestration policy adds controls outside this repository code.
- Which specific relayer, governance, or operator workloads possess certificates accepted by CTS.
- Actual RPC authorization behavior in a running production deployment.

## 5. Governance API and Auditor Explorer application/perimeter boundary

The pinned PNH governance API router source was also inspected. In `cmd/api/app/app.go`, the `/audit` route group (transactions, participants, tokens, header proofs) and `/flagged` are registered without the JWT `RequireAuth` middleware. The same router applies `RequireAuth` to selected resource/balance/status endpoints. The official Interacting with Rayls documentation matches this split: audit routes require no application authentication, while selected governance/balance routes require login. The docs state audit responses include decrypted details such as addresses and amounts and instruct operators to keep the API on the operator network or place it behind an authentication gateway.

This confirms an **application-level** unauthenticated audit API in the reference source, but not public internet exposure. The intended control is the operator's network perimeter or an external gateway. No named production API ingress, firewall, gateway policy, user identity mapping, row-level filtering or audit log configuration was inspected.

### Auditor Explorer and operator perimeter

Current Private Network documentation states that there is no separate auditor key and no scoped view key in the standard production release. The operator's governance services decrypt all cross-chain traffic, and the Auditor Explorer reads those decrypted records from the governance API. The earlier Auditor Explorer documentation snapshot says it has no login or roles, while another older Auditor Explorer guide describes it as a private tool accessible only by a Private Network Auditor. Current architecture docs say the operator grants access to governance services/Explorer but that there is no separate auditor key or scoped cryptographic view in the standard production release. Therefore, do not generalise an older UI login statement to the current Explorer frontend. The pinned API router independently confirms no JWT middleware on the reference `/audit/*` and `/flagged` endpoints; the actual current UI login and gateway policy are unverified.

This is an important operational boundary, but it is not proof that a named deployment exposes the interface publicly. Obtain the actual network ACL, ingress/authentication policy, API gateway, operator access logs and regulator onboarding procedure. Also reconcile this standard design with the separate Enygma Institutional product page claim of scoped regulator view keys before describing scoped audit as generally available.

## 6. CTS API route and least-privilege deployment questions

| Boundary | Source-level result | Deployment evidence still needed |
|---|---|---|
| Governance audit API | `/audit/*` and `/flagged` have no JWT middleware in reference router and docs say no app auth; audit response includes decrypted addresses/amounts. | Private ingress, VPN/source allowlist, gateway authentication, rate limits, logging, user-to-transaction scope; no proof of public exposure. |
| CTS gRPC transport | mTLS TLS 1.3 client certificates are required. | Certificate inventory, issuer/CA separation, SAN identities, revocation and workload allowlist. |
| CTS key RPC methods | `GetSignKeys` and `GetPaymentSpendKey` return private key bytes; no method-level authorization is visible in the inspected handler/server. | Which service identities can reach CTS and invoke these RPCs; network policies/service mesh/gateway. |

## 7. Risk questions for deployment verification

| Question | Source-level answer | Deployment evidence still needed |
|---|---|---|
| Is CTS view-key encryption always KMS-backed? | Code supports plaintext, AWS and GCP, but production install guidance requires KMS; plaintext is part of the local development stack. | Actual production environment setting and KMS policy |
| Does governance listener receive operator view secret? | Yes, through `PNH_RAYLS_VIEW_SECRET_KEY` config. | Secret manager, environment injection, file/volume, IAM and access logs |
| Can governance listener reconstruct participant view private keys? | Yes, in the inspected audit path. | Runtime workload identity and memory/process boundary |
| Does CTS gRPC require client certificates? | Yes, TLS 1.3 mTLS in inspected server. | Production CA/certificate issuance and network policy |
| Is there method-level RPC authorization in the inspected CTS server? | No interceptor/peer-to-method ACL is wired in the inspected `NewServer`; handlers show no method-specific auth checks for the cited key methods. | Check gateways, service mesh, ACLs and production deployment configuration |
| Can Hub validators independently decrypt by consensus alone? | Not shown by these source paths. | Prove process isolation, secret distribution boundaries and workload access |

## 8. Findings registered

- `RAYLS-CODE-F007` — governance listener loads operator ML-KEM key and reconstructs participant view keys in process memory.
- `RAYLS-CODE-F008` — CTS view-key at-rest encryption backend is configurable; plaintext, AWS KMS and GCP KMS modes exist.
- `RAYLS-CODE-F009` — CTS gRPC enforces mTLS/TLS 1.3 but the inspected server does not wire per-RPC client identity authorization.
- `RAYLS-CODE-F010` — CTS KeysService includes RPCs returning signing key material and payment-spend secret key bytes; authorization boundary needs deployment review.

## 9. Next verification step

Do not run a live attack or request secret values. Collect only non-secret deployment metadata from the authorized test environment:
- names of the service workloads and their namespaces;
- whether CTS, governance listener and Hub validators run in separate pods/VMs;
- environment variable **names only**, never values;
- KMS backend type and key-policy principal names/roles, with identifiers redacted as needed;
- client certificate subject/SAN and CA separation metadata, without private keys;
- network policies/firewall rules showing which workloads can reach CTS gRPC;
- whether a service mesh or API gateway enforces RPC-level authorization;
- how the governance API audit routes and Auditor Explorer are protected: reference `/audit/*` and `/flagged` routes have no app-level JWT auth; current docs describe gateway/network protection, while older Explorer guides describe an Auditor-only UI. Establish the current deployment's user login, SSO, network/gateway policy, and whether any cryptographic scoping is applied;
- whether a named deployment implements the separately marketed Enygma Institutional scoped regulator key model or the standard network-wide operator view;
- a reproducible verification result for the current Enygma epoch 2 ceremony and a matching deployed verifier/source release ID. The public repository records two contributions and verifier releases, but this review did not execute ceremony verification or match deployed bytecode.

Do not print `PNH_RAYLS_VIEW_SECRET_KEY`, `CTS_TLS_KEY_FILE` contents, KMS credentials, client private keys, database passwords, or any bearer token into terminal output or this repository.


## 10. Enygma epoch 2 verification update

See `evidence/rayls/raw/20261217T-epoch2-ceremony-verification/source-extracts.md`. Six SSHSIG commits were independently verified against the repository's custom allowlist. All 36 Phase 2 LFS pointer OIDs, four Phase 1 SRS pointer OIDs and 54 release raw-verifier/key pointer OIDs match the manifest. These are repository-integrity and provenance checks only. Full transcript replay, Drand BLS signature verification and production verifier bytecode matching remain open.


## 11. Enygma Institutional product/source mapping

The public Enygma repository review is recorded at `evidence/rayls/raw/20261217T-enygma-audit-implementation-review/source-extracts.md`.

Important variant boundary:
- account-based `enygma_payments` (Institutional Payments): public implementation-status notice says audit design is not implemented and its written design cannot provide scoped/revocable auditing as written;
- UTXO `enygma_retail_payments`: includes per-user full view-key escrow but is expressly demo-only; Single Transaction and Long-Term Auditing protocol sections remain TBD.

Do not cite the Retail escrow as proof of Enygma Institutional production capability. Product page RAYLS-029 remains an official claim not mapped to a public source implementation or named production deployment.


## 12. Enygma Institutional pairwise-disclosure browser demo

The separate no-network browser demo models a pairwise channel-key handoff from a bank to a Regulator. Its test checks channel ID derivation, mismatch rejection and that a bank self-opening is not equivalent to a Regulator audit. The demo README records major cryptographic substitutions. See `evidence/rayls/raw/20261217T-enygma-institutional-demo-review/source-extracts.md`.

This explains a conceptual route for selective regulator visibility but is not evidence of a live Enygma Institutional deployment or account/time/transaction-scoped regulator key. Keep it separate from the account-based package's explicit design-only audit status and the Retail UTXO demo escrow path.
