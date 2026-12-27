---
title: Nukkit-MOT Remove Anti-Cheat
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/898l__Nukkit-MOT-Remove-anti-cheat.md
updated: 2026-12-27
confidence: high
---

# Nukkit-MOT Remove Anti-Cheat

**Nukkit-MOT-Remove-anti-cheat** (`898l/Nukkit-MOT-Remove-anti-cheat`) is a customized, Java-based anarchy build of the Nukkit-MOT Minecraft Bedrock Edition server software designed to permanently disable all native anti-cheat mechanisms. It allows players on a server to use unrestricted client modifications without encountering corrections, setbacks, or kicks. (source: wiki/sources/descriptions/898l__Nukkit-MOT-Remove-anti-cheat.md)

## Core Modifications

- **Removal of Player Movement Validation:** Built-in checks for player speed, flying, and fall limits are disabled to bypass native server-side corrections.
- **Collision Constraints Bypass:** Native collision verification is removed, enabling noclip capabilities for connected clients.
- **Distance & Interaction Gating Disabled:** Limits on block breaking/placement distances, entity interaction reaches, and line-of-sight verifications are deactivated.

## Applications

Developed for environments that support complete client-side freedom, the modified server codebase is intended for:
- **Anarchy Gameplay:** Hosting servers with unrestricted cheating and custom clients.
- **Security Testing:** Studying client-to-server exploit behavior.
- **Exploit Research:** Rehearsing and auditing network packets under non-validating server conditions.

## Links

- Repo: https://github.com/898l/Nukkit-MOT-Remove-anti-cheat

## Related

[[overviews/anti-cheat]] · [[concepts/detector-operations]] · [[entities/cairn]]
