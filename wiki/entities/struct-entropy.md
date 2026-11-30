---
title: Struct Entropy
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/zoogies__struct-entropy.md
updated: 2026-11-30
confidence: medium
---

# Struct Entropy

**Compile-time data obfuscation anti-cheat** for **Unity 6 DOTS** that randomizes where sensitive `IComponentData` fields live in memory. Implemented as a C# **IL post-processor**, the pass moves fields among co-lifetimed component structs and rewrites generated DOTS access patterns so gameplay code still compiles while **per-build struct layouts change**—aimed at frustrating **array-of-bytes (AOB)** scans and other cheats that depend on stable field offsets. Configuration covers relocation probability, assembly targeting, and editor tooling for IL dumps plus control-flow or call-graph visualization. The repository ships a DOTS Arkanoid sample and a **Cheat Engine Lua** script that works on an uninstrumented build but fails once the pass is enabled, demonstrating practical anti-memory-hacking use cases from work presented at **DEF CON 34**. (source: wiki/sources/descriptions/zoogies__struct-entropy.md)

## Mechanism

| Stage | Behavior |
|-------|----------|
| Compile | IL pass relocates fields across co-lifetimed `IComponentData` structs |
| Rewrite | DOTS field accessors updated so source still type-checks |
| Runtime | Layout differs per build; offset-stable scanners break |

## Links

- Repo: https://github.com/zoogies/struct-entropy

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[indie-anticheat]] · [[gamedev-anticheat]] · [[anticheat-lab-senolbasyigit]] · [[game-release-guard]]