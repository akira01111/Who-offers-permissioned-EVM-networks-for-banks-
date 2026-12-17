# Research methodology

## Evidence principles
Preserve the path from original source to final claim. A summary is never a substitute for raw evidence.

For every collection run, record:
- source URL and access timestamp in UTC;
- provider/product and research question;
- original artifact or raw response;
- exact script, command, request, and tool;
- stdout, stderr, HTTP/RPC status, and runtime details;
- SHA-256 for collected files;
- parsing/normalization scripts;
- errors, missing fields, and limitations.

Do not modify raw artifacts after collection. A re-fetch is a new run.

## Evidence layers
1. **Source discovery** — locate primary, technical, and institutional sources.
2. **Raw capture** — preserve original PDF, HTML/text, JSON/API/RPC response, source file, or screenshot.
3. **Normalization** — parse into CSV/JSON without overwriting raw data.
4. **Verification** — reproduce calculations, inspect code/state, compare fields, or verify hashes.
5. **Finding record** — state what is established, by which artifacts, and what is not established.
6. **Adjudication** — classify the claim and decide whether it can enter the article.

## Per-run layout
```text
evidence/<provider>/raw/<run-id>/
evidence/<provider>/derived/<run-id>/
evidence/<provider>/logs/<run-id>/
evidence/<provider>/screenshots/<run-id>/
```
- `raw/`: unmodified PDFs, source files, JSON/API/RPC responses, ABIs, contract code, and original captures.
- `derived/`: normalized CSV/JSON, extracted tables, and calculations.
- `logs/`: exact commands, request details, environment, stdout/stderr, exit code.
- `screenshots/`: dated screenshots with URL and context.

Reusable scripts belong in `tools/collect/<provider>/`; parsers in `tools/parse/`; validators in `tools/verify/`. Preserve the exact script version/commit used for each run.

## Manifest
Every run needs `manifest.json` based on `evidence/MANIFEST_TEMPLATE.json`: run ID, UTC timestamp, provider/product, source URL/type, method, script/version, command/request, runtime versions, parameters, artifacts, hashes, status, errors, limitations.

## Finding records
Every material claim needs a record using `research/FINDING_TEMPLATE.md` and an entry in `research/FINDINGS_REGISTER.csv`. Include claim, classification, provider/product, source IDs, artifact paths, method, result, what it proves, what it does not prove, limitations, confidence rationale, review status.

## Independent verification
Preferred checks include deployed contract/source inspection, chain ID, address, runtime code, ABI, roles, events and relevant state; RPC request/response capture; reproducible Python/Bash verifier; stdout/stderr and machine-readable audit report.

Do not say a check passed unless it was actually performed in this research run.

## Cross-provider comparison
Compare EVM basis, deployment model, validator/node control, participant/account permissioning, governance/operator responsibility, privacy/data visibility, auditor/regulator access, institutional evidence/status, dependencies, and unknowns. Use `UNKNOWN` when comparable evidence is absent.

## Reproducibility
Keep raw artifacts immutable; hash files with SHA-256; record tool/runtime versions; use deterministic run IDs; preserve changed re-fetches as new runs; never commit credentials, private keys, API keys, access tokens, or sensitive personal information.
