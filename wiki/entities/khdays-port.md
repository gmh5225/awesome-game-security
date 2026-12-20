---
title: Kingdom Hearts 358/2 Days PC Port (khdays-port)
kind: entity
topics: [reverse-engineering, game-engine, graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/Yokimitsuro__khdays-port.md
updated: 2026-12-20
confidence: high
---

# Kingdom Hearts 358/2 Days PC Port (khdays-port)

**khdays-port** ([Yokimitsuro/khdays-port](https://github.com/Yokimitsuro/khdays-port)) is a native PC port of the classic Nintendo DS game *Kingdom Hearts 358/2 Days*, developed alongside the matching **khdays-decomp** Nintendo DS decompilation. It compiles the decompiled game code natively while replacing DS hardware systems with a modern, high-performance platform layer implemented in C and C++. (source: wiki/sources/descriptions/Yokimitsuro__khdays-port.md)

## Modern Platform Layer

To run the game natively on modern PCs, the retro Nintendo DS hardware systems are fully replaced by an API layer targeting modern graphics and windowing systems:
- **Graphics APIs:** Support for **Vulkan** and **Direct3D 12** rendering, enabling widescreen high-resolution graphics that far exceed the original DS console's capabilities.
- **Controls:** Restores classic desktop and controller play with fully analog camera controls.
- **Enhancements:** Restores unused retail content such as the *Stop* magic, ensuring a complete and preserved experience.
- **Asset Replacement:** Built-in support for custom high-definition asset replacement.
(source: wiki/sources/descriptions/Yokimitsuro__khdays-port.md)

## Modding and Reverse Engineering

The port acts as a durable platform for game preservation, modding, and reverse engineering. Key features include **Lua-based modding support**, allowing developers to write custom scripts and hooks to modify game behavior natively. (source: wiki/sources/descriptions/Yokimitsuro__khdays-port.md)

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[overviews/game-engine]] · [[overviews/graphics-api]] · [[static-runtime-evidence]] · [[ultimate-mortal-kombat-3-ios-decompiled]] · [[gow-pc-port]]

## Links

- Repo: https://github.com/Yokimitsuro/khdays-port
