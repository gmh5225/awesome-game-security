---
title: Stub AntiCheat
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/puuzkay-max__StubAnticheat.md
updated: 2026-12-04
confidence: medium
---

# Stub AntiCheat

**StubAnticheat** (puuzkay-max/StubAnticheat) is a GPL-3.0 rebranded multi-version port of DiffuseHyperion’s **InertiaAntiCheat** for modded **Minecraft** multiplayer. Server and client install as **Fabric** mods on **1.21.11** and the **26.x** line, plus a **Forge** build for **1.12.2**, sharing **TOML** policy across ports. At login the server runs an encrypted challenge (**RSA** key exchange, **AES**-sealed chunks), then ingests mod metadata through data/name/id transfer adapters and enforces per-mod blacklist or whitelist rules and grouped modpack hashes (**MD5**, **SHA1**, **SHA256**). Operators reject clients without the AC mod, block disallowed mods, optionally advertise AC status in server-list MOTD, and grant permission-based bypass for trusted players. Implementation uses **Mixin** hooks and custom networking packets. (source: wiki/sources/descriptions/puuzkay-max__StubAnticheat.md)

## Verification stack

- **Login-phase E2EE mod transfer** — RSA + per-chunk AES before play; mod list not sent in plain login traffic.
- **Flexible mod identity adapters** — data, name, or id transfer paths for heterogeneous modded clients.
- **Policy modes** — individual blacklist/whitelist entries plus group modpack hash enforcement.

## Positioning

Same operational niche as cross-loader modpack verification such as [[fiw-anticheat]] and hash-whitelist mods such as [[faircount]], but centered on the InertiaAntiCheat lineage and explicit legacy **1.12.2 Forge** coverage alongside modern Fabric ports. Complements gameplay heuristic server plugins indexed by [[minecraft-anticheat-list]] rather than replacing packet-movement AC such as [[dakotaac]].

## Links

- Repo: https://github.com/puuzkay-max/StubAnticheat

## Related

[[fiw-anticheat]] · [[faircount]] · [[seiun-ac]] · [[the-dreamers-guards]] · [[minecraft-anticheat-list]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]