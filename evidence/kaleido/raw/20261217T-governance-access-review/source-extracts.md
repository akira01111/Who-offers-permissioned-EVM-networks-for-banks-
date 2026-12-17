# Kaleido governance and access-control review — source extracts

**Review date:** 2026-12-17  
**Scope:** Kaleido Permissioned Chains / managed Besu infrastructure. This is a focused source review, not a customer deployment audit.

## KAL-004 — Permissioned Chains product page
URL: https://www.kaleido.io/product/permissioned-chains

The current product page lists native support for Hyperledger Besu, Hyperledger Fabric, Corda and Quorum. Besu is the EVM-compatible option relevant to this research. It describes deployment across public cloud, hybrid environments and self-hosted on-premise nodes.

The page describes built-in member management: existing members can vote on new participants, manage organizations and enforce access controls. It positions these features as consortium governance rather than a single network creator unilaterally controlling membership.

**Limit:** this is a vendor product description. It does not specify the voting quorum, ballot mechanics, whether voting is recorded on-chain, or what a particular customer consortium enabled.

## KAL-006 — Kaleido Platform API Reference
URL: https://api.kaleido.io/platform.html

The API reference describes administrative lifecycle APIs for consortia, environments, nodes and services. It says most resources are scoped to the organization associated with the authenticated user; consortia and environments can support decentralized governance. It also says no single participant can delete a decentralized consortium until all but one participants have left, and no single participant can delete a decentralized environment until all but one participants have removed their resources.

The consortium membership schema includes a `permissions` object. Example permission fields include:
- `manage_envs`
- `invite_orgs`
- `create_signers`
- `multiple_members`

The invitation API describes lifecycle states including sent, accepted, declined, revoked and expired. The membership API exposes active, inactive and deleted states.

**Limit:** the API reference documents platform object permissions and governance constraints, but it does not fully specify the member-vote algorithm, quorum, appeal process, or whether membership votes are implemented as on-chain transactions. API schemas are not proof of a particular customer's live policy.

## KAL-007 — Kaleido Chain Infrastructure: Managing Enterprise Blockchain Networks
URL: https://www.kaleido.io/blockchain-blog/kaleido-chain-infrastructure  
Published: 2026-03-20

This Kaleido technical article describes:
- An EVM Gateway in front of node clusters that authenticates applications and enforces permissions on RPC calls, while also load-balancing traffic.
- Automated genesis creation, peer discovery and node provisioning for permissioned networks.
- Configurable IBFT 2.0 and QBFT consensus for Besu permissioned networks.
- Platform management of node lifecycle, protocol patching, restarts and planned upgrades.
- Multi-cloud and multi-region placement, with different consortium members able to run validator or participant nodes in separate clouds or on-premise.

**Important distinction:** EVM Gateway authentication and RPC-method permissions are an API/control-plane access layer. They are not, by themselves, evidence of an EVM-level transaction-sender allowlist or selective transaction-payload privacy.

**Limit:** this is a vendor-authored technical description. It does not establish the exact RPC policy, validator admission policy, administrator key custody or node operation model for a named bank deployment.

## Working interpretation

Kaleido's permissioning model has at least three separate layers in the reviewed material:
1. Consortium membership governance — approval/voting for new organizations.
2. Platform organization permissions — delegated rights for environments, invitations, signers and resource management.
3. RPC/API access — EVM Gateway authentication and method permissions.

The current source set does not establish that these are interchangeable with protocol-level address allowlists, nor does it establish a standard transaction auditor or regulator-access model. Keep deployment-specific governance and privacy configuration open.
