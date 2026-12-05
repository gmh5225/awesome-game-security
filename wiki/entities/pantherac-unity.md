---
title: PantherAC for Unity
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/mintyextremum__pantherac-unity.md
updated: 2026-12-05
confidence: medium
---

# PantherAC for Unity

**Unity Package Manager (UPM)** integration that connects **Windows x64** builds (Unity **2021.3+**, **Mono** or **IL2CPP**) to **PantherAC**, a **server-side** anti-cheat whose protection runs in an **external user-mode launcher** rather than as an embedded native plugin in the player. Pure **C#** exposes a **PantherAC** component and **PantherClient** that poll launcher status, surface refusal reasons, appeal codes, and help links, and raise **Violation** and **ProtectionLost** events when sessions fail or the launcher stops responding. The in-game runtime checks forbidden command-line switches, debugging and profiler environment variables, and traces of common mod loaders (**BepInEx**, **MelonLoader**, **Unity Doorstop**); the launcher performs machine attestation and binary integrity checks that the PantherAC server evaluates before allowing play. **Authoritative online enforcement** still belongs on the game server. (source: wiki/sources/descriptions/mintyextremum__pantherac-unity.md)

## Integration model

| Layer | Role |
|-------|------|
| External launcher | Machine attestation, binary integrity; server-evaluated session gates |
| PantherClient / component | Poll launcher; refusal reasons, appeal codes, violation events |
| Game server | Server-authoritative multiplayer decisions from relayed session state |

## Links

- Repo: https://github.com/mintyextremum/pantherac-unity

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[pantherac-godot]] · [[pantherac-unreal]] · [[bepinex]] · [[il2cpp]] · [[gamedev-anticheat]] · [[indie-anticheat]]