---
title: OpenSpidey
kind: entity
topics: [reverse-engineering, game-engine, graphics-api]
sources:
  - wiki/sources/descriptions/PatrikScully__OpenSpidey.md
updated: 2026-12-23
confidence: high
---

# OpenSpidey

**OpenSpidey** ([PatrikScully/OpenSpidey](https://github.com/PatrikScully/OpenSpidey)) is a native, open-source decompilation project of the 2000 PC version of *Spider-Man*. Rebuilt in C++ using SDL3 and OpenGL, the project runs natively on Windows and Linux while striving for instruction-matching equivalence with the original compiler to serve as a high-fidelity reference for classic video game preservation and reverse engineering. (source: wiki/sources/descriptions/PatrikScully__OpenSpidey.md)

## Core Capabilities

- **Decompilation and Equivalence:** Rebuilds the original game logic in C++, striving for exact instruction-matching equivalence with the compiler used for the 2000 PC release.
- **Modern Platform Layer:** Replaces dated proprietary platform systems with modern, cross-platform APIs using **SDL3** and **OpenGL**, allowing native execution on modern Windows and Linux distributions without emulation or translation layers.
- **Quality of Life Enhancements:** Introduces modern upgrades including native widescreen and high-resolution display modes, mouse look, customizable graphics, and engine bug fixes.
- **Asset Compatibility:** Retains 100% compatibility with original retail game assets, requiring users to supply their own files to play, ensuring legal compliance and focusing on preservation.
(source: wiki/sources/descriptions/PatrikScully__OpenSpidey.md)

## Related

[[overviews/reverse-engineering]] · [[overviews/game-engine]] · [[overviews/graphics-api]] · [[static-runtime-evidence]] · [[khdays-port]] · [[legacy-recreated]] · [[mha2-remastered]]

## Links

- Repo: https://github.com/PatrikScully/OpenSpidey
