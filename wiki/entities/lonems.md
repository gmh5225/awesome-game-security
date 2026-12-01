---
title: LoneMS
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/Bratah123__LoneMS.md
updated: 2026-12-01
confidence: medium
---

# LoneMS

**C++ MapleStory private-server emulator** targeting **GMS 162.4** (Bratah123): CMake build; asynchronous TCP networking with packet dispatch, cryptography, and client version handling; login, channel, and chat services plus in-world combat, skills (many jobs), quests, bosses, cash shop, economy, guilds, and social systems; server-side **anti-macro** handling; **TOML** game data, **WZ** asset loading, and **Luau** scripting for NPCs, portals, and events; **MariaDB** persistence; README notes **client authhook**. Audience: private-server developers and researchers studying MapleStory server architecture, scripted content pipelines, and client–server protocol structure—not official-client AC bypass. (source: wiki/sources/descriptions/Bratah123__LoneMS.md)

README lane: **Private Server-GMS-162.4**; from the same author as [[electronms]] (KMS-316 Java stack), [[spirit-ida-plugin]] (MapleStory IDA packet tooling), and [[spirit-ptcgo]] (PTCGO private server).

## Links

- Repo: https://github.com/Bratah123/LoneMS (README tag: Private Server-GMS-162.4 C++; Luau scripting, MariaDB, client authhook)

## Related

[[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[electronms]] · [[spirit-ida-plugin]] · [[maple-research]] · [[maplestory-v83-maplestory-cpp]]