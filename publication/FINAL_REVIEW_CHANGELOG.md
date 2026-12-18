# Final review — change log

Research cut-off: 18 December 2026

1. Preserved the richer source findings already present in the canonical repository instead of replacing them with the shorter Grok matrix.
2. Rebuilt the public comparison matrix with evidence classifications separated from deployment-context labels.
3. Removed non-public operational-security implementation findings from the public comparison matrix; retained only deployment-neutral architecture descriptions and public evidence boundaries.
4. Removed non-deployment-specific repository security-review material from the public comparison. The public table retains only the generic EncryptedERC auditor model and its deployment-specific unknowns.
5. Corrected Bank Indonesia Project Garuda participant count: Figure 24 shows Bank Indonesia plus Bank 1, Bank 2 and Bank 3 — four entities total and three participant bank node groups. Removed the unsupported “more than ten banks” claim.
6. Clarified that BI’s PDM/mTLS and event-subscription privacy limitation is specific to its 2024 PoC; references are to Appendix C / printed pp. 35–37.
7. Added direct Kaleido links for BAF and pricing, Avalanche precompile documentation, current Rayls architecture/privacy documentation, direct Swift March and September 2026 updates, the historical Fnality Besu statement, BIS Project Dunbar, the Partior/Deutsche Bank milestone and Kinexys’s 2024 whitepaper (printed p.12).
8. Corrected the Swift chronology: 30 March 2026 is the MVP/Besu announcement; 28 September 2026 is the later report that most of the 17 first-mover banks had used the ledger.
9. Table 2 explicitly distinguishes historic EVM prototype/product evidence from current production-client status for Fnality, Partior and Kinexys.
10. Table 3 now uses one taxonomy for evidence classification and a separate taxonomy for deployment/evidence context, including source-inspection and customer-case-study context labels used by the matrix.
11. The public evidence map now links directly to the Oumla/ICMA and generic EncryptedERC auditor sources.
12. The three companion tables remain separate files. The article draft is not included in this package and remains outside the repository.

## Outstanding limits

- Bank-specific configuration for Rayls, Kaleido and Oumla is not independently verified unless explicitly stated.
- RL1 validator migration from SWIAT to RL1 Network is stated as intended, not confirmed complete.
- Swift’s 28 September operational status is an official operator statement; validator roles and final cash settlement remain unverified.
- The exact current execution clients for Fnality, Partior and Kinexys are not established by the historical EVM sources cited here.
- This package has not been pushed to GitHub.