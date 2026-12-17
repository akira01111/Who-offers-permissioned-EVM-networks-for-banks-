# Kaleido source text capture — initial provider screen

- Run ID: `20261217T-provider-source-screen`
- Accessed: 2026-12-17
- Capture mode: text excerpts obtained from web reader, not byte-for-byte original HTML.
- Original URLs are recorded in `sources/SOURCE_REGISTER.csv`.

## KAL-004 — Permissioned Chains product page

URL: https://www.kaleido.io/product/permissioned-chains

Captured page statements:
- Heading: "Secure, scalable permissioned blockchains".
- Describes enterprise-grade permissioned networks with automated governance.
- Says it removes complexity of manual node provisioning, peer discovery and consensus configuration.
- Lists native protocol support: Besu, Hyperledger Fabric, Corda and Quorum.
- Lists deployment options across public cloud, hybrid environments and fully self-hosted on-premises nodes.
- Says members can vote on new participants, manage organizations and enforce access controls.
- Product page describes Besu as EVM-compatible and says Ethereum contracts and tooling work on private networks.
- It separately identifies Canton as a non-EVM network. Do not count Canton as a permissioned EVM provider.

Important interpretation:
Kaleido is the infrastructure/platform provider. Besu is an underlying open-source Ethereum client, not the provider. Member voting is a platform capability; an actual consortium's governance configuration may differ.

## KAL-003 — Bank Indonesia Project Garuda PoC report

URL: https://www.bi.go.id/en/rupiah/digital-rupiah/Documents/Laporan_POC_Proyek_Garuda_EN.pdf

This report was visually inspected via PDF page screenshots in the web reader. The original PDF binary has not been saved into this repository. This file records selected reading notes and is not a substitute for the PDF itself.

Selected report observations recorded from the reviewed pages:
- The PoC compares two DLT platforms, one being Kaleido Hyperledger Besu and the other R3 Corda.
- The report identifies permissioned network access in the tested architecture.
- Kaleido Hyperledger Besu uses QBFT/PoA, with validator rights allocated to participants selected by the central bank.
- The report describes participant/network access management and privacy methods in the tested Besu configuration.
- Its privacy discussion distinguishes global EVM ledger visibility from privacy overlays, including encrypted data handling and Confidential UTXO with a notary-node approach.
- The report describes on-chain, hybrid and Confidential UTXO privacy models as PoC models tested in the project.
- The report is expressly a Proof-of-Concept report, not evidence of production rollout.

## KAL-005 — Kaleido's own Project Garuda account

URL: https://www.kaleido.io/blockchain-blog/project-garuda-bank-indonesias-cbdc-infrastructure

Published: 2026-02-17 (Kaleido vendor article).

Captured statements:
- Kaleido says it served as core infrastructure provider and technical partner during the completed PoC phase.
- Kaleido says it designed, deployed and operated a permissioned Hyperledger Besu network for the initial phases.
- Kaleido says more than ten commercial banks participated in testing.
- Kaleido says Paladin enabled confidential transaction models and selective transparency on top of the EVM ledger.
- Kaleido says it continues infrastructure support as the initiative advances toward production readiness and expanded securities use cases.

Source treatment:
These are vendor statements about its role and the project. Use the Bank Indonesia report for the independent PoC context; attribute vendor-specific claims to Kaleido. Do not rewrite "advances toward production readiness" as production deployment.

## Limitations

- Web-reader excerpts are not original HTML source bytes.
- Original Bank Indonesia PDF binary is not archived; relevant PDF pages were visually inspected, but only selected reading notes are recorded here.
- No fresh Besu network deployment or Kaleido dashboard inspection was performed.
- No specific live Project Garuda node endpoint or deployed contract was queried in this run.
