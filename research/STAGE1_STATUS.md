# Stage 1 status — initial source screening

**As of:** 2026-12-17

## Completed
- Completed CTS key-custody source collection in a secondary Codespace (account `akira2240`): 10 governance-listener files + 19 CTS/relayer files, pinned to exact upstream commits; 29 SHA-256 values recorded.
- Static review of governance listener operator-key handling, CTS view-key storage backends, CTS gRPC mTLS configuration, and key-returning RPC methods recorded in `research/CTS_KEY_CUSTODY_REVIEW.md`.
- The 29 CTS/governance raw source snapshots and supporting run artifacts are now archived in `evidence/rayls/raw/20261217T083745Z_cts_access_boundary/` (36 files total), synchronized to primary `main` in commit `536a15bca313c967e7e4c877b10c06e84755f6eb`; post-commit tree verification confirmed all expected paths are present.
- Confirmed quest question and fixed initial shortlist: Rayls, Kaleido, AvaCloud.
- Reviewed and reconciled current official product/technical documentation for all three providers, including Rayls operator/auditor access, production KMS guidance, Paladin/Pente privacy and AvaCloud portal/validator roles.
- Reviewed Bank Indonesia's December 2024 Project Garuda PoC report and visually inspected relevant PDF pages.
- Reviewed a bank executive interview clarifying the reported Oumla Islamic repo exercise status.
- Preserved 16 Rayls Solidity, TypeScript, and test source files at pinned upstream commit `ed8863885c8ed5d5d317d47a34c063907192687a`.
- Completed initial read-only static inspection of AccessManager, ParticipantStorage, AuditManager, Hub deployment, and role-audit source paths.
- Recorded initial source classifications and findings for Rayls, Kaleido, and AvaCloud.
- Completed Paladin domain oversight review: Noto notary full visibility, Pente group-member visibility and all-member endorsement in pinned implementation, standard Zeto ZK without trusted co-signer, and a specific Zeto non-repudiation variant with owner-set arbiter key.
- Completed initial cross-provider governance/access-control matrix covering consortium membership, portal identity, validator control, transaction authorization, transaction privacy and auditor/regulator access.
- Added Kaleido EVM Gateway, consortium governance and Paladin domain-specific oversight review: Noto full-visibility notary, Pente member visibility/100% endorsement in pinned code, and a specific Zeto non-repudiation variant with owner-set arbiter key.
- Added AvaCloud portal/Validator Manager governance review and independent ICMA confirmation that the August 2025 Oumla repo activity was a POC using simulated cash and collateral legs.
- Updated source register, provider register, findings register, comparison matrix, open questions, provider governance review, CTS review, manifests and collection logs.

## Key source-grounded distinctions
- Rayls docs say every chain (Hub and each Sovereign) has its own independent `RaylsAccessManagerV1`; a Hub role does not confer rights on a Sovereign chain.
- Current Rayls docs say Sovereign runs Axyl/Reth while the Private Network Hub remains Besu/PoA.
- The documented Private Network operator runs the Hub and governance services, receives Hub ADMIN in the reference deployment, and registers its own participant entry as Auditor (chain ID 999) with an operator view public key.
- The Hub business role NETWORK_AUDITOR and Sovereign business role AUDITOR are registered in the reference scripts but have no function selectors mapped in those scripts; viewing cross-chain data is provided by the operator's governance services and Auditor Explorer.
- Private Network docs describe operator visibility into cross-chain messages and Enygma transfers. Same-chain activity stays inside each institution's Sovereign chain.
- Enygma Public is a testnet pilot; it must not be conflated with the permissioned Private Network or the separately described Enygma Institutional product.
- Rayls source code at the pinned commit represents selector-aware access control with global and contract-scoped roles. Its role-audit tooling defines distinct PNH/PN/PC audit paths and CTS-based relayer checks. ParticipantCore message validation checks registered/ACTIVE status, not the participant registry role field.
- These are source-level findings only; no live addresses, deployed bytecode, or role configuration were inspected.
- Kaleido's institutional evidence in Project Garuda is a PoC.
- Oumla's August 2025 nine-repo/SAR110m exercise is independently catalogued by ICMA as a POC using simulated cash and sukuk legs. Oumla's September 9, 2026 blog says the same exercise 'settled' but does not confirm completion of the separate structured pilot that SAB's CIO said was being progressed in June. Structured-pilot completion remains unknown.

## Not yet completed
- No SHA-256 hashes for the earlier 16 AccessManager source snapshots. The latest 29 CTS/governance snapshots have a terminal-generated checksum list recorded.
- No Foundry/Hardhat tests, deployment scripts, or role-audit tasks executed.
- No live RPC/testnet transaction or deployed contract/bytecode verification. Rayls docs say public local CLI endpoints are localhost-only demo; no generic production Private Network installation package/endpoints are publicly provided. Public chain ID 72957 Explorer/RPC is a different product and must not be treated as private-bank deployment evidence.
- No production CTS_ENCRYPTORSERVICE value, KMS IAM policy, certificate inventory, network policy, workload isolation, governance API perimeter or Auditor Explorer exposure configuration inspected.
- The reference governance API router and current docs confirm `/audit/*` and `/flagged` have no application JWT auth; docs instruct operators to restrict the API to the operator network or external auth gateway. Actual named-deployment ingress/gateway controls remain unknown.
- CTS gRPC source confirms TLS1.3 mTLS but no visible per-RPC identity mapping in NewServer; `GetSignKeys` and `GetPaymentSpendKey` return key material. Production certificate-to-workload policy and network/service-mesh ACL remain unknown.
- Current Rayls architecture/design docs say the standard production model has a network-wide operator view and no separate/scoped auditor key, though client-specific custom auditor access may be developed. Older Auditor Explorer docs describe an Auditor-only private UI and privacy customization. Treat the UI/user role separately from cryptographic key scope; current deployed UI login/authentication remains unknown. The public Enygma repository further says account-based enygma_payments auditing is design-only/not implemented; Retail UTXO audit escrow is a separate demo-only variant.
- Núclea attribution is now strongly supported: its Aug 5, 2024 launch article calls Núclea Chain a private blockchain for regulated finance; its Oct 16, 2024 article names Rayls/Parfin as a crucial infrastructure partner; a named Núclea Head of Technology Digital Assets says Rayls provides the EVM infrastructure and blockchain components currently used. Its sustainability report records receivables tokenisation with AmFi. Exact Rayls product/version, whether the full standard Hub/Sovereign topology is used, live chain state and volumes remain unverified.
- Kaleido's current BI industry-sandbox statement (a dozen banks) remains vendor-only; BI's official page confirms the 2024 PoC and explicitly says the tested technologies do not commit BI to reuse them later.
- Oumla September 9, 2026 blogs are now recorded: one retells the August 2025 repo POC as 'settled', but ICMA says cash and sukuk legs were simulated; the other claims Oumla's general stack is EVM-compatible and institution-held hardware-backed key controls, while multisig is still in build. Generic Encrypted ERC source confirms one designated auditor per token contract, but Oumla's actual assignments/keys, exact L1 VM, validator control and structured-pilot completion remain unknown.
- Pinned Encrypted ERC source review found a repository-level verifier assurance issue: commit dated 2026-08-31 records five production verifier keys stale against updated circuits, a one-contribution re-setup explicitly said not sufficient for trusted production, and the CI guard was reverted. No evidence ties this repository state to Oumla's deployed contracts.
- Rayls public gnark API epoch 2 manifest records 18 circuits and two Phase 2 contributions. Further verification: six SSHSIG commits valid against the custom `allowed_signers` keys; all 36 Phase 2 pointer OIDs, 4/4 Phase 1 SRS pointer OIDs and 54/54 raw-verifier/key release pointer OIDs match manifest hashes. The PR introducing ceremony says epoch 1 had only one contributor and was trusted only if Rayls was trusted until independent contributors joined. Epoch 2 adds a second registered contributor. `./ceremony.sh verify`, raw LFS byte downloads, direct Drand BLS verification and deployed verifier address/bytecode matching were not completed. A top paragraph in `docs/trusted-setup-ceremony.md` still says no production release exists, inconsistent with manifest/release records.
- No original Bank Indonesia PDF binary archived in this repository.
- No full HTML/page capture for provider documentation.
- No final adjudication or article draft.

## Next actions
1. **Rayls deployment evidence:** determine whether documented public Hub/Sovereign addresses or endpoints can be tied to the pinned contracts/client versions; if not, keep conclusions at documentation/source level.
2. **Rayls operations:** seek non-secret production metadata for CTS KMS backend, workload identity, governance API/Explorer ingress authentication, network ACLs, CA/certificate issuance, per-RPC/service identity access and process isolation. Never request key values or credentials.
3. **Rayls auditor model:** identify the deployment/product scope and actual code release behind Enygma Institutional's scoped-regulator claim; reconcile the account-based public enygma_payments audit implementation gap; distinguish Auditor Explorer user/login permissions from cryptographic view-key scope; obtain named-deployment API gateway evidence for unauthenticated `/audit/*` routes.
4. **Kaleido institutional proof:** seek Bank Indonesia confirmation of the current industry sandbox and the platform/technology used; do not assume the 2024 PoC stack was reused.
5. **Paladin deployment proof:** identify the selected Paladin domain in a named bank use case and its live notary, Pente group membership/endorsement policy, or Zeto arbiter variant/key custody.
6. **AvaCloud/Oumla deployment proof:** establish Oumla L1 VM, L1 Operator/Validator Manager ownership, deployed Encrypted ERC/verifier addresses and versions, per-token auditor assignment/key custody, trusted-setup provenance, and structured-pilot status.
7. **Evidence/publication readiness:** run full Enygma epoch 2 transcript verification in a compatible environment, verify the exact Drand BLS rounds and obtain deployment release/bytecode matching; identify an authorized source for a named private-network deployment (the public docs do not expose generic production RPC endpoints); archive the original Bank Indonesia report binary and remaining source captures where accessible; then run final adjudication, close or explicitly retain blockers, and draft the article only from supported claims.

## Additional Kaleido evidence review — 18 Dec 2026

- Added BI Project Garuda PoC findings KAL-F016–KAL-F019 covering node/account permissioning, Private Data Manager/mTLS and the event-subscription privacy limitation, QBFT trusted-validator threshold, and BI-authorized bootnode/genesis onboarding.
- Added Kaleido BAF product capability finding KAL-F020 and plan-level consortium governance eligibility finding KAL-F023.
- Reviewed the current Kaleido pricing matrix and recorded plan gates: Decentralized Consortium Networks are listed for Business/Enterprise; organization governance policies and validator customization are listed for Enterprise only.
- Added historical Tether design findings KAL-F021/KAL-F022 separating the read-only Monitor Node/Notary state-integrity model from Sentry policy enforcement. These are historical design claims, not current bank deployment evidence or transaction-level auditor decryption.
- Clarified KAL-F007 and KAL-F009 and updated the governance review, comparison matrix and open deployment questions.
- Canonical source review note: `evidence/kaleido/derived/20261218T-canonical-source-review/source-review.md`.
- Evidence boundary: original BI PDF and secondary-Codespace HTML captures have not yet been mirrored as raw binary artifacts into this canonical repository. New source records are marked SCREENED, not CAPTURED. No named bank's BAF configuration, purchased plan, current Tether deployment or transaction-level auditor key was inspected.

## Additional-network screening — 18 Dec 2026

- Screened official and institutional sources for SWIAT/RL1, Swift Shared Ledger, Fnality, Partior and Kinexys; source records added as `SCREENED`, not `CAPTURED`.
- Added SWIAT/RL1 and Swift as secondary permissioned EVM network/operator comparators. SWIAT is recorded separately as a software/technology provider; RL1 as the member-owned cooperative network operator.
- Fnality is retained as a regulated wholesale DLT/FMI comparator. Its Besu statement is historical (2021); current EVM/client status remains UNKNOWN despite current regulatory/operational evidence for Sterling FnPS.
- Partior's Quorum evidence is limited to the 2022 Project Dunbar prototype; later payment activity does not disclose the current production client.
- Kinexys Quorum evidence is limited to J.P. Morgan's 2024 whitepaper snapshot; the whitepaper described a single-bank-controlled node model and a future direction for client-hosted nodes.
- Added Besu maintainer context: Tessera privacy and smart-contract-based permissioning have been removed from current Besu; local permissioning and permissioning plugins remain. Do not state that Besu has no permissioning at all.
- Main three-provider comparison matrix was intentionally left unchanged. The additional network/operator assessment is kept in `evidence/derived/20261218T-additional-networks-review/review.md` to prevent category mixing.
- Remaining blockers: current RL1/SWIAT client and validator configuration; Swift admission/validator/privacy architecture; current Fnality/Partior/Kinexys execution clients and node roles; deployment-specific auditor and transaction-privacy evidence.
- No PR, merge or main-branch update was performed.

## Medium companion materials and follow-up source recheck — 18 Dec 2026

- Added current Rayls topology finding `RAYLS-F022`: three permission models (private Sovereign, permissioned Private Network, permissionless Public Chain), with Reth/Axyl on Sovereign and Besu PoA Hub in the documented reference architecture.
- Added `RAYLS-063` for the current Rayls Private Networks component/role documentation.
- Qualified existing source `RL1-002`: RL1's current page lists 11 members and eight validators, but says the validators remain on SWIAT Network and migration to RL1 Network is intended; SWIAT GmbH is listed as technical operator and NatWest as joining soon.
- Added `RL1-F002` for the member/validator/operator distinction and migration status. The provider register was also updated with this qualification.
- Existing Núclea, Kaleido/BI, Oumla/EncryptedERC, Swift, Fnality, Partior and Kinexys findings were retained; duplicate findings were not created.
- Created `publication/MEDIUM_COMPARISON_TABLE.md` as a separate comparison-table companion for the Medium article.
- Created `publication/REPOSITORY_EVIDENCE_MAP.md` to link article sections to exact finding IDs, source records and derived/code review materials.
- The article draft remains in the conversation and was not committed. Existing `ARTICLE_OUTLINE.md` and `SELF_CHECK.md` were retained.
- Original sources marked SCREENED remain screened unless raw HTML/PDF binaries have separately been archived and checksummed.

## Medium companion tables split — 18 Dec 2026

- Split the former combined comparison document into three independent files:
  - `publication/TABLE_1_PRIMARY_INFRASTRUCTURE_PROVIDERS.md`
  - `publication/TABLE_2_INSTITUTIONAL_NETWORKS_AND_OPERATORS.md`
  - `publication/TABLE_3_EVIDENCE_STATUS_KEY.md`
- Converted `publication/MEDIUM_COMPARISON_TABLE.md` into an index linking to the three files; it no longer contains the merged tables.
- Updated `publication/REPOSITORY_EVIDENCE_MAP.md` and README links.
- The article draft remains in the conversation only; no article draft was added to GitHub.

