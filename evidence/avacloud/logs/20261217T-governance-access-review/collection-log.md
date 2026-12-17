# Collection log — AvaCloud governance/access review

Date: 2026-12-17  
Run: `20261217T-governance-access-review`

Sources reviewed:
- AVA-009: Avalanche Evergreen product/architecture page.
- AVA-016: AvaCloud Organization Management portal guide.
- AVA-017: AvaCloud Add/Remove Validator portal guide.
- AVA-010: Avalanche L1 EVM customization and AllowList documentation.
- AVA-003: AvaCloud Private L1 documentation.

Review actions:
- Separated portal account roles from the L1 Operator/Admin and on-chain precompile roles.
- Reviewed EVM transaction and contract-deployer allowlists and their separate precompile scopes.
- Reviewed validator Manager ownership prerequisite and the support requirement for removing original-set validators.
- Reconciled Evergreen's default validator-level visibility statement with Private L1's network-level privacy controls.

No Oumla tenant, live L1, account, wallet, RPC endpoint or validator configuration was accessed. No RPC calls, tests, or deployment mutations were performed.

The source extract file is a curated set of observations and limitations; full page payloads were not downloaded into this run. All product-specific statements remain attributed to official Avalanche/AvaCloud documentation unless independently supported elsewhere.
