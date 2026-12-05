---
title: PantherAC for Unreal Engine
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/mintyextremum__pantherac-unreal.md
updated: 2026-12-05
confidence: medium
---

# PantherAC for Unreal Engine

**Unreal Engine 5 runtime plugin** (C++) that connects a **packaged Windows** game client to the **PantherAC** user-mode anti-cheat **launcher and server**, without embedding a kernel driver or third-party AC SDK in the shipping binary. A **game instance subsystem** polls launcher status and exposes protection mode, allow/kick verdicts, trust scores, error codes, player hints, and support appeal codes to **C++ and Blueprint**. The plugin can enforce **launcher-only startup**, relaunch through the external launcher, and locally flag forbidden Unreal command-line switches plus mod-loader traces (e.g. **UE4SS**, extra `.pak` folders). **TPM attestation**, **pak integrity**, and broader telemetry are evaluated in the launcher stack; the game relays session identifiers for **server-authoritative** multiplayer decisions. (source: wiki/sources/descriptions/mintyextremum__pantherac-unreal.md)

## Integration model

| Layer | Role |
|-------|------|
| External launcher | TPM attestation, pak/build integrity, telemetry; session verdicts |
| Game instance subsystem | Poll launcher status; Blueprint/C++ API for UI gating and hints |
| Game server | Authoritative enforcement from relayed session identifiers |

## Links

- Repo: https://github.com/mintyextremum/pantherac-unreal

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[pantherac-godot]] · [[pantherac-unity]] · [[unreal-object-model]] · [[unreal-engine]] · [[re-ue4ss]]