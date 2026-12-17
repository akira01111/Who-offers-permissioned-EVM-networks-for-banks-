# Bank Indonesia Project Garuda — current sandbox claim reconciliation

**Review date:** 2026-12-17  
**Scope:** Kaleido's current Bank Indonesia customer story compared with Bank Indonesia's official Project Garuda materials.

## KAL-011 — Kaleido Bank Indonesia customer story
URL: https://www.kaleido.io/customer-stories/bank-indonesia

The current Kaleido customer-story page says:
- Kaleido was the core infrastructure provider and technical partner;
- it designed, deployed and operated a wholesale settlement ledger and customized CBDC platform;
- the project evaluated two protocol options over more than 20 use cases;
- more than ten commercial banks participated in testing;
- Bank Indonesia is "currently running an industry sandbox with a dozen commercial banks built on the cash ledger flows."

The page does not display a publication date in the reviewed content. This is a current vendor statement captured on 2026-12-17.

**Classification:** OFFICIAL_CLAIM by Kaleido. The existence, current status and technical stack of that industry sandbox have not been independently confirmed in the Bank Indonesia materials reviewed.

## KAL-012 — Bank Indonesia Project Garuda official overview
URL: https://www.bi.go.id/id/rupiah/digital-rupiah/default.aspx

Bank Indonesia's official page says:
- the immediate-state wholesale Rupiah Digital cash-ledger PoC was completed and its report published on 13 December 2024;
- the PoC evaluated two DLT platforms;
- the immediate-state PoC ran for 14 months from July 2023 to August 2024;
- it was restricted to Bank Indonesia and authorized participants;
- the technologies tested in that PoC do not represent a commitment by Bank Indonesia to reuse either solution in later stages.

The official report and overview identify the two tested platforms as R3 Corda and Hyperledger Besu, with Besu developed by Kaleido for that PoC.

## Narrow reconciliation

There are two separate statements and they must not be conflated:

1. **Independently confirmed:** Bank Indonesia completed an immediate-state wholesale Rupiah Digital cash-ledger PoC in 2024, testing Corda and Hyperledger Besu. The official page explicitly says the tested solutions do not commit Bank Indonesia to reuse either technology in later stages.
2. **Vendor-only current claim:** Kaleido currently says Bank Indonesia is running a new industry sandbox with a dozen commercial banks built on the cash-ledger flows. The BI overview reviewed does not confirm that current sandbox, nor does it state that the same Besu/Kaleido stack is being reused.

Therefore do not write that Bank Indonesia has adopted Kaleido/Besu for its next phase or current industry sandbox unless a later BI source identifies the technology and confirms the relationship. Keep the Kaleido statement as an attributable vendor claim and the continuation/technology lineage as UNKNOWN.

## Scope limitation

No Bank Indonesia sandbox environment, bank participant, Kaleido tenant, source code, chain endpoint or live transaction was accessed. The page comparison is documentary only.
