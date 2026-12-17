# Rayls current documentation reconciliation — Private Network, Enygma, Auditor View and production setup

**Review date:** 2026-12-17  
**Scope:** current official technical documentation and Enygma Institutional product claims. This is a documentation review, not a live deployment or production configuration audit.

## RAYLS-024 — High-level architecture
URL: https://docs.rayls.com/docs/rayls-high-level-architecture

The current high-level architecture distinguishes three permission models:
- Rayls Privacy Node / Sovereign: private EVM ledger operated by one institution.
- Rayls Private Network: permissioned shared EVM layer joining two or more Privacy Nodes.
- Rayls Public Chain: permissionless EVM chain.

The Enygma framework performs proof generation, commitment storage, key handling, encryption and decryption on the Privacy Node; settlement state is recorded on the chain where a transaction settles.

The page states Axyl is adopted on Rayls Sovereign from July 2026, replacing Clique and moving execution from Geth to Reth. The same page states that the Private Network Hub continues to run Besu proof-of-authority "for now". Therefore the documented architecture remains a mixed-client system: Axyl/Reth Sovereign ledgers and a Besu/PoA Hub in the current Private Network reference design.

**Limit:** this is the current official architecture description, not a source-to-binary verification of any named bank deployment.

## RAYLS-025 — Who sees what: privacy and oversight
URL: https://docs.rayls.com/docs/enygma-privacy-and-auditing

The page states that the Private Network operator is the supervised party able to inspect every cross-chain transfer. Its view:
- is read-only; the operator holds view keys, not spend keys;
- covers traffic that crosses the Hub, including Enygma transfers;
- does not cover activity that stays inside an institution's own Sovereign chain.

The institution's key service encrypts its view private key to the Private Network operator during registration. Registration cannot complete without this step.

The documentation explicitly states:
- audit access is network-wide;
- there are no scoped view keys for a single account, time window or transaction;
- people whom the network's rules allow to use operator governance tools can see every transfer.

## RAYLS-026 — Operating a Private Network
URL: https://docs.rayls.com/docs/operating-a-rayls-private-network

The page says there is no separate auditor key and no scoped access. Anyone the operator allows to use the governance API or Auditor Explorer sees all decrypted cross-chain traffic. It also states that the Hub's optional `NETWORK_AUDITOR` role has no functions assigned.

This separates the registry/business role label from actual data access: the operational data view comes from the operator's governance services and the network view key, not from the `NETWORK_AUDITOR` role itself.

## RAYLS-027 — Private Network Auditor Explorer
URL: https://docs.rayls.com/docs/private-network-auditor-explorer

The page says the Auditor Explorer:
- is operated by the Private Network operator alongside governance services;
- has no keys and performs no decryption itself;
- reads already-decrypted records from the governance API;
- has no login and no roles; anyone able to reach it sees all decrypted cross-chain transactions;
- does not show transactions that remain inside one Sovereign chain.

The docs place access control at deployment level: the operator should run the Explorer and governance API on a network it controls, behind whatever authentication it requires.

**Operational implication (inference):** a deployment that exposes the Explorer or API without an external authentication/network boundary would expose all decrypted cross-chain records to any reachable user. The documentation describes this as an operator deployment responsibility; no named production deployment was inspected.

## RAYLS-028 — Installing a Private Network / production requirements
URL: https://docs.rayls.com/docs/installing-a-private-network

The local all-in-one stack is explicitly marked development/demonstration only. The docs say its key services store keys unencrypted and should not be used for production.

For production networks, the docs specify, among other needs:
- key services encrypt keys with a KMS; supported options include AWS KMS and Google Cloud KMS;
- separate secure administrator keys for each chain;
- proving keys from a multi-party setup ceremony;
- Hub network and Besu configuration selected by the operator;
- governance API access limited to the operator's own network.

This refines the CTS source finding: the repository code supports a plaintext backend, but official production setup guidance requires KMS-backed key services. We have not verified which backend any deployed customer actually configures.

## RAYLS-029 — Enygma Institutional product page
URL: https://www.rayls.com/products/enygma-institutional

The product page claims Enygma Institutional is in production and describes a designated regulator holding a read-only view key scoped to an account or a period of time, with transaction-by-transaction disclosure also available.

It describes that regulator key as distinct from the standard Private Network docs' operator network-wide key model.

## Reconciliation: standard Private Network versus Enygma Institutional claim

The currently published standard Private Network technical docs (RAYLS-025, RAYLS-026 and RAYLS-027) explicitly say there is no separate auditor key and no scoped view access in the documented production release. The Enygma Institutional product page (RAYLS-029) claims scoped regulator keys and production status.

These sources may describe a product-specific or customer-specific implementation distinct from the standard Private Network reference deployment. The public materials reviewed do not identify the relevant customer/deployment, show the deployed key architecture, or explain how the product claim maps to the standard Private Network. Do not silently merge the two models. Treat production scoped-regulator functionality as an official product claim with deployment scope not independently verified.

## RAYLS-030 — Núclea investor-relations publication
URL: https://ri.nuclea.com.br/noticias/nuclea-ex-cip-fecha-parceria-com-parfin-e-mobiup-para-criar-infraestrutura-blockchain/

Núclea's investor-relations publication says it partnered with Parfin and Mobiup to build its own blockchain infrastructure. It describes the arrangement as a project in technical alignment and quotes the Parfin CEO describing the infrastructure as EVM-compatible.

This is an institutional/customer-side statement supporting the relationship and EVM orientation. The page does not establish a production go-live date, transaction throughput, or that every current Núclea Chain service runs on the Rayls stack.

## RAYLS-031 — Núclea Chain product page
URL: https://www.nuclea.com.br/nuclea-chain/

Núclea currently markets Núclea Chain as its own blockchain for financial-market tokenisation, asset and receivable tokenisation, and related financial infrastructure services.

The product page corroborates that Núclea presents a blockchain/tokenisation offering. It does not explicitly identify Rayls or Parfin as the underlying technology provider, so do not use it alone to attribute current product operation to Rayls.

## Overall conclusion and limitations

1. The standard documented Private Network architecture is operator-supervised and network-wide for cross-chain audit visibility; it does not provide a distinct auditor key or account/time-scoped view by default.
2. The Auditor Explorer itself has no login or role system according to the docs; access protection belongs to the operator's deployment perimeter.
3. Production guidance calls for KMS-backed key services, although source code retains a plaintext mode used by the documented local development stack. A real deployment's backend remains unverified.
4. Enygma Institutional's scoped regulator-view claim is not reconciled with the standard Private Network docs. Preserve as a product-specific claim, not as a verified capability in every Rayls Private Network.
5. Núclea's own sources support a Parfin/Mobiup partnership and an EVM-compatible infrastructure plan, and currently market a Núclea Chain. They do not independently confirm Rayls production deployment since June 2024 or the vendor's monthly-volume figures.
