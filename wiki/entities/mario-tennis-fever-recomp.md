---
title: Mario Tennis Fever PC Recomp
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/AngeloAscheri__mario-tennis-fever-recomp.md
updated: 2026-12-17
confidence: medium
---

# mario-tennis-fever-recomp

**Mario Tennis Fever PC Recomp** ([AngeloAscheri/mario-tennis-fever-recomp](https://github.com/AngeloAscheri/mario-tennis-fever-recomp)) statically recompiles *Mario Tennis Fever* (Nintendo **Switch 2**) from **AArch64** machine code into a native **PC** program without relying on emulation, interpreters, or just-in-time (JIT) compilation at runtime. It serves as a valuable resource for developers and security researchers interested in static binary translation, offline game porting, custom graphics APIs, and platform adaptation techniques. (source: wiki/sources/descriptions/AngeloAscheri__mario-tennis-fever-recomp.md)

## Lift pipeline

The project uses **Python-based analysis and lifting tools** to translate the game's **AArch64** machine code into native **C**, which is then compiled directly for the host processor. (source: wiki/sources/descriptions/AngeloAscheri__mario-tennis-fever-recomp.md)

## Runtime host

The system incorporates a custom runtime that:
- Reimplements Nintendo's **Horizon OS** kernel services.
- Replaces **NintendoSDK** interfaces with native calls.
- Translates the GPU's **NVN2** graphics operations and **SM86** shaders into **Vulkan** and **SPIR-V**. (source: wiki/sources/descriptions/AngeloAscheri__mario-tennis-fever-recomp.md)

## Research use

Apply [[static-runtime-evidence]] the same way as other Switch and Switch 2 static-recomp projects (such as [[dkb-pc-recomp]], [[mkw-thwomp]], [[totk-pc-recomp]], and [[smo-recomp]]): separate lifted guest ARM64 machine code from reimplemented Horizon OS services, NintendoSDK, and NVN2/SM86 host paths before citing renderer or gameplay fidelity. (source: wiki/sources/descriptions/AngeloAscheri__mario-tennis-fever-recomp.md)

## Links

- Repo: https://github.com/AngeloAscheri/mario-tennis-fever-recomp

## Related

[[dkb-pc-recomp]] · [[mkw-thwomp]] · [[totk-pc-recomp]] · [[smo-recomp]] · [[letsgo-recomp]] · [[xcx-recomp]] · [[xc2-recomp]] · [[static-runtime-evidence]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
