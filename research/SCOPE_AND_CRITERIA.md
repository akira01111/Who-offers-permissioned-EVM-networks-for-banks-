# Scope and provider eligibility criteria

## Working definition
A **permissioned EVM network** is a blockchain network that executes EVM or EVM-compatible smart contracts and restricts at least one meaningful layer of network participation or transaction access through explicit authorization or governance controls. This is a working definition, not a universal industry standard.

## Eligibility gates
| Gate | Evidence required |
|---|---|
| Provider identity | Named company offering a product/service, not only open-source software |
| EVM basis | Technical/product documentation showing EVM execution or compatibility |
| Permissioning | Controls for nodes, validators, members, accounts, transactions, or equivalent |
| Banking relevance | Institutional positioning or credible bank/institution use, pilot, or PoC evidence |

An unproven gate is `UNKNOWN`, not implicitly passed.

## Roles not to conflate
- **Provider/vendor:** company selling, hosting, or maintaining the product/service.
- **Protocol/client:** software used to execute or validate the chain (e.g. Hyperledger Besu).
- **Infrastructure host:** cloud or on-premises environment.
- **Network operator:** entity controlling day-to-day operation and governance.
- **Participant institution:** bank, regulator, or authorized network member.
- **Auditor/regulator:** entity with defined read, audit, or supervisory permissions.

One organization can perform several roles; record roles per deployment.

## Permissioning dimensions
Assess separately: validator/node admission; network membership; account/wallet authorization; transaction submission/contract-call authorization; data visibility/confidentiality; administrative/governance privileges; auditor/regulator access.

Permissioned participation does not imply transaction privacy.

## Institutional evidence status
Use: `PRODUCTION`, `PILOT`, `POC`, `TESTNET`, `ANNOUNCED`, `PRODUCT_ONLY`, or `UNKNOWN`. Do not upgrade the status without evidence.

## Initial shortlist
Rayls, Kaleido, and Ava Labs/AvaCloud. This is not an endorsement or ranking. Reassessment requires written rationale and evidence.
