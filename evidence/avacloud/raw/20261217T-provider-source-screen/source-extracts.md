# AvaCloud / Avalanche / Oumla source text capture — initial provider screen

- Run ID: `20261217T-provider-source-screen`
- Accessed: 2026-12-17
- Capture mode: text excerpts obtained from web reader/search results, not byte-for-byte original HTML.
- Original URLs are recorded in `sources/SOURCE_REGISTER.csv`.

## AVA-009 — Avalanche Evergreen overview

URL: https://evergreen.avax.network/

Captured statements:
- Evergreen L1s are institutional blockchain deployments and tooling.
- Customization features include built-in user and validator permissioning based on KYC/KYB, geofencing and jurisdictional requirements.
- Out-of-the-box EVM compatibility is available; custom execution environments are also available.

Interpretation:
EVM compatibility is a platform option; a specific customer deployment must be checked to establish which VM it actually uses.

## AVA-010 — Avalanche L1 compliance and customization documentation

URLs:
- https://build.avax.network/solutions/compliance
- https://academy.avax.network/docs/avalanche-l1s/evm-configuration/customize-avalanche-l1

Captured technical points:
- Avalanche L1s built from Subnet-EVM can enable precompiles that enforce allowlists.
- AllowList roles include Admin, Manager and Enabled.
- Separate precompile configuration can restrict who may submit transactions and who may deploy smart contracts.
- Validator membership can be permissioned at the L1 level; the specific configuration is deployment-dependent.

Interpretation:
This is technical evidence of platform permissioning capability, not proof that every AvaCloud deployment enables every control.

## AVA-011 — AvaCloud managed L1 service

URL: https://docs.avax.network/integrations/avacloud

Captured statements:
- AvaCloud is a managed service developed by Ava Labs for deploying and operating Avalanche L1s.
- It provides a no-code portal, developer tooling, managed validators/nodes and chain upgrades.

Interpretation:
AvaCloud is the service provider. The client or designated organization may still be the network operator/controller depending on the deployment. Record the actual operator separately.

## AVA-012 — AvaCloud Private L1 docs

URL: https://docs.avacloud.io/portal/l1-creation/private-l1

Captured statements:
- Private L1 restricts data synchronization to approved nodes (Stealth Launch).
- Public RPC endpoints may be disabled/unlisted.
- Hidden Explorer can restrict transaction-history access to authenticated users in the same organization.
- Docs explicitly distinguish network/infrastructure privacy from transaction privacy protocols such as eERC.

Interpretation:
Private node synchronization and explorer authentication do not themselves establish that transaction payloads are confidential from other authorized network participants. Transaction-level privacy requires a separate mechanism and deployment evidence.

## AVA-013 — Oumla AvaCloud case study

URL: https://www.avacloud.io/ja/case-studies/oumla

Captured statements from the provider case study:
- Describes a private, permissioned Avalanche L1 built with AvaCloud and deployed in Google Cloud's Saudi region.
- Names five banks and two regulators as the network's founding participants.
- Says Oumla operates the platform.
- Describes encrypted transactions using AvaCloud's Encrypted ERC privacy stack and regulator audit visibility.
- Says the mainnet went private in July 2025.
- Describes a roadmap in which banks may gain the ability to operate their own validators while Oumla continues to run the platform.

Important reconciliation:
AvaCloud's case study claim that a private mainnet went live is not identical to proof that the Islamic repo workflow was in commercial production. The June 8, 2026 SAB CIO interview describes the August 2025 repo exercise as a PoC and says a structured pilot was being progressed. Keep technical mainnet status and use-case adoption status as separate fields.

## AVA-014 — SAB executive interview

URL: https://gfmag.com/award/winner-insights/sabs-blueprint-for-tokenized-islamic-finance/

Published: 2026-06-08.

Captured statement:
- The SAB chief innovation officer confirms the August 2025 Islamic repo exercise was designed as a proof of concept.
- He says SAB was progressing toward a structured pilot, with deeper treasury-system integration and further assessment of liquidity, settlement and scalability.

Interpretation:
This is independent interview reporting of a bank executive's statement and should be used to qualify the status of the bank workflow. It does not prove whether the structured pilot subsequently completed.

## AVA-015 — Oumla public news index

URL: https://www.oumla.com/news

Search-indexed public update list currently surfaces posts through April 21, 2026, including ISO 27001 and SOC 2 Type II announcements. No later public update confirming completion of the structured pilot was found in this pass.

Caution:
Absence of a public news item is not proof that no private pilot activity occurred.

## Critical unknowns

- The exact VM type configured on Oumla's particular L1 was not identified in the reviewed case study. Avalanche Evergreen supports EVM out-of-the-box, but the case-specific EVM setting remains UNKNOWN.
- Need to verify whether the structured pilot announced by SAB in June 2026 completed after that date.
- Oumla operates the Financial Chain platform according to the case study; AvaCloud supplies the infrastructure. Do not describe AvaCloud as the day-to-day operator of Oumla's network.
- No Oumla chain ID, public contract address, RPC endpoint or validator roster was independently inspected in this pass.

## Limitations

- Web-reader/search excerpts are not original HTML source bytes.
- Oumla case-study and news pages were surfaced in search but direct page open was unavailable.
- No live RPC query, contract inspection or validator check was performed.
