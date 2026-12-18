# Additional institutional EVM networks — evidence review

**Review date:** 2026-12-18  
**Branch:** `research/kaleido-evidence-integration-2026-12-18`  
**Scope:** Additional networks and operators outside the primary provider comparison (Rayls, Kaleido, AvaCloud).

## Executive adjudication

This review keeps three categories separate:

1. **Infrastructure/software provider:** supplies technology that a financial institution or consortium can use to deploy or operate a network.
2. **Network owner/operator:** owns or operates a shared permissioned network for participating institutions.
3. **Bank-operated platform or regulated FMI:** provides a bank's own platform or a regulated settlement service, rather than selling a general-purpose permissioned EVM network to other banks.

### Result

| Entity | EVM evidence | Network / institutional status | Correct category | Article treatment |
|---|---|---|---|---|
| **SWIAT** | Hyperledger Besu / EVM-compatible SWIAT Blockchain documented by SWIAT and the ECB; PoA reported in the ECB annex. | SWIAT software was used in ECB exploratory-work cases; RL1 says it is based on SWIAT's production-grade DLT network. | Financial-sector DLT software/network technology provider. | Include as a technology provider behind the RL1 case study, but distinguish SWIAT from RL1's owner/operator role. |
| **RL1** | The underlying SWIAT network is documented as Besu/EVM. RL1 says its network is based on that production-grade SWIAT network. Exact RL1 production client/version has not been independently checked. | RL1 was established as a European Cooperative Society on 28 July 2026 with ten founding financial institutions. Its own launch release says the underlying SWIAT network had been in production for three years and had processed more than 50 transactions worth more than EUR 700m. Those operating figures are RL1's published claims. | Member-owned, permissioned network operator / shared financial-market utility. | Strong secondary comparator. Do not call RL1 a SaaS/PaaS vendor or state that the current RL1 release is independently verified as Besu. |
| **Swift Shared Ledger** | Swift's 30 March 2026 MVP update explicitly says EVM-compatible architecture based on Hyperledger Besu. | Swift says the ledger is live; on 28 September 2026 it said most of the 17 first-mover banks had used it for 24/7 payments across five currencies. Swift operates the ledger. | Shared ledger operator for participating banks. | Strong secondary comparator. It is an orchestration/commitment layer; final settlement remains under bank control on existing rails, not automatically settled by the ledger itself. |
| **Fnality** | Fnality's 2 March 2021 technical post says its partner Adhara used Hyperledger Besu. The current Fnality/BoE sources reviewed do not confirm that the currently operating Sterling FnPS still runs Besu or any EVM client. | The Bank of England's 2025–26 FMI annual report says £FnPS began operating under limits in December 2024; the Bank's designated-systems information lists Sterling Fnality Payment System. | Regulated wholesale payment-system operator / FMI. | Mention as a relevant regulated DLT settlement comparator, not as a currently verified permissioned EVM network. Current EVM stack remains UNKNOWN. |
| **Partior** | BIS verifies Quorum/EVM in the 2022 Project Dunbar prototype. No public source reviewed here identifies the production platform's current execution client in 2026. | Deutsche Bank announced its first euro cross-border payment over Partior with DBS on 25 September 2025. | Bank-consortium payments network/operator. | Mention as a live institutional network with historical EVM lineage; current EVM status remains UNKNOWN. |
| **Kinexys Digital Payments** | J.P. Morgan's 2024 whitepaper says its blockchain components were built on Quorum, an EVM-compatible platform. | The same whitepaper says the platform was then deployed as a single-bank system, with all blockchain nodes controlled and hosted by J.P. Morgan; external node hosting was a future design direction. | Bank-operated deposit/payment platform. | Do not present as a third-party infrastructure vendor or multi-bank validator consortium. Treat Quorum as a 2024 architecture snapshot, not a verified 2026 deployment fact. |


### Finding-register cross-references

| Entity | Finding IDs |
|---|---|
| SWIAT | `SWIAT-F001` |
| RL1 | `RL1-F001` |
| Swift Shared Ledger | `SWIFT-F001` |
| Fnality | `FNL-F001`, `FNL-F002` |
| Partior | `PARTIOR-F001`, `PARTIOR-F002` |
| Kinexys | `KIN-F001` |

## Source-by-source review

### SWIAT and RL1

- The ECB's *Eurosystem exploratory work on new technologies for wholesale central bank money settlement — Annex II* describes the SWIAT Blockchain as an EVM-compatible, private permissioned blockchain based on Hyperledger Besu and supporting Ethereum smart contracts. It reports PoA consensus and describes SWIAT as the DLT software solution used by DekaBank in the relevant use case. The ECB annex attributes the technology description to market stakeholders; it is independent institutional reporting, not an independent source-code audit. [SWIAT-002]
- SWIAT's own technology page identifies Hyperledger Besu as the foundation of its enterprise DLT offering. [SWIAT-001]
- RL1's 28 July 2026 launch release says the RL1 cooperative network is based on SWIAT's production-grade DLT network, now owned by the cooperative. It identifies ten founding financial institutions and states that the underlying network had been in production for three years, with more than 50 transactions and more than EUR 700m in aggregate volume. Attribute those volume and production-duration statements to RL1; they are not independently audited in this review. [RL1-001]
- RL1's current public website distinguishes **members** from **validators**: it lists 11 members and eight validators, with NatWest marked as joining soon. Do not treat member count as validator count or infer that every cooperative member runs a validator. [RL1-002]

**Adjudication:** RL1 is a strong example of a member-owned permissioned financial-market network with inherited EVM/Besu evidence from SWIAT. The exact RL1 production client version, deployment configuration and validator control map remain open.

### Swift Shared Ledger

- Swift's 30 March 2026 update says the MVP is built on an EVM-compatible architecture based on Hyperledger Besu and that Swift will operate the ledger. It also says banks retain authority over their keys, assets, funding and settlement through existing mechanisms. [SWIFT-001]
- Swift's 9 July 2026 announcement said 17 banks from six continents were preparing to pilot live transactions. This is the initial first-mover cohort, not evidence that 17 banks independently operate validator nodes. [SWIFT-002]
- Swift's 28 September 2026 update says most of those 17 first-mover banks had used the ledger for 24/7 real-time payments in five currencies (EUR, GBP, HKD, SGD and USD). This supports an early-adopter live-use status by that date. [SWIFT-003]
- Swift's current ledger overview describes it as a shared record/orchestration layer and says settlement remains under banks' control on existing payment rails. [SWIFT-004]

**Adjudication:** Swift is now more than a design-stage concept: Swift reports live use by early adopters. However, the sources reviewed do not disclose the detailed admission policy, validator topology, node operator allocation, transaction privacy model, or a ledger-native final cash-settlement mechanism. Do not confuse the wider Swift framework's 40+ supporting institutions with the original 17 first-mover ledger cohort.

### Fnality

- Fnality's 2 March 2021 post says it adhered to EEA specifications with its partner Adhara, utilising Hyperledger Besu. This is evidence of the historical architecture statement only. [FNL-001]
- The Bank of England's 25 June 2026 FMI annual report says the DLT-based Sterling Fnality Payment System began operating under limits in December 2024. [FNL-002]
- The Bank of England's designated-systems page lists Sterling Fnality Payment System as a system designated under the Settlement Finality Regulations. [FNL-003]
- Fnality's 28 July 2025 release documents BNP Paribas becoming a participant and an on-chain interest-rate-swap payment with Lloyds. [FNL-004]

**Adjudication:** Fnality is a significant live, regulated wholesale-settlement FMI. Do not state that today's Sterling FnPS is a Besu/EVM network unless a current technical source confirms the client and version. Its role is an operator of settlement infrastructure, not a general software vendor for banks.

### Partior

- BIS Project Dunbar states that the Partior workstream developed a prototype using Quorum; the report is dated 22 March 2022. [PARTIOR-001]
- Partior's 25 September 2025 announcement says Deutsche Bank completed its first euro-denominated cross-border payment via the Partior blockchain platform together with DBS. [PARTIOR-002]

**Adjudication:** Partior has evidence of historical Quorum/EVM use in a prototype and later operational payment activity. The two facts do not establish that the 2025/2026 production platform still uses Quorum, Besu or another EVM client. Current production execution client, consensus and bank node responsibilities remain UNKNOWN.

### Kinexys Digital Payments

- J.P. Morgan's 2024 whitepaper describes Kinexys Digital Payments as built on Quorum, an EVM-compatible platform. It says that, at the time of writing, all blockchain nodes were controlled by J.P. Morgan and hosted inside its environment. The possibility of clients hosting nodes was described as a future direction. [KIN-001]

**Adjudication:** This is a bank-operated platform rather than evidence that J.P. Morgan sells a permissioned EVM network stack to other banks. The whitepaper is a 2024 snapshot; the current 2026 execution client and topology have not been independently reconfirmed.

## Besu-version caveat

The Besu maintainers' 4 February 2026 update says Tessera privacy (including EEA/PRIV RPC methods) and smart-contract-based permissioning removal were complete. It also explicitly says local permissioning and the permissioning plugin remain available. [BESU-001]

Therefore:
- Do not say that Besu has no permissioning at all.
- Do not assume older Tessera-based privacy configurations remain available in current Besu releases.
- Separate network/node permissioning, application/RPC authorization, transaction privacy, and regulator/auditor disclosure.
- Require a named deployment's client version and configuration before assigning it a particular privacy or permissioning capability.

## Publication-safe framing

**Primary infrastructure-provider comparison remains:** Rayls, Kaleido and AvaCloud.

**Additional network/operator comparison:** SWIAT/RL1 and Swift.

**Related regulated or bank-operated comparators, but not confirmed current third-party EVM network vendors:** Fnality, Partior and Kinexys.

Do not write that all eight entities “offer the same thing.” The business roles and EVM evidence are materially different. A defensible opening can say that several companies provide permissioned EVM infrastructure, while banks and financial-market utilities also operate their own EVM-based or historically EVM-based networks. The article should then name each entity under the correct role.

## Evidence and archive limitations

- New source-register entries are **SCREENED**, not **CAPTURED**. Their source URLs and reviewed claims are indexed, but HTML/PDF binaries have not been archived in the canonical repository by this change.
- The ECB PDF text was reviewed at the SWIAT use-case entries (printed pages 66–68). A page-image screenshot attempt was unsuccessful in this session; no claim is made that the PDF's page image was visually inspected here.
- No production node, validator, RPC endpoint, deployed bytecode, client version or permissioning configuration was accessed for RL1, Swift, Fnality, Partior or Kinexys.
- This review does not establish private transaction confidentiality, regulator key custody, auditor scope, or legal settlement finality for every network. Those dimensions remain deployment- and product-specific.

## Source index

| Source ID | Publisher | Publication date | Source |
|---|---|---|---|
| SWIAT-001 | SWIAT | Not stated | https://www.swiat.io/technology/ |
| SWIAT-002 | European Central Bank | 2025-06 | https://www.ecb.europa.eu/pub/pdf/other/ecb.exploratoryworknewtechnologies202506_annex02.en.pdf |
| RL1-001 | Regulated Layer One | 2026-07-28 | https://www.rl1.network/news/rl1-launch/ |
| RL1-002 | Regulated Layer One | Current page | https://www.rl1.network/ |
| SWIFT-001 | Swift | 2026-03-30 | https://www.swift.com/insights/news/swifts-blockchain-based-shared-ledger-progresses-mvp-implementation |
| SWIFT-002 | Swift | 2026-07-09 | https://www.swift.com/about-us/media-centre/press-releases/swifts-blockchain-ledger-ready-use-17-banks-set-pioneer-tokenised-cross-border-payments-trusted-global-infrastructure |
| SWIFT-003 | Swift | 2026-09-28 | https://www.swift.com/insights/news/swift-platform-transforms-cross-border-payments-experience-across-existing-rails-and-digital-value |
| SWIFT-004 | Swift | Current page | https://www.swift.com/payments/payment-innovation/blockchain-based-ledger |
| FNL-001 | Fnality | 2021-03-02 | https://fnality.com/news/fnality-and-ethereum-alliance |
| FNL-002 | Bank of England | 2026-06-25 | https://www.bankofengland.co.uk/financial-stability/financial-market-infrastructure-supervision/report/fmi-annual-report-2025-26 |
| FNL-003 | Bank of England | Current page | https://www.bankofengland.co.uk/financial-stability/financial-market-infrastructure-supervision/who-are-we |
| FNL-004 | Fnality | 2025-07-28 | https://fnality.com/news/bnp-paribas-participates-in-world-first-regulated-dlt-based-wholesale-payment-system |
| PARTIOR-001 | Bank for International Settlements | 2022-03-22 | https://www.bis.org/project/dunbar |
| PARTIOR-002 | Partior | 2025-09-25 | https://partior.com/news-and-insights/deutsche-bank-conducts-first-euro-transaction-via-blockchain |
| KIN-001 | J.P. Morgan / MIT Digital Currency Initiative | 2024 | https://www.jpmorgan.com/kinexys/documents/Application-of-Programmability-to-Commercial-Banking-and-Payments.pdf |
| BESU-001 | LF Decentralized Trust / Besu Maintainers | 2026-02-04 | https://www.lfdecentralizedtrust.org/blog/a-deep-dive-into-besu-milestones-2025-highlights-and-2026-goals |
