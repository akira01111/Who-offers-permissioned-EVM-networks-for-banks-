# Evidence archive

The repository must preserve original evidence and all reproducible artifacts, not only summaries.

## Provider layout
```text
evidence/
  rayls/{raw,derived,logs,screenshots}/<run-id>/
  kaleido/{raw,derived,logs,screenshots}/<run-id>/
  avacloud/{raw,derived,logs,screenshots}/<run-id>/
```

## Artifact placement
- **raw:** original JSON/API/RPC responses, downloaded PDFs, source files, ABIs, contract code, and unmodified captures.
- **derived:** parsed JSON, CSV tables, normalized outputs, and calculations.
- **logs:** exact Python/Bash commands, stdout, stderr, exit code, request status, environment and dependency versions.
- **screenshots:** screenshots with source URL, timestamp, and context.

Reusable scripts belong in `tools/`; preserve the exact script version or commit used for each run in its manifest/log.

## Required per run
A unique UTC run ID, `manifest.json`, source URL/access time, exact collection method and command, raw artifacts, derived outputs where applicable, SHA-256 hashes, and limitations/errors.

Never overwrite raw evidence. A new retrieval creates a new run directory.
