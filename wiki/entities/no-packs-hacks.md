---
title: No Packs Hacks
kind: entity
topics: [game-hacking]
sources:
  - wiki/sources/descriptions/imoody1__No-Packs-Hacks.md
updated: 2026-12-05
confidence: medium
---

# No Packs Hacks

**No Packs Hacks** (imoody1/No-Packs-Hacks) is a **client-side Fabric mod for Minecraft Java Edition** (**26.3**) that screens **server-pushed** and **manually installed** resource packs before the vanilla client loads or parses them. It intercepts mandatory pack offers early and shows a confirmation UI with server identity, download host, resolved IP classification, archive size, and **SHA-1**. Accepted downloads use hardened **HTTPS** with DNS rebinding checks, redirect validation, and size caps. Zip archives are scanned in place for **path traversal**, **zip bombs**, and blocklisted hashes, with extra rules for **TrueType/OpenType fonts** as a common abuse vector. Packs placed in the local resource-packs folder get the same checks with UI warnings, optional font stripping or blocking, in-game configuration, and a log of declined attempts. Built with **Java**, **Fabric Mixins**, and **Maven** for players and researchers mitigating malicious server resource-pack attacks in multiplayer. (source: wiki/sources/descriptions/imoody1__No-Packs-Hacks.md)

## Links

- Repo: https://github.com/imoody1/No-Packs-Hacks

## Related

[[overviews/game-hacking]] · [[overviews/anti-cheat]] · [[faircount]] · [[seiun-ac]] · [[katapult-anticheat]] · [[minecraft-anticheat-list]]