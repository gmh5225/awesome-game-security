---
title: Alkad Cheat
kind: entity
topics: [game-hacking, game-engine, reverse-engineering]
sources:
  - wiki/sources/descriptions/pon-po__alkad_cheat.md
updated: 2026-12-15
confidence: high
---

# Alkad Cheat

**Alkad Cheat** (pon-po/alkad_cheat) is an internal cheat framework and memory exploration SDK written in C++ for Unity-based IL2CPP games, specifically targeting Rust clients without anti-cheat. To bypass heavy game obfuscation, it dynamically resolves class structures and field offsets at runtime by querying the IL2CPP metadata API instead of relying on hardcoded relative virtual addresses (RVAs). (source: wiki/sources/descriptions/pon-po__alkad_cheat.md)

## Key Features

- **Dynamic IL2CPP Resolution:** Bypasses hardcoded RVAs and heavy obfuscation by querying the IL2CPP metadata API at runtime to resolve class structures and field offsets.
- **Hooking & Rendering:** Utilizes **SafetyHook** for robust function hooking and intercepts DirectX 11 rendering to display an interactive overlay and ESP visuals via **Dear ImGui**.
- **Instruction Disassembly:** Integrates **Zydis** for low-level instruction disassembly.
- **Combat Utilities:** Provides combat features including an aimbot and ballistics simulation.

This project serves as a comprehensive resource for reverse engineering and game security research within Unity game environments. (source: wiki/sources/descriptions/pon-po__alkad_cheat.md)

## Positioning

Complements in-process Unity/IL2CPP hacking tools such as [[kors-lol]] and [[crc32]] by demonstrating dynamic metadata API-based structure resolution rather than static dumper offsets, and sits alongside multi-backend intercept projects like [[urkit]].

## Links

- Repo: https://github.com/pon-po/alkad_cheat

## Related

[[overviews/game-hacking]] · [[overviews/game-engine]] · [[overviews/reverse-engineering]] · [[il2cpp]] · [[present-hook]] · [[kors-lol]] · [[crc32]] · [[urkit]]
