---
title: Amethyst (Among Us)
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/CN-SPPLAYER__Amethyst.md
updated: 2026-12-05
confidence: medium
---

# Amethyst (Among Us)

Client-side **BepInEx** mod for the IL2CPP edition of **Among Us** that combines host-oriented anti-cheat with lobby stability tools and quality-of-life UI tweaks. Written in C# for .NET 6, it applies Harmony-style patches across RPC traffic, game data messages, meetings, sabotage, and chat to block crash exploits, floods, door-spam cheats, spoofed meetings, and other disruptive behavior. Configurable RPC and spawn-flood guards, oversized packet filtering, known third-party mod client detection, join logging, and threshold-based kick or ban actions require host authority to enforce. Aimed at Among Us hosts who want practical cheat mitigation and researchers studying unofficial client mods implementing multiplayer game security on Unity IL2CPP networking. (source: wiki/sources/descriptions/CN-SPPLAYER__Amethyst.md)

Not to be confused with [[amethyst]] (NaySurGithub PowerNukkitX Bedrock prediction AC for Minecraft).

## Detection surfaces

- **Networking hooks** — Harmony patches on RPC traffic, game data messages, meetings, sabotage, and chat paths.
- **Abuse guards** — configurable RPC and spawn-flood limits; oversized packet filtering; crash/spoof/flood exploit blocking.
- **Client intelligence** — known third-party mod client detection; join logging for staff review.
- **Enforcement** — threshold-based kick or ban when the local player is host.

## Links

- Repo: https://github.com/CN-SPPLAYER/Amethyst

## Related

[[among-us-anti-cheat]] · [[au-anticheat]] · [[banmod]] · [[among-shield]] · [[among-us-3d-vr-anticheat]] · [[bepinex]] · [[il2cpp]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]