# Table 3 — Evidence Status and Claim Classification Key

**Research cut-off:** 18 December 2026  
**Use:** Standalone reference table for readers of the Medium article *Who offers permissioned EVM networks for banks?*

The research uses two separate dimensions. **Evidence classification** describes the kind of support behind a claim. **Deployment/evidence context** describes the stage or nature of the activity being discussed. A deployment label does not strengthen or weaken the source type by itself.

## A. Evidence classifications

| Label | Meaning | What it does not establish |
|---|---|---|
| **VERIFIED_FACT** | A specific public artifact, document passage, repository commit or source-code behavior was directly inspected and recorded. | It does not prove that the same code, version or configuration is deployed in a named production environment. |
| **INDEPENDENT_EVIDENCE** | A central bank, regulator, customer-authored source, supervisory report or independent institutional publication supports the claim. | It is not necessarily a production audit, deployed-code verification or independent validation of every metric. |
| **OFFICIAL_CLAIM** | A provider, network operator, bank or institution publicly states a capability, product feature or status. | It is not automatically independently verified and does not by itself establish a customer’s deployment configuration. |
| **INFERENCE** | A reasoned conclusion derived from stated facts and explicit assumptions. | It must not be presented as a directly observed fact or an official statement. |
| **UNKNOWN** | Public evidence is insufficient to determine the fact. | Absence of public evidence is not proof of non-existence. |
| **CONTRADICTED** | Available evidence conflicts with the claim or materially narrows what the claim can support. | It does not necessarily invalidate unrelated capabilities or other deployments. |

## B. Deployment and evidence-context labels

These labels belong in a separate context field or explanatory note. They are not substitutes for evidence classifications.

| Label | Meaning | What it does not establish |
|---|---|---|
| **POC** | The evidence concerns a proof of concept or controlled technical demonstration. | It does not establish production adoption, commercial-scale operation or real-money settlement. |
| **PILOT** | The evidence concerns a limited trial or structured pilot involving selected participants or workflows. | It does not establish general availability, full production rollout or broad institutional adoption. |
| **TESTNET** | The activity is running on a test network and/or using test tokens with no real-world value. | It does not establish mainnet or production use. |
| **PRODUCT_ONLY** | The claim describes a product or platform capability. | It does not prove that a named bank purchased, enabled, configured or deployed that capability. |
| **DEMO_ONLY** | The evidence concerns a demonstration, sample app or browser demo. | It does not establish a production implementation, deployed network or customer use. |
| **HISTORICAL_DESIGN** | The source documents an earlier architecture, prototype or design at a specified point in time. | It does not prove the current production architecture or execution-client version. |
| **CUSTOMER_EXECUTIVE_STATEMENT** | A named customer executive publicly attributes use or a deployment to a provider, but the statement is not itself a technical deployment audit. | It does not establish exact versions, node topology, deployed contracts or independent transaction verification. |
| **CUSTOMER_CASE_STUDY** | A provider or customer case study describes a named customer deployment or operating role. | It does not independently verify every technical configuration or establish that every roadmap capability is live. |
| **SOURCE_INSPECTED** | The claim concerns a directly inspected source artifact, repository snapshot or code path. | It does not establish that the reviewed implementation is deployed in a named customer environment. |
| **PRODUCTION_REPORTED** | A source reports that a product or service is in production. | It does not establish independently audited production status or the precise live configuration. |
| **LIVE_UNDER_LIMITS** | A regulated system is reported to be operating under specified limits or conditions. | It does not establish general availability, unrestricted scale or any particular EVM execution client. |
| **EARLY_ADOPTER_USE** | An operator reports use by an initial group of early-adopter institutions. | It does not prove every named institution operates validators or that every workflow is live. |
| **DEPLOYMENT_UNKNOWN** | The public evidence does not identify a deployed version, topology, validator set, contract address, auditor assignment, key holder or configuration. | It does not prove that a deployment does not exist. |

## C. How to apply the labels

1. Attribute each product or deployment statement to the organization that made it.
2. Classify the evidence source, not the importance or confidence of the claim. Use multiple evidence labels only when distinct sources genuinely support the same claim.
3. Keep deployment context in a separate field from evidence classification. Do not put `POC`, `PRODUCT_ONLY`, `HISTORICAL_DESIGN`, `DEMO_ONLY` or `DEPLOYMENT_UNKNOWN` in a classification field.
4. When source code is inspected, record the exact repository and commit. Treat source inspection as implementation evidence, not proof of deployment.
5. Keep PoC, pilot, testnet, production-reported use, live operation under limits and legally final settlement as separate statuses.
6. State material unknowns beside positive findings. Absence of public evidence is not proof of non-existence.
7. Do not equate protocol-level permissioning with contract-level authorization or application/RPC gateway controls.
8. Do not equate network privacy with transaction confidentiality.
9. Do not equate an infrastructure provider with the network operator.
10. Do not equate product availability with verified customer deployment.
11. Do not use `PARTIALLY VERIFIED` as a classification. Explain which sub-claims are supported and which remain unknown.
12. A public source’s statement that a transaction “settled” must not be treated as proof of legal finality or real-cash settlement when the source evidence describes a simulation or PoC.

## Repository records

- [Findings Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/FINDINGS_REGISTER.csv)
- [Source Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/sources/SOURCE_REGISTER.csv)
- [Provider Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/research/PROVIDER_REGISTER.csv)
- [Public Comparison Matrix](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/main/analysis/COMPARISON_MATRIX.csv)

**Important:** A source marked `SCREENED` has been reviewed and entered in the Source Register, but its raw HTML/PDF binary may not yet be archived. A source marked `CAPTURED` should be accompanied by the corresponding archived artifact or evidence record.