---
title: Touchstone
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/nyxiereal__touchstone.md
updated: 2026-12-26
confidence: medium
---

# Touchstone

**Touchstone** (`nyxiereal/touchstone`) is an open-source, high-performance server-side anti-cheat plugin designed for Minecraft survival servers running on the **Calcite** server platform. It is written in the Calx programming language and compiled to WebAssembly (WASM) or native binaries to deliver lightweight, highly optimized cheat detection without requiring any client-side modifications. (source: wiki/sources/descriptions/nyxiereal__touchstone.md)

README category: Anti Cheat / Open Source Anti Cheat System / game:minecraft.

## Core Features

- **Server-Side Movement Simulation:** Touchstone calculates the maximum legal distance a vanilla client can traverse in each tick, fully accounting for active player status effects, equipment, and environmental block types. Any client movements exceeding these limits are immediately rejected and corrected. (source: wiki/sources/descriptions/nyxiereal__touchstone.md)
- **Comprehensive Hack Detection:** The plugin features dedicated heuristics to identify and block:
  - **Movement Exploits:** Flight, Speed hacks, and falling damage bypasses (No-fall). (source: wiki/sources/descriptions/nyxiereal__touchstone.md)
  - **Combat Violations:** Unrealistic combat reach and anomalous/bad aiming patterns. (source: wiki/sources/descriptions/nyxiereal__touchstone.md)
  - **Exploits & Utility:** Client-side timer acceleration (Timer) and suspicious mining profiles indicative of X-ray exploits. (source: wiki/sources/descriptions/nyxiereal__touchstone.md)
- **WebAssembly & Native Execution:** Built in the Calx programming language, Touchstone is compiled to WASM or native targets, offering server administrators near-native execution performance to avoid ticking lag on high-population survival servers. (source: wiki/sources/descriptions/nyxiereal__touchstone.md)

## Positioning

Unlike Java-based Spigot/Paper anti-cheat plugins like [[vulcan-anticheat-built]] or [[lino-ac]], Touchstone targets the newer **Calcite** platform. It utilizes WebAssembly to establish a highly performant, sandbox-gated execution environment for movement and combat checks, aligning with modern efforts to leverage compiled runtimes (such as WASM) for server-side security.

## Peers

[[vulcan-anticheat-built]] · [[lino-ac]] · [[need-ac-x-grim-x-fancynpc]] · [[overviews/anti-cheat]]
