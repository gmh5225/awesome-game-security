---
title: Vanilla Client Mac
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/maxk2799__vanillaclientmac.md
updated: 2026-12-23
confidence: high
---

# Vanilla Client Mac

**Vanilla Client** ([maxk2799/vanillaclientmac](https://github.com/maxk2799/vanillaclientmac)) is a cross-platform injection-based ghost client designed for **Minecraft Java Edition** (specifically targeting version **1.21.1**). Written primarily in Java with supporting native C++ injection tools (optimized for macOS), it dynamically attaches to running Minecraft JVM processes using the **Java Attach API** and manipulates the game's bytecode at runtime using **ASM**. (source: wiki/sources/descriptions/maxk2799__vanillaclientmac.md)

## Injection and Bytecode Manipulation

The project leverages the standard Java Attach API to dynamically load an in-process agent into a running Minecraft JVM. Once attached, it uses the ASM bytecode manipulation framework to patch classes in-memory. Because the client operates purely in-memory, it maintains the ability to dynamically revert patched classes to their original state. This capability is highly relevant for bypass testing against active client-side screenshare scanners and JVM forensic tools. (source: wiki/sources/descriptions/maxk2799__vanillaclientmac.md)

## Core Modules and Overlay

Vanilla Client features over 25 functional cheat modules covering:
- **Combat & Physics:** Velocity control, combat modifiers.
- **Movement & Visuals:** Movement adjustments and render/ESP visuals.
- **Utility:** Quality-of-life adjustments.

These modules are configured and managed via an external Swing-based click GUI overlay. (source: wiki/sources/descriptions/maxk2799__vanillaclientmac.md)

## Related

[[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[nocturne-client]] · [[k0t1k-overlay]] · [[cheat-minecraft]] · [[jsaclient]]

## Links

- Repo: https://github.com/maxk2799/vanillaclientmac
