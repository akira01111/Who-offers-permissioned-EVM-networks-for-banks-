# CTS access-boundary collection record

- Run ID: `20261217T083745Z_cts_access_boundary`
- Collected in GitHub Codespaces signed in as: `akira2240`
- Target workspace repository remote: `https://github.com/akira01111/Who-offers-permissioned-EVM-networks-for-banks-`
- Evidence directory reported by terminal: `evidence/rayls/raw/20261217T083745Z_cts_access_boundary/`
- Collection result: SUCCESS
- Source files captured: 29 (10 governance listener + 19 relayer/CTS)
- SHA-256 hashes: 29 recorded in adjacent `SHA256SUMS`
- No RPC calls, deployment changes, or tests were performed by the collection script.

## Pinned upstream sources

| Repository | Commit |
|---|---|
| `raylsnetwork/rayls-sovereign-pnh-governance` | `2f2bf83ab08805e42c7d4f0f60cbb232572c6ac3` |
| `raylsnetwork/rayls-sovereign-relayer` | `b01b427de4cfc2ac66e75eba0d5070b73a3b137c` |

## Collection outcome

The terminal output confirms all 29 listed source files were copied into the Codespaces workspace and the SHA-256 command completed. The final `git status --short` showed:

```text
?? evidence/rayls/raw/20261217T083745Z_cts_access_boundary/
```

Therefore the evidence directory was still untracked at the time of collection. It had not yet been committed or pushed to the target repository. This record and the source-level findings are being recorded separately in the connected `akira01111` repository; the raw directory must still be synchronized from the secondary Codespace to make those source copies present in Git history.

## Integrity note

The hashes below were transcribed from the successful terminal output supplied for this run. Re-run `sha256sum -c SHA256SUMS` after the raw folder is committed/pushed to verify that the remote copy matches the collected files.
