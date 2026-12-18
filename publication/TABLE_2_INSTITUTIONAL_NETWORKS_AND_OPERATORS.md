# Table 2 — Institutional EVM Networks, Operators and Bank-Owned Platforms

**Research cut-off:** 18 December 2026  
**Use:** Standalone companion table for the Medium article *Who Offers Permissioned EVM Networks for Banks?*

These entities are relevant to institutional EVM infrastructure, but they are not all third-party vendors selling managed networks. Their roles must remain distinct.

| Entity and role | EVM evidence | Institutional / operational evidence | Qualification and unresolved points |
|---|---|---|---|
| **SWIAT** — financial-sector DLT software and technology provider | The ECB's Eurosystem exploratory-work annex describes SWIAT Blockchain as EVM-compatible, private and permissioned, based on Hyperledger Besu, with PoA/IBFT 2.0 reported for the described setup. | SWIAT technology was used in Eurosystem exploratory work. RL1 says its cooperative network is based on SWIAT's production-grade DLT network. | Distinguish SWIAT technology from RL1 network ownership and operation. The ECB technical description is reported stakeholder information, not an independent source-code audit. |
| **RL1** — member-owned cooperative network operator | RL1's network is based on SWIAT's Besu/EVM technology, but the exact current RL1 execution-client/version is not independently verified. | RL1's July 2026 launch release names ten founding institutions and reports the predecessor network's production history and volume. Its current page lists 11 members and eight validators. | RL1's current page says the eight validators are still on the SWIAT Network and migration to RL1 Network is intended. SWIAT GmbH is listed as technical operator; NatWest is marked joining soon. Do not say the eight validators have already migrated. |
| **Swift Shared Ledger** — Swift-operated shared ledger / orchestration layer | Swift's March 2026 MVP update explicitly describes an EVM-compatible architecture based on Hyperledger Besu. | Swift's September 2026 update says most of the initial 17 first-mover banks had used it for 24/7 payments across EUR, GBP, HKD, SGD and USD. | This does not prove all 17 banks run validators. Final settlement remains under bank control on existing rails; detailed ledger privacy and admission rules remain undisclosed. |
| **Fnality** — regulated wholesale payment-system operator / FMI | Fnality's 2021 technical statement says it used Besu with Adhara. | Bank of England sources confirm Sterling Fnality Payment System operates under limits and is designated under settlement-finality regulations. | The current 2026 execution client is unknown. Regulated operation does not establish current EVM use. |
| **Partior** — bank-consortium payments network/operator | BIS verifies Quorum in the 2022 Project Dunbar prototype. | Partior announced a Deutsche Bank/DBS first euro payment milestone in 2025. | The current production execution client and validator topology remain unknown. Do not project the 2022 prototype architecture onto today's production network. |
| **J.P. Morgan Kinexys** — bank-operated deposit/payment platform | J.P. Morgan's 2024 whitepaper describes Quorum, an EVM-compatible platform. | The same 2024 whitepaper says all nodes were then controlled and hosted by J.P. Morgan; external client-hosted nodes were a future direction. | Do not describe Kinexys as a third-party infrastructure vendor or multi-bank validator consortium. The current 2026 stack is not reconfirmed. |

## Evidence links

- **SWIAT:** [SWIAT-F001](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L71)
- **RL1:** [RL1-F001](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L72) · [RL1-F002 — validator migration qualification](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L80)
- **Swift:** [SWIFT-F001](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L73)
- **Fnality:** [FNL-F001/F002](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L74)
- **Partior:** [PARTIOR-F001/F002](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L76)
- **Kinexys:** [KIN-F001](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv#L78)
- [Full additional-network source review](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/evidence/derived/20261218T-additional-networks-review/review.md)

**Archive note:** The table summarizes screened sources, not a live audit of validator nodes, production contracts, or transaction settlement.
