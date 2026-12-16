---
title: PokeXGames Anti-Cheat Analysis
kind: entity
topics: [anti-cheat, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/LordeTyrael__PokeXGamesAntiCheatAnalysis.md
updated: 2026-12-16
confidence: medium
---

# PokeXGames Anti-Cheat Analysis

**PokeXGames Anti-Cheat Analysis** (LordeTyrael/PokeXGamesAntiCheatAnalysis) is a security audit and client-side anti-cheat analysis of the PokeXGames game client, which is an OTClient-based PokeTibia binary. (source: wiki/sources/descriptions/LordeTyrael__PokeXGamesAntiCheatAnalysis.md)

## Analysis and tooling

The project examines the PokeXGames client security architecture, focusing on both static and dynamic verification:

- **Static Analysis Report** — Evaluates the client-side binary, highlighting a complete lack of standard protections like anti-debugging, timing traps, or binary integrity checks.
- **Dynamic Instrumentation** — Provides a [[frida]] instrumentation script and a companion Python wrapper to dynamically run, hook, and verify security-related Windows APIs in the game client during execution.

It serves as a valuable practical reference for reverse engineers and game security researchers analyzing client-side protections and writing dynamic tracing scripts.

## Links

- Repo: https://github.com/LordeTyrael/PokeXGamesAntiCheatAnalysis

## Related

[[overviews/anti-cheat]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[concepts/frida]] · [[concepts/static-analysis]] · [[pokealliance-anti-cheat-analysis]]
