# Stage 1 status — initial source screening

**As of:** 2026-12-17

## Completed
- Confirmed quest question and fixed initial shortlist: Rayls, Kaleido, AvaCloud.
- Reviewed primary product/technical documentation surfaced for all three providers.
- Reviewed Bank Indonesia's December 2024 Project Garuda PoC report and visually inspected relevant PDF pages.
- Reviewed a bank executive interview clarifying the reported Oumla Islamic repo exercise status.
- Preserved 16 Rayls Solidity, TypeScript, and test source files at pinned upstream commit `ed8863885c8ed5d5d317d47a34c063907192687a`.
- Completed initial read-only static inspection of AccessManager, ParticipantStorage, AuditManager, Hub deployment, and role-audit source paths.
- Recorded initial source classifications and findings for Rayls, Kaleido, and AvaCloud.
- Updated source register, provider register, findings register, manifest, collection logs, and initial evidence review.

## Key source-grounded distinctions
- Rayls docs say every chain (Hub and each Sovereign) has its own independent `RaylsAccessManagerV1`; a Hub role does not confer rights on a Sovereign chain.
- Current Rayls docs say Sovereign runs Axyl/Reth while the Private Network Hub remains Besu/PoA.
- The documented Private Network operator runs the Hub and governance services, receives Hub ADMIN in the reference deployment, and registers its own participant entry as Auditor (chain ID 999) with an operator view public key.
- The Hub business role NETWORK_AUDITOR and Sovereign business role AUDITOR are registered in the reference scripts but have no function selectors mapped in those scripts; viewing cross-chain data is provided by the operator's governance services and Auditor Explorer.
- Private Network docs describe operator visibility into cross-chain messages and Enygma transfers. Same-chain activity stays inside each institution's Sovereign chain.
- Enygma Public is a testnet pilot; it must not be conflated with the permissioned Private Network or the separately described Enygma Institutional product.
- Rayls source code at the pinned commit represents selector-aware access control with global and contract-scoped roles. Its role-audit tooling defines distinct PNH/PN/PC audit paths and CTS-based relayer checks. ParticipantCore message validation checks registered/ACTIVE status, not the participant registry role field.
- These are source-level findings only; no live addresses, deployed bytecode, or role configuration were inspected.
- Kaleido's institutional evidence in Project Garuda is a PoC.
- Oumla's Islamic repo exercise was described by SAB as a PoC in June 2026, with a structured pilot being progressed. Completion has not been independently verified.

## Not yet completed
- No SHA-256 hashes for the 14 source snapshots.
- No Foundry/Hardhat tests, deployment scripts, or role-audit tasks executed.
- No live RPC/testnet transaction or deployed contract/bytecode verification.
- No current-state verification of Oumla structured-pilot completion.
- No original Bank Indonesia PDF binary archived in this repository.
- No full HTML/page capture for provider documentation.
- No final adjudication or article draft.

## Next actions
1. Verify whether any public deployment addresses or chain endpoints can be tied to the pinned Rayls source revision.
2. Inspect actual Hub/Sovereign AccessManager state if a documented public test deployment is available; otherwise keep claims at source/documentation level.
3. Investigate Enygma Institutional scoped regulator access versus Private Network docs' operator view-key model.
4. Inspect CTS/view-key custody boundary and governance listener service identity/access controls.
5. Verify Oumla's specific EVM/VM configuration, operator responsibilities, node topology, and current pilot status.
6. Capture original primary sources and the BI PoC report in immutable evidence runs.
7. Complete equivalent access-control and governance matrices for Kaleido and AvaCloud.
