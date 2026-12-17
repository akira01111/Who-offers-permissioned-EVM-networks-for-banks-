# Oumla September 2026 public update and product-claim review

**Review date:** 2026-12-17  
**Scope:** Oumla's September 2026 Islamic repo and institutional-infrastructure blogs, Financial Chain page, and AvaCloud's Oumla case study. Documentary review only.

## AVA-019 — Oumla: Why Islamic Repo Is the First Use for Tokenized Sukuk
URL: https://www.oumla.com/blog/why-islamic-repo-is-the-first-use-for-tokenized-sukuk  
Published: 2026-09-09

Oumla's article says:
- In August 2025, the first Islamic repo on blockchain in Saudi Arabia "settled".
- It involved nine trades, more than SAR 110 million, five Saudi banks and a regulator.
- Edaa, Muqassa and Wamid participated.
- The article says the collateral was sukuk and cash and sukuk moved at the same time.

This is a later Oumla company statement, published after the June 8, 2026 SAB CIO interview. However, the article is explicitly retelling the August 2025 exercise; it does not say a new structured pilot completed in 2026.

### Reconciliation with ICMA

ICMA's June 2026 catalogue classifies the same August 2025 nine-repo exercise as a POC and describes:
- cash as a simulated tokenised deposit, with Edaa as the off-chain payment location;
- collateral as a simulated sukuk bond represented as a token.

The Oumla wording "settled" can describe completion of the ledger-based POC workflow, but it does not override ICMA's explicit record that the cash and collateral representations were simulated. It is not evidence that a live bank deposit moved through Edaa or that underlying sukuk ownership legally transferred on-chain.

**Narrow conclusion:** Oumla's September article is a newer vendor claim about the same 2025 POC, not independent confirmation of real-money settlement or completion of the later structured pilot.

## AVA-020 — Oumla: Why Regulated Institutions Need Digital Asset Infrastructure
URL: https://www.oumla.com/blog/why-regulated-institutions-need-digital-asset-infrastructure  
Published: 2026-09-09

Oumla's article describes its stack as EVM-compatible and says it can run on:
- a network Oumla operates for an institution;
- an institution's own environment; or
- public and consortium networks to which it connects.

The article also claims:
- hardware-backed institutional key-management controls;
- institution-held keys and transaction approval workflows;
- a multi-signature architecture that was still "in build" at publication time;
- compliance, data-residency and permissioning rules embedded in software and smart contracts.

**Limit:** this describes Oumla's general product stack, not the specific VM selection, genesis configuration, key custody or validator operation of the named Oumla Financial Chain Avalanche L1. In particular, the multi-signature architecture is expressly described as in build, not as a completed live feature.

## AVA-021 — Oumla Financial Chain product page
URL: https://www.oumla.com/oumla-financial-chain

The page describes Oumla Financial Chain as a shared, controlled, permissioned blockchain-based operational layer for financial institutions, supporting structured financial transactions such as Shariah-compliant repo structures.

**Limit:** it does not identify the execution VM, the chain client, the validator set, the operator key holder, or the network configuration.

## AVA-013 — AvaCloud Oumla case study, current governance/operations details
URL: https://www.avacloud.io/ja/case-studies/oumla

The AvaCloud case study describes:
- a private permissioned Avalanche L1 for five banks and two regulators;
- in-Kingdom hosting in Google Cloud's Saudi region;
- validators, APIs and Explorer infrastructure deployed in-country;
- Oumla continuing to run the platform;
- a roadmap under which participating banks gain the ability to run their own validators, while Oumla remains platform operator.

This indicates bank-operated validators are described as a roadmap capability, not necessarily the current operating model.

**Limit:** the case study does not identify the L1's exact VM configuration or disclose its validator addresses and key owners.

## Reconciled status

1. The August 2025 activity remains independently classified by ICMA as a POC. Oumla's September 2026 blog later describes that same POC as having "settled", but the ICMA data says both cash and collateral legs were simulated.
2. The June 8, 2026 SAB CIO interview said a structured pilot was being progressed. Oumla's September article does not confirm that this later structured pilot completed; it retells the earlier POC. Completion remains UNKNOWN.
3. Oumla's general stack is claimed to be EVM-compatible, but the specific Oumla Financial Chain L1 VM is still not identified in public evidence reviewed.
4. The AvaCloud case study says Oumla runs the platform today and bank-operated validators are on the roadmap. Actual validator/control-key configuration is not independently inspected.
5. Oumla claims institution-held keys and hardware-backed controls; its multi-signature architecture was still in build as of September 9, 2026. No implementation or audit evidence was inspected.
