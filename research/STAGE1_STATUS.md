# Stage 1 status — initial source screening

**As of:** 2026-12-17

## Completed
- Confirmed research question and fixed initial shortlist: Rayls, Kaleido, AvaCloud.
- Reviewed primary product/technical documentation surfaced for all three providers.
- Reviewed Bank Indonesia's December 2024 Project Garuda PoC report and visually inspected relevant PDF pages.
- Reviewed a bank executive interview that clarifies the reported Oumla Islamic repo exercise status.
- Retrieved and preserved nine Rayls Solidity source/test files at a pinned upstream commit for read-only inspection.
- Recorded initial source classifications and findings for Rayls, Kaleido, and AvaCloud.
- Updated source register, provider register, and findings register.
- Recorded initial evidence limitations and follow-up questions.

## Key source-grounded distinctions
- Rayls Sovereign documentation says it uses Axyl/Reth; the Private Network Hub remains Besu/PoA.
- Rayls Private Network docs describe the operator's visibility into cross-chain messages and Enygma transfers. Same-chain activity remains inside each institution's Sovereign chain.
- Enygma Public is a testnet pilot; it must not be conflated with the permissioned Private Network or the separately described Enygma Institutional product.
- Rayls source code at the pinned commit represents selector-aware access control with global and contract-scoped roles. It does not show live role assignments or operational key custody.
- Kaleido's institutional evidence in Project Garuda is a PoC.
- Oumla's Islamic repo exercise was described by SAB as a PoC in June 2026, with a structured pilot being progressed. Completion has not been checked.

## Not yet completed
- No full HTML/page capture for Rayls provider documentation.
- No SHA-256 hashes for the nine source snapshots.
- No Foundry/Hardhat tests run.
- No live RPC/testnet transaction or deployed contract/bytecode verification.
- No current-state verification of Oumla structured-pilot completion.
- No original Bank Indonesia PDF binary archived in this repository.
- No final adjudication or article draft.

## Next actions
1. Verify exact Rayls code/deployment correspondence and Access Manager configuration.
2. Investigate Enygma Institutional scoped regulator access versus Private Network docs' operator view-key model.
3. Inspect CTS/view-key custody boundary and governance listener service identity/access controls.
4. Verify Oumla's specific EVM/VM configuration, operator responsibilities, and present pilot status after June 2026.
5. Capture original primary sources and the BI PoC report in immutable evidence runs.
6. Complete equivalent access-control and governance matrices for Kaleido and AvaCloud.
