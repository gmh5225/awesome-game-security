---
title: Sunhound
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/STS78721__SUNHOUND.md
updated: 2026-12-12
confidence: medium
---

# sunhound

SteelTemple Star Fox (**sunhound**) is a static recompiler and native PC port runtime designed to compile and run the Nintendo Switch 2 game *Star Fox* natively on Windows systems. Primarily written in Rust, C, and C++, the project features a static binary lifter that translates ARM64 executable modules into portable C, along with a custom translator to compile NVN 2 Ampere shaders directly to Vulkan 1.3 SPIR-V. (source: wiki/sources/descriptions/STS78721__SUNHOUND.md)

## Stack

- **Lift:** Static binary lifter written in Rust, C, and C++ that translates ARM64 executable modules into portable C.
- **Shader Translation:** Custom translator to compile NVN 2 Ampere shaders directly to Vulkan 1.3 SPIR-V.
- **Graphics Translation:** Vulkan-based graphics translation layer supporting native 4K rendering, SMAA, and AMD FSR.
- **Launcher:** Custom settings launcher for Windows configuration.
- **Distribution:** BYO (bring your own) game assets model to ensure no commercial copyrighted game assets are bundled in the repository. (source: wiki/sources/descriptions/STS78721__SUNHOUND.md)

## Audience

The project serves as a key reference and resource for game preservationists, binary translation developers, and reverse engineering researchers. As with other Nintendo Switch/Switch 2 static recompilation efforts like [[dkb-pc-recomp]], [[mkw-thwomp]], and [[spr-recomp-project]], practitioners should apply [[static-runtime-evidence]] discipline to separate lifted guest code from host high-level-emulated (HLE) SDK/graphics services. (source: wiki/sources/descriptions/STS78721__SUNHOUND.md)

## Links

- Repo: https://github.com/sts78721/sunhound

## Related

[[dkb-pc-recomp]] · [[mkw-thwomp]] · [[spr-recomp-project]] · [[static-runtime-evidence]] · [[overviews/emulation]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]
