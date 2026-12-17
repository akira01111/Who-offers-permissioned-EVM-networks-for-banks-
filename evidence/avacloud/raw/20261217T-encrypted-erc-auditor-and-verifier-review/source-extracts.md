# AvaCloud Encrypted ERC — designated auditor and verifier-key assurance review

**Review date:** 2026-12-17  
**Upstream repository:** ava-labs/EncryptedERC  
**Pinned main commit:** 8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1 (2026-08-31)  
**Scope:** current public Encrypted ERC documentation and source; not a named Oumla deployment audit.

## AVA-022 — What is Encrypted ERC?
URL: https://docs.avacloud.io/encrypted-erc/getting-started/what-is-encrypted-erc

AvaCloud documentation describes Encrypted ERC as a privacy-focused ERC-20-like implementation that hides transfer amounts and user balances while retaining correctness proofs. It says designated regulatory authorities can review transaction details through auditor keys.

## AVA-023 — Encrypted ERC transfer operation
URL: https://docs.avacloud.io/encrypted-erc/architecture/transfer-operation

The documented transfer has three participants: sender, receiver and auditor. A ZK circuit checks the sender's sufficiency and identity without revealing the balance. The transfer creates encrypted amounts for sender and receiver and a separate encrypted summary for the auditor. Documentation says only the parties and the authorized auditor can see amounts and balances; public observers see that a transfer occurred between two addresses.

This is the product's generic protocol documentation, not proof that a specific Oumla chain uses a particular deployed version or auditor key.

## AVA-024 — Encrypted ERC contract source at pinned commit

Repository:
https://github.com/ava-labs/EncryptedERC/tree/8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1

Pinned files and blob IDs:
- contracts/auditor/AuditorManager.sol — 9b7d74aeaf9bccff576e5f9c6f83209ebf020994
- contracts/EncryptedERC.sol — 6344e36a2bf46ee4e635532322e354e9c4f60267
- circom/transfer.circom — b7d21bdec01f665327b28dff0ab7d8f4f284420d
- test/helpers.ts — a1a69f97af0c140b650d8c18c4195e1037a35f93
- scripts/deploy-standalone.ts — d8ecd48333f1e6400f90ea63981fc0389f23b586
- scripts/deploy-converter.ts — 267e6257d56da774be7c249bece940347fed9310
- hardhat.config.ts — 61f1892f9882e59804c2f516ed21344e4e3128f5
- .github/workflows/ci.yml — 67210f4aa0a185f5d6ed5ddb6a93f8648185d9d7
- README.md — 585b054e6f38f6bcd6c218d9c288c8938d777018

### Auditor assignment and scope — direct source observations

In AuditorManager.sol:
- Each EncryptedERC instance stores one auditor address and one auditorPublicKey.
- _updateAuditor replaces the current address/public key and emits AuditorChanged(oldAuditor,newAuditor).
- The public state is a single current auditor pair, not a list of independent auditors.

In EncryptedERC.sol:
- setAuditorPublicKey(user) is external onlyOwner onlyIfUserRegistered(user).
- It reads the registered user's public key and updates the contract's auditor address/key.
- Transfer/mint/burn/withdraw paths require an auditor to be set.
- The transfer path validates that the auditor public key in the proof matches the contract's current auditor public key.

In transfer.circom:
- The transfer circuit receives AuditorPublicKey and AuditorPCT as inputs.
- It checks the auditor PCT contains the transferred value and is encrypted using the auditor public key.

### Narrow conclusion

At this pinned source revision, the generic Encrypted ERC pattern is **one current designated auditor per EncryptedERC contract instance**. The contract owner chooses a registered user as auditor and may update that assignment. The protocol creates an auditor-encrypted transaction summary for transfers. This is materially different from Rayls' default Private Network operator-wide view key.

The auditor scope is contract/token-instance-level in the inspected state model. The source does not show a single global auditor over an entire Avalanche L1. Multiple token contracts could have separate auditor assignments, but actual Oumla deployment arrangements are not known.

### Important deployment questions

- Who owns each deployed EncryptedERC instance, and who can call setAuditorPublicKey?
- Which regulator entity/address is assigned as auditor on each Oumla token contract?
- Is the auditor key per token/contract, per institution, or shared across a group of contracts?
- How are auditor private keys held, rotated and recovered?
- When the auditor rotates, what happens to historical auditor ciphertexts encrypted to the previous public key? The reviewed source emits the old/new auditor addresses but does not establish an off-chain historical-key retention/transfer arrangement.
- Are all Oumla business workflows using this Encrypted ERC instance, or only some token contracts?

## AVA-025 — Verifier-key and trusted-setup assurance concern at the pinned repository commit

Source repository commit:
https://github.com/ava-labs/EncryptedERC/commit/8dc98cd4d63ad3aa6d86b70b8f4bbcd70f1e8be1

The commit message dated 2026-08-31 records a security/crypto review and says:
- A prior setup configured zero phase-2 contributions, making the phase-2 trapdoor unsafely known (delta=1). The commit says proofs could then be forged from public data, and that the production keys had to be regenerated through a multi-party ceremony and public beacon.
- The keys generated during this remediation used one contribution, which the commit itself says does **not** make them trustworthy; production keys should come from a multi-party ceremony and published transcript.
- A verifier-consistency check was added because all five committed production verifier keys were stale against the updated circuit source.
- The CI check that would fail the build for delta=1 or stale production verifier keys was later reverted in the same commit history.
- The deployment scripts deploy-standalone.ts and deploy-converter.ts call deployVerifiers(deployer, true), which selects the contracts/prod verifier factories.
- The current hardhat.config.ts sets Groth16 setup contributions: 1.
- The current CI workflow runs coverage and lint; the inspected workflow does not run a production-verifier/circuit consistency check.

This is a material source-repository assurance gap. It is not evidence that a deployed Oumla chain uses affected verifier contracts. The public Oumla case study does not identify deployed EncryptedERC/verifier contract addresses, bytecode, verifier version or trusted-setup transcript.

## Evidence limits

- No tests were run in this review.
- No contract was deployed or queried.
- No on-chain verifier bytecode was matched to these source files.
- No Oumla token contract address, auditor state, verifier contract address or trusted-setup transcript was available.
- README security-audit badges and audit PDFs are present in the repository, but the audit PDFs were not accessible through the document viewer in this pass; therefore this review makes no claim about their scope, dates or whether they cover commit 8dc98cd.
- These findings concern the public Encrypted ERC repository and must not be generalised as confirmed defects in a named production deployment.
