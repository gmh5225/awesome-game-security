---
title: movecheck
kind: entity
topics: [anti-cheat, game-network]
sources:
  - wiki/sources/descriptions/amandykovxd__movecheck.md
updated: 2026-12-11
confidence: high
---

# movecheck

**movecheck** is a lightweight, server-side movement, clock speedhack, and action-rate validation library designed for multiplayer games (source: wiki/sources/descriptions/amandykovxd__movecheck.md). Written in plain **C99**, the library is engine-agnostic, fuzzed, deterministic, and fully allocation-free (no heap allocations or external dependencies beyond the standard math library).

Designed primarily for multiplayer game servers, its main use case is server-side anti-cheat validation to prevent malicious player movements (e.g., speedhacks, teleportation) and rapid action spam.

## Core Checkers

`movecheck` provides three independent, specialized validation checkers:

| Checker | Algorithm / Method | Target Detection |
|---------|---------------------|------------------|
| **Clock/Timing Checker** | Time difference vs clock-drift tolerance | Detects speedhacks, client timing manipulation, and severe clock drift |
| **Movement Checker** | Per-state physical limits (speed, acceleration) | Validates displacement, velocity limits, and acceleration across custom game states |
| **Action Rate Checker** | Generic Cell Rate Algorithm (GCRA) | Verifies action frequencies (e.g., fire-rate limit, skill usage) to block rapid action spam |

## Key Characteristics

- **Zero Allocations:** Performs no dynamic memory allocation (`malloc`/`free`), making it extremely fast, predictable, and suitable for high-tickrate game servers.
- **Engine-Agnostic:** Can be integrated into any custom game engine, dedicated server, or network stack (e.g., Unreal Engine, Unity, Source, Godot, or standalone C/C++ backends).
- **Fuzzed:** Actively fuzzed to ensure robustness against malformed input or boundary values sent by malicious clients.
- **Deterministic:** Ensures identical timing/movement validation outcomes across different host architectures given the same inputs.

## Positioning

Listed under **Anti Cheat > Open Source Anti Cheat System** / **game-network**. It offers a clean-room C99 implementation of core movement and timing enforcement, complementing other server-side movement and state validation projects like [[dot-server-security]], [[gtag-anti-enhancement]], or [[strictly]].

## Links

- Repo: https://github.com/amandykovxd/movecheck

## Related

[[overviews/anti-cheat]] · [[overviews/game-network]] · [[concepts/detector-operations]] · [[concepts/input-provenance]]
