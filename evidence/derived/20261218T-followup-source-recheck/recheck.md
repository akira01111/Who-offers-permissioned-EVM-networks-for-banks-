# Follow-up source recheck — Rayls and RL1

**Date:** 2026-12-18  
**Branch:** `research/kaleido-evidence-integration-2026-12-18`

## Rayls — current product topology

Reviewed:
- https://docs.rayls.com/docs/rayls-high-level-architecture
- https://docs.rayls.com/docs/rayls-private-networks

The current high-level documentation describes three interoperable environments with different permission models:

- **Rayls Sovereign:** private EVM chain run by one institution.
- **Rayls Private Network:** permissioned shared network connecting multiple Sovereign chains.
- **Rayls Public Chain:** permissionless EVM Layer 1.

The current Private Network component documentation states:
- Each institution runs its own Sovereign chain with an Axyl node, private relayer and CTS/key service.
- The Private Network operator runs the central Hyperledger Besu Hub and governance services.
- The operator can decrypt cross-chain messages and Enygma transfers, but activity confined to an institution's Sovereign chain remains within that chain.

The high-level architecture page states that Sovereign adopted Axyl with Reth in July 2026, replacing the earlier Geth/Clique execution/consensus arrangement, while the Private Network Hub continues to run Besu PoA.

**Evidence classification:** OFFICIAL_CLAIM / PRODUCT_ARCHITECTURE_DOCUMENTED.  
**Boundary:** This is the documented product/reference architecture. It does not establish that Núclea or another named customer runs this exact release, topology, client configuration or validator setup.

Finding: `RAYLS-F022`. Sources: `RAYLS-024`, `RAYLS-063`.

## RL1 — current members and validator location

Reviewed:
- https://www.rl1.network/

The current public page lists 11 cooperative members and eight validators. Its footnote explicitly says the listed validators are currently on the SWIAT Network and that migration to the RL1 Network is intended. SWIAT GmbH appears among technical operators. NatWest is marked as joining soon.

**Evidence classification:** OFFICIAL_CLAIM / CURRENT_ROSTER.  
**Boundary:** Do not state that eight validators are already operating on RL1 Network. The current public evidence distinguishes the cooperative's members, validator operators and technical operator. It does not supply a complete validator migration record or node-level deployment audit.

Finding: `RL1-F002`. Source: `RL1-002`.

## Other previously recorded findings checked for duplication

The repository already contains and preserves:
- `RAYLS-F013`: customer-side and provider-hosted attribution for Núclea/Rayls; metrics remain attributed and on-chain verification is open.
- `RAYLS-F020` and `RAYLS-F021`: public Enygma Institutional package/demo distinctions and limitations.
- `KAL-F016`–`KAL-F023`: Bank Indonesia PoC, BAF, historical Tether design and Kaleido plan-feature limits.
- `AVA-F014`–`AVA-F019`: ICMA POC classification, Oumla claims, EncryptedERC auditor implementation and verifier-key assurance concern.
- `SWIFT-F001`: Besu/EVM architecture, Swift operator role, reported early-adopter use and settlement boundary.
- `SWIAT-F001`, `RL1-F001`, `FNL-F001/F002`, `PARTIOR-F001/F002`, and `KIN-F001`: additional network/operator classifications.

No new copy of these findings was created.
