---
title: OpenAllies
kind: entity
topics: [game-engine, reverse-engineering]
sources:
  - wiki/sources/descriptions/haskbasirat__OpenAllies.md
updated: 2026-12-31
confidence: medium
---

# OpenAllies

**OpenAllies** ([haskbasirat/OpenAllies](https://github.com/haskbasirat/OpenAllies)) is a work-in-progress **Rust reimplementation** of the engine behind TimeGate's *Axis & Allies* (2004), a World War II real-time strategy game. It runs on a [[bevy|Bevy]]-based client and requires the original game files. It is listed under README Game Engine > Source. (source: wiki/sources/descriptions/haskbasirat__OpenAllies.md)

## Components

| Component | Scope |
|-----------|-------|
| Simulation crates | Combat, morale, economy and supply, pathfinding, unit and strategic AI, map triggers, random map generation, and the turn-based campaign layer |
| Data formats | RWD archives, Gamebryo NIF models, TGI definitions, and Bink video |
| Client and tools | Bevy-based client, map editor, launcher, and updater |
| Multiplayer | Lockstep networking |
| Analysis tooling | Python scripts for disassembly and analysis of the original executable |

(source: wiki/sources/descriptions/haskbasirat__OpenAllies.md)

## Reverse engineering and parity checks

Gameplay behavior is recovered by reverse engineering the original executable. The project checks the result with:

- Extensive parity tests.
- Unicorn emulation, named in the README entry as a verification method.
- Comparisons against original replays.
- Arithmetic that mirrors the original x87 floating-point behavior.

(source: wiki/sources/descriptions/haskbasirat__OpenAllies.md)

Replaying recorded games and running lockstep multiplayer both depend on the simulation producing the same results from the same inputs, so small arithmetic differences matter here. The summary gives no test coverage or accuracy figures and does not say which systems are complete. Check whether a given routine is covered by a parity test before citing the Rust code as original behavior; see [[binary-evidence]] and [[static-runtime-evidence]].

## Research use

OpenAllies is aimed at players who want to run the game on a modern engine and at developers interested in game preservation, engine reverse engineering, and faithful simulation reimplementation. (source: wiki/sources/descriptions/haskbasirat__OpenAllies.md)

## Positioning

[[open-work-work]] is a comparable real-time strategy engine recreation, written in C for *Warcraft III*, with its own map editor and multiplayer. [[drig-race-driver]] and [[redsf]] are other Rust engine reimplementations measured against the original game. [[gta-sa-unreal]] also uses Unicorn to check reimplemented logic against original code, and [[xsharp]] applies replay-based parity research to a console trilogy. [[resettlered4]] takes a different route for a classic strategy game by statically recompiling the original code.

## Related

[[overviews/game-engine]] · [[overviews/reverse-engineering]] · [[binary-evidence]] · [[static-runtime-evidence]] · [[bevy]] · [[open-work-work]] · [[drig-race-driver]] · [[redsf]] · [[gta-sa-unreal]] · [[xsharp]] · [[resettlered4]]

## Links

- Repo: https://github.com/haskbasirat/OpenAllies
