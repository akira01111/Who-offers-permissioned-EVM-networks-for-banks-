# Table 3 — Evidence Status and Claim Classification Key

**Research cut-off:** 18 December 2026  
**Use:** Standalone reference table for readers of the Medium article *Who Offers Permissioned EVM Networks for Banks?*

This key explains how claims in the research are classified. The classifications prevent a provider statement, source-code inspection, proof of concept, and production deployment from being treated as equivalent evidence.

| Label | Meaning | What it does not establish |
|---|---|---|
| **OFFICIAL_CLAIM** | A provider, network operator, bank or institution publicly states a capability, product feature or status. | It is not automatically independently verified and does not by itself establish deployment configuration. |
| **INDEPENDENT_EVIDENCE** | A regulator, central bank, customer-authored source, supervisory report or independent institutional publication supports the claim. | It is not necessarily a production audit, deployed-code verification or independent validation of every metric. |
| **VERIFIED_FACT — source/code** | A specific public artifact, document passage, repository commit or source-code behavior was directly inspected and recorded. | It does not prove that the same code, version or configuration is deployed in a named production environment. |
| **POC** | The evidence concerns a proof of concept or controlled technical demonstration. | It does not establish production adoption, commercial-scale operation or real-money settlement. |
| **PILOT** | The evidence concerns a limited trial or structured pilot involving selected participants or workflows. | It does not establish general availability, full production rollout or broad institutional adoption. |
| **PRODUCT_ONLY** | The claim describes a product or platform capability. | It does not prove that a named bank purchased, enabled, configured or deployed that capability. |
| **HISTORICAL_DESIGN** | The source documents an earlier architecture, prototype or design at a specified point in time. | It does not prove the current production architecture or execution-client version. |
| **DEPLOYMENT_UNKNOWN** | Public evidence does not identify a deployed version, topology, validator set, contract address, key holder or configuration. | It does not prove that a deployment does not exist. |
| **INFERENCE** | A reasoned conclusion derived from stated facts and assumptions. | It must not be presented as a directly observed fact or official statement. |
| **CONTRADICTED** | Available evidence conflicts with the claim or materially narrows what the claim can support. | It does not necessarily invalidate unrelated capabilities or other deployments. |

## How to use the classifications

1. Attribute product and deployment claims to the organization that made them.
2. Use independent evidence to corroborate institutional status, but do not overstate what the source actually verifies.
3. When source code is inspected, record the exact repository and commit. Treat it as implementation evidence, not proof of deployment.
4. Keep PoC, pilot, live operation, and legally final settlement as separate statuses.
5. State the unknowns beside the positive findings. Absence of public evidence is not proof of non-existence.

## Repository records

- [Findings Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/FINDINGS_REGISTER.csv)
- [Source Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/sources/SOURCE_REGISTER.csv)
- [Provider Register](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/research/PROVIDER_REGISTER.csv)
- [Comparison Matrix](https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-/blob/research/kaleido-evidence-integration-2026-12-18/analysis/COMPARISON_MATRIX.csv)

**Important:** A source marked `SCREENED` has been reviewed and entered in the source register, but its raw HTML/PDF binary may not yet be archived. A source marked `CAPTURED` should be accompanied by the corresponding archived artifact or evidence record.
