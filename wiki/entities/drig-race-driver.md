---
title: "DRIG (Race Driver: GRID)"
kind: entity
topics: [game-engine, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/PipeKnight__drig-race-driver.md
updated: 2026-12-02
confidence: medium
---

# DRIG (Race Driver: GRID)

**drig-race-driver** ([PipeKnight/drig-race-driver](https://github.com/PipeKnight/drig-race-driver)) is an independent open-source **clean-room reimplementation** of the *Race Driver: GRID* (2008) engine in **Rust** on **Bevy**, designed to load assets from a legitimately owned retail installation—not a drop-in online replacement. (source: wiki/sources/descriptions/PipeKnight__drig-race-driver.md)

## Reverse-engineering workflow

Analysis centers on the original Windows binaries through a shared **Ghidra** master workflow, documented symbols, and **Python** helpers that cache decompilation output and mine names into structured references. Dedicated crates parse proprietary game data formats. (source: wiki/sources/descriptions/PipeKnight__drig-race-driver.md)

## Validation

Hundreds of targeted probes compare driving **physics**, **audio**, **deformation**, and **rendering** behavior against the shipped executable—fixture-style evidence for engine recreation rather than live multiplayer cheat delivery. (source: wiki/sources/descriptions/PipeKnight__drig-race-driver.md)

## Runtime

The tree ships **desktop** and **Android** playable builds with **SDL3** integration, plus extensive **WGSL** rendering and vehicle-simulation systems derived from binary analysis. **Vulkan** backs the Bevy render path per README categorization. (source: wiki/sources/descriptions/PipeKnight__drig-race-driver.md)

## Audience

Researchers and developers studying commercial racing-game internals, binary analysis, and clean-room engine recreation—**not** live anti-cheat or online protection tooling.

## Related

[[overviews/game-engine]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]] · [[fs15-reconstruction]] · [[linnut1-6-2-decomp]] · [[static-runtime-evidence]]

## Links

- Repo: https://github.com/PipeKnight/drig-race-driver