# Research tools

Store actual scripts used to retrieve, parse, and verify evidence.

## Layout
- `collect/<provider>/` — provider-specific retrieval scripts.
- `parse/` — parsers and normalization scripts.
- `verify/` — integrity checks, reproducibility tests, and contract verifiers.

Each script must document purpose, provider, runtime/dependencies, inputs/endpoints, outputs, exact invocation, expected output, failure conditions, and whether it is read-only.

Preserve scripts as used. If a script changes, retain the version/commit used for each run. Store run output under `evidence/<provider>/...`, not beside reusable scripts.
