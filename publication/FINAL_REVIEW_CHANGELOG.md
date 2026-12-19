# Final review — change log

Research cut-off: 18 December 2026

1. Preserved the richer source findings already present in the canonical repository instead of replacing them with the shorter Grok matrix.
2. Rebuilt the public comparison matrix with evidence classifications separated from deployment-context labels.
3. Removed non-public operational-security implementation findings from the public comparison matrix; retained only deployment-neutral architecture descriptions and public evidence boundaries.
4. Removed non-deployment-specific repository security-review material from the public comparison. The public table retains only the generic EncryptedERC auditor model and its deployment-specific unknowns.
5. Corrected Bank Indonesia Project Garuda participant count: Figure 24 shows Bank Indonesia plus Bank 1, Bank 2 and Bank 3 — four entities total and three participant bank node groups. Removed the unsupported “more than ten banks” claim.
6. Clarified that BI’s PDM/mTLS and event-subscription privacy limitation is specific to its 2024 PoC; precise references are PDM/mTLS at printed p.35 and the event-subscription privacy limitation at printed p.37. Figure 24 is at printed p.27 and shows BI plus three participant bank node groups.
7. Added direct Kaleido links for BAF and pricing, Avalanche precompile documentation, current Rayls architecture/privacy documentation, direct Swift March and September 2026 updates, the historical Fnality Besu statement, BIS Project Dunbar, the Partior/Deutsche Bank milestone and Kinexys’s 2024 whitepaper (printed p.12).
8. Corrected the Swift chronology: 30 March 2026 is the MVP/Besu announcement; 28 September 2026 is the later report that most of the 17 first-mover banks had used the ledger.
9. Table 2 explicitly distinguishes historic EVM prototype/product evidence from current production-client status for Fnality, Partior and Kinexys.
10. Table 3 now uses one taxonomy for evidence classification and a separate taxonomy for deployment/evidence context, including source-inspection and customer-case-study context labels used by the matrix.
11. The public evidence map now links directly to the Oumla/ICMA and generic EncryptedERC auditor sources.
12. The three companion tables remain separate files. The article draft is not included in this package and remains outside the repository.
13. Corrected AvaCloud provider-register wording so the separate EncryptedERC repository maintenance finding is not attributed to Oumla; Oumla deployment auditor assignment, key custody and exact L1 VM remain unverified.
14. Corrected Project Garuda page references and explicitly retained the source-archive limitation: the official BI PDF was reviewed, but its original PDF binary is not archived in this repository.
15. The six individual research/package files were pushed to the canonical GitHub repository and verified on `main`; no ZIP archive was uploaded because the individual files are the canonical deliverables.

## Outstanding limits

- Bank-specific configuration for Rayls, Kaleido and Oumla is not independently verified unless explicitly stated.
- RL1 validator migration from SWIAT to RL1 Network is stated as intended, not confirmed complete.
- Swift’s 28 September operational status is an official operator statement; validator roles and final cash settlement remain unverified.
- The exact current execution clients for Fnality, Partior and Kinexys are not established by the historical EVM sources cited here.
- The original Bank Indonesia Project Garuda PDF binary is not archived in this repository; the official source URL and page-specific references are retained in the source register.
- The six individual package files are present on the canonical repository `main` branch; no ZIP archive is included.

16. Added an independent-review adjudication note covering Rayls auditor scope, AvaCloud EncryptedERC auditor assignment and Kaleido Project Garuda. Confirmed that the English BI report's event-subscription conclusion is printed p.37, while the Indonesian edition's conclusion is printed p.36; the differing page numbers are language-edition pagination, not conflicting findings. AvaCloud's pinned source evidence supports owner-controlled auditor assignment and registered public-key update per EncryptedERC instance; Oumla deployment settings remain unverified.
17. Added Source Register record KAL-024 for the Indonesian Project Garuda report edition and its page-number cross-reference. Added `publication/INDEPENDENT_REVIEW_ADJUDICATION_20261219.md` with evidence boundaries and publication-ready wording. The complete article draft remains outside the repository and was not modified in this commit.
