---
title: Obscura (DayZ)
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/adelasia__obscura.md
updated: 2026-12-16
confidence: high
---

# Obscura (DayZ)

**Obscura** is an open-source anti-cheat mod for **DayZ** that counters texture **level of detail (LOD) bias** tweaks used by players to make grass and other ground cover disappear. (source: wiki/sources/descriptions/adelasia__obscura.md)

## Mechanisms

Unlike traditional intrusive anti-cheats that scan processes or ban players, Obscura acts as a passive, client-side visual barrier:
- **Fullscreen Overlay:** It maintains a fullscreen client-side overlay using custom DayZ user interface layouts.
- **LOD Bias Countermeasure:** The overlay remains completely invisible under default, legitimate texture LOD bias settings, but turns solid white when coarse, low-detail texture mipmaps are forced.
- **Evasion Backfire:** When cheaters attempt to abuse graphic driver settings or config tweaks to flatten the terrain's LOD and remove foliage, the overlay renders them completely blind, neutralizing the tactical advantage of the exploit.
- **Enforce Script Integration:** The mod is written in **Enforce Script** alongside custom DayZ UI layouts (`.layout`, `.imageset`, and `.edds` textures), integrating directly into the DayZ/Enfusion engine without needing external binaries.

This tool is designed for DayZ server administrators to secure their environments against visual exploits without relying on client-side bans or server-side telemetry reports.

## Links

- Repo: https://github.com/adelasia/obscura

## Related

[[overviews/anti-cheat]] · [[battleye]] · [[dayz-mcp]] · [[dayz-server-battleye-remover]] · [[dayz-cheat]] · [[external-dayz-cheat]] · [[dayzzz]] · [[hirschgang-ware]] · [[dayz-esp]]
