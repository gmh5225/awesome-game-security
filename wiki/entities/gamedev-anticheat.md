---
title: GameDev Anti-Cheat
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/flasqueedits__gamedev-anticheat.md
updated: 2026-11-29
confidence: medium
---

# GameDev Anti-Cheat

Zero-dependency **Unity client reference toolkit** for detecting **BepInEx-based cheat plugins** and related tampering. The main runtime module drops into a Unity **Assets** folder with no extra packages or build references, then uses reflection to scan loaded BepInEx plugin GUIDs, suspicious files under `BepInEx/plugins`, **Harmony**-patched game methods, and abnormally high movement, god-mode, or progress-related field values. A **CheatIdWatcher** component logs known cheat plugin identifiers to a persistent watchlist and flags repeat detections; the separate **CheatIdFinder** .NET console tool extracts BepInEx-style GUIDs from DLLs, folders, and other binaries via assembly attributes and ASCII or UTF-16 string scanning. On detection the module can show a Windows warning and quit the game by default. Aimed at indie or educational **client-side hardening**, not competitive server-authoritative protection. (source: wiki/sources/descriptions/flasqueedits__gamedev-anticheat.md)

## Components

| Piece | Role |
|-------|------|
| Runtime module | In-game BepInEx/Harmony/heuristic scans; optional warning + exit |
| CheatIdWatcher | Persistent cheat-plugin ID watchlist |
| CheatIdFinder | Offline GUID extraction CLI for DLLs and folders |

## Links

- Repo: https://github.com/flasqueedits/gamedev-anticheat

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[bepinex]] · [[indie-anticheat]] · [[struct-entropy]] · [[anticheat-lab-senolbasyigit]] · [[game-release-guard]] · [[peak-mode-anticheat-sentinel]] · [[au-anticheat]]