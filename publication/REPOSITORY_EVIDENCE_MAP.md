# Repository Evidence Map for the Medium Article

**Canonical repository:** `akira01111/Who-offers-permissioned-EVM-networks-for-banks-`  
**Research question:** *Who offers permissioned EVM networks for banks?*  
**Research cut-off:** 18 December 2026

This file maps article topics to public research artifacts. The three companion tables are standalone files and must remain separate. The full Medium article draft is intentionally kept outside this repository.

## Suggested links by article section

| Article discussion | Repository material to cite | What the material supports |
|---|---|---|
| Provider categories and shortlist | [Provider Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/PROVIDER_REGISTER.csv) and [Table 1](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/publication/TABLE_1_PRIMARY_INFRASTRUCTURE_PROVIDERS.md) | Distinguishes infrastructure providers, technology providers, network operators and bank-operated platforms. |
| Rayls architecture | [RAYLS-F022](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L79), [RAYLS-024/RAYLS-063 source records](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/sources/SOURCE_REGISTER.csv) | Three EVM environments; Axyl/Reth Sovereign versus Besu Hub; institution/operator responsibility split. |
| Rayls permissioning | [Pinned RaylsAccessManager source commit](https://github.com/raylsnetwork/rayls-sovereign-contracts/tree/ed8863885c8ed5d5d317d47a34c063907192687a) and [source record RAYLS-012](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/sources/SOURCE_REGISTER.csv) | Contract-level function-selector roles. Source implementation does not prove live customer role assignments. |
| Rayls privacy and oversight | [RAYLS-F012](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L44), [RAYLS-F020](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L61), [Enygma source review](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/evidence/rayls/raw/20261217T-enygma-audit-implementation-review/source-extracts.md) | Standard Private Network operator-wide cross-chain view, absence of standard scoped view keys, and separate demo/testnet/product evidence. |
| Núclea attribution | [RAYLS-F013](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L45) and [Núclea source review](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/evidence/rayls/raw/20261217T-nuclea-chain-attribution-review/source-extracts.md) | Named executive statement hosted by Rayls and unresolved deployment mapping/on-chain corroboration. |
| Kaleido and Bank Indonesia | [KAL-F016–F023](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L63) and [Kaleido canonical source review](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/evidence/kaleido/derived/20261218T-canonical-source-review/source-review.md) | BI Besu PoC, QBFT, permissioning, PDM/mTLS, event-subscription privacy limitation, BAF, pricing and historical Tether distinctions. |
| AvaCloud / Oumla | [Oumla case study](https://www.avacloud.io/ja/case-studies/oumla), [ICMA DLT and repo report](https://www.icmagroup.org/assets/documents/Regulatory/Repo/ICMA-report-DLT-and-repo-part-I-June-2026-040626.pdf), [Encrypted ERC documentation](https://docs.avacloud.io/encrypted-erc/getting-started/what-is-encrypted-erc), and [pinned Encrypted ERC source commit](https://github.com/ava-labs/EncryptedERC/tree/8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1) | Oumla POC classification and simulated cash/collateral legs; generic EncryptedERC contract-level auditor behavior; deployment-specific unknowns. |
| SWIAT and RL1 | [SWIAT-F001](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L71), [RL1-F001](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L72), [RL1-F002](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L80) | ECB-reported Besu/EVM evidence, cooperative network role and the current validators-on-SWIAT / RL1-migration-intended qualification. |
| Swift Shared Ledger | [SWIFT-F001](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L73) | Besu/EVM MVP, Swift as operator, 28 September 2026 reported early-adopter use, and settlement boundary. |
| Fnality, Partior and Kinexys | [Fnality FNL-F001/F002](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L74), [Partior PARTIOR-F001/F002](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L76), [Kinexys KIN-F001](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv#L78) | Regulated/system status and live transaction milestones separated from historical EVM architecture and current-client unknowns. |
| Cross-provider comparison | [Public Comparison Matrix](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/analysis/COMPARISON_MATRIX.csv) and [Table 3](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/publication/TABLE_3_EVIDENCE_STATUS_KEY.md) | Evidence classification vocabulary and separate deployment-context labels. |

## Canonical registers and companion tables

- [Provider Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/PROVIDER_REGISTER.csv)
- [Findings Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv)
- [Source Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/sources/SOURCE_REGISTER.csv)
- [Public Comparison Matrix](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/analysis/COMPARISON_MATRIX.csv)
- [Open Questions](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/analysis/OPEN_QUESTIONS.md)
- [Table 1 — Third-Party Infrastructure Providers](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/publication/TABLE_1_PRIMARY_INFRASTRUCTURE_PROVIDERS.md)
- [Table 2 — Institutional Networks and Operators](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/publication/TABLE_2_INSTITUTIONAL_NETWORKS_AND_OPERATORS.md)
- [Table 3 — Evidence Status and Claim Classification Key](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/publication/TABLE_3_EVIDENCE_STATUS_KEY.md)

## Citation discipline

- Link to a **Findings Register** item for a synthesized claim and its limitation.
- Link to a **Source Register** record when the reader needs source URL, publisher and evidence classification.
- Link to a provider’s derived/raw review when discussing inspected code, PDF passages or implementation details.
- Link to the **Public Comparison Matrix** for cross-provider comparisons.
- Do not cite a `SCREENED` source as though its raw PDF/HTML binary is necessarily archived.
- The complete article draft remains outside the repository. These files are supporting evidence, not the article itself.
- Security-sensitive operational observations are not included in the public matrix or companion tables. Keep any separately held moderator-review material in a controlled, non-public location.

## Scope and exclusions

The comparison is about permissioned EVM infrastructure and closely relevant institutional EVM networks. It does not rank providers, offer investment advice, or treat a proof of concept as production. It does not infer legal settlement finality from an on-chain event. A “private L1” or “permissioned network” is not automatically confidential at the transaction-payload level.