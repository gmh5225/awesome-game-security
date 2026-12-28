---
title: DeckForge
kind: entity
topics: [game-hacking]
sources:
  - wiki/sources/descriptions/firmanjml__deckforge.md
  - wiki/sources/README-categories.md
updated: 2026-12-28
confidence: medium
---

# DeckForge

**DeckForge** (firmanjml/deckforge) is a **Decky Loader** plugin that provides a game trainer platform for **Steam** and **Proton** titles on the **Steam Deck**. A React/TypeScript frontend, a small Python bridge, and a Rust engine handle game process discovery, memory access, and trainer execution. Cheats ship as external **JSON trainer packages** for offline single-player use. (source: wiki/sources/descriptions/firmanjml__deckforge.md)

## Architecture

| Layer | Role |
|-------|------|
| React/TypeScript UI | Decky Game Mode trainer surface |
| Python bridge | Plugin-to-engine wiring |
| Rust engine | Process discovery, memory access, trainer execution |

The engine locates game data through **module offsets**, **pointer chains**, and **byte signatures**, and includes **memory scanning** and **pointer scanning**. Trainer packages can edit or freeze values, apply reversible patches, and run sandboxed **Lua** scripts or **Cheat Engine-compatible Auto Assembler** scripts. (source: wiki/sources/descriptions/firmanjml__deckforge.md)

## Distribution

Players can install community trainers from a built-in store. Trainer authors can use a companion workbench to write and test cheats from a PC. (source: wiki/sources/descriptions/firmanjml__deckforge.md)

## Positioning

Listed under **Cheat**. DeckForge runs its own native memory engine and JSON package format on-device. Sibling Decky plugins cover adjacent workflows: [[decky-game-cheats-manager]] downloads and launches standalone trainer binaries, and [[ce-decky]] hosts Windows Cheat Engine inside a Proton prefix. Complements Proton trainer launchers such as [[deckcheatz]] and [[wemod-deck-companion]], and native Linux trainer panels such as [[archmod]].

## Links

- Repo: https://github.com/firmanjml/deckforge

## Related

[[proton]] · [[ce-decky]] · [[decky-game-cheats-manager]] · [[deckcheatz]] · [[wemod-deck-companion]] · [[archmod]] · [[cheat-engine]] · [[trainer-lab]] · [[pince]] · [[overviews/game-hacking]]
