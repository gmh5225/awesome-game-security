---
title: PantherAC for Godot
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/mintyextremum__pantherac-godot.md
updated: 2026-12-04
confidence: medium
---

# PantherAC for Godot

**Godot 4 editor plugin and autoload** that wires exported Windows x64 PC builds into the **PantherAC** commercial server-side anti-cheat through an **external user-mode launcher**, without GDExtensions or other native code inside the game project. Pure **GDScript** polls a launcher-written status file for session protection state, server verdicts (allow, kick, ban), trust scores, structured error codes, appeal codes, and signals when violations occur or protection is lost. The add-on can force relaunch via the launcher, flag forbidden engine command-line switches and `override.cfg` tampering, and help gate in-game UI while documenting that **authoritative online enforcement still belongs on the game server**. Heavy integrity work—Secure Boot, TPM attestation, build hashes, runtime memory and injection monitoring—runs in the launcher stack outside the engine. (source: wiki/sources/descriptions/mintyextremum__pantherac-godot.md)

## Integration model

| Layer | Role |
|-------|------|
| External launcher | TPM/Secure Boot attestation, build integrity, memory/injection monitoring |
| Status file IPC | GDScript autoload reads launcher-written session state |
| In-engine autoload | Verdicts, trust scores, UI gating, relaunch prompts, tamper hints |

## Links

- Repo: https://github.com/mintyextremum/pantherac-godot

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[pantherac-unity]] · [[pantherac-unreal]] · [[void-engine]] · [[gamespice-anticheat]] · [[rearguard]] · [[guard-game]] · [[godot]]