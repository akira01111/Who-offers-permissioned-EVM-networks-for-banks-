# Stage 1 status — initial source screening

**As of:** 2026-12-17

## Completed
- Confirmed research question and fixed initial shortlist: Rayls, Kaleido, AvaCloud.
- Reviewed primary product/technical documentation surfaced for all three providers.
- Reviewed Bank Indonesia's December 2024 Project Garuda PoC report and visually inspected relevant PDF pages.
- Reviewed a bank executive interview that clarifies Oumla's Islamic repo exercise status.
- Retrieved and preserved four Rayls public source files at a pinned upstream commit for read-only inspection.
- Updated source register and initial findings register.

## Key source-grounded distinctions
- Rayls Sovereign currently uses Axyl/Reth according to its docs; the Private Network Hub remains Besu/PoA.
- Rayls Private Network docs describe the operator's visibility into cross-chain messages and Enygma transfers. Same-chain activity remains inside each institution's Sovereign chain.
- Enygma Public is a testnet pilot; it must not be conflated with the permissioned Private Network or the separately described Enygma Institutional product.
- Kaleido's institutional evidence in Project Garuda is a PoC.
- Oumla's Islamic repo exercise was described by SAB as a PoC in June 2026, with a structured pilot being progressed. Do not call it production without later independent evidence.

## Not yet completed
- No raw PDF binary archived.
- No full HTML/page capture for Rayls documentation pages.
- No SHA-256 hashes for the four code snapshots.
- No Foundry/Hardhat tests run.
- No live RPC/testnet transaction or deployed contract verification.
- No current-state verification of Oumla structured-pilot completion.
- No final adjudication or article draft.

## Next Stage 1 / Stage 2 actions
1. Verify exact Rayls code/deployment correspondence and Access Manager configuration.
2. Investigate the difference between the Enygma Institutional product-page description of scoped regulator view access and the Private Network docs' network-wide operator view-key model.
3. Verify the Oumla L1's specific EVM configuration, operating responsibilities, and status after June 2026.
4. Capture original product documentation and the BI PoC report in immutable evidence runs where possible.
5. Complete equivalent access-control and governance matrices for Kaleido and AvaCloud.
