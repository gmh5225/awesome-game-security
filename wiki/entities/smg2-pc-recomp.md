---
title: Super Mario Galaxy 2 PC Recomp
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/Lucas-blip-png__smg2-pc-recomp.md
  - wiki/sources/README-categories.md
updated: 2026-12-17
confidence: medium
---

# smg2-pc-recomp

**Super Mario Galaxy 2 PC Recomp** ([Lucas-blip-png/smg2-pc-recomp](https://github.com/Lucas-blip-png/smg2-pc-recomp)) statically recompiles *Super Mario Galaxy 2* from the Nintendo **Switch** **ARM64** retail binary into a native **Windows and Linux x86-64** executable. Users supply their own decrypted ARM64 binary; the repository ships no game assets or recompiled binaries. (source: wiki/sources/descriptions/Lucas-blip-png__smg2-pc-recomp.md)

## Recompilation pipeline

The project uses a **Python-based lifter and code generator** to translate **ARM64 machine instructions** into portable **C code**. To ensure lifter correctness, it leverages **Unicorn-engine-driven differential testing**, running original ARM64 instructions in emulation side-by-side with translated C behaviors to validate the codegen's semantic fidelity. (source: wiki/sources/descriptions/Lucas-blip-png__smg2-pc-recomp.md)

## Vulkan graphics forwarding

Rather than implementing high-level shader emulation or heavy GPU re-translation, the **C runtime** emulates core platform services and directly forwards **Vulkan graphics calls** from the embedded **Wii hardware emulator layer** (which is packed inside the Switch binary) straight to the host graphics driver. This hybrid architecture enables native PC performance and modern enhancements such as customized controller layouts, custom resolution scaling, and controller rumble support. (source: wiki/sources/descriptions/Lucas-blip-png__smg2-pc-recomp.md)

## Research significance

The repository provides a valuable reference for game preservationists, static binary translation researchers, and reverse engineers. By decoupling the original ARM64 assembly into verifiable C code, it demonstrates a clean alternative to dynamic emulation and full-system virtualization. (source: wiki/sources/descriptions/Lucas-blip-png__smg2-pc-recomp.md)

## Links

- Repo: https://github.com/Lucas-blip-png/smg2-pc-recomp

## Related

[[dkb-pc-recomp]] · [[totk-pc-recomp]] · [[mario-tennis-fever-recomp]] · [[static-runtime-evidence]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
