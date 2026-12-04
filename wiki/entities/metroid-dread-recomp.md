---
title: Metroid Dread Recomp
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/yozander2009-stack__Metroid-Dread-Recomp.md
updated: 2026-12-04
confidence: medium
---

# metroid-dread-recomp

Fan static recompilation of Nintendo Switch *Metroid Dread* (**v2.1.0**) into a native **Windows or Linux** (including Steam Deck) executable built from AArch64 lifted to C on the user’s machine—without running a full Switch emulator. Study material for [[static-runtime-evidence]]-style separation between lifted guest code and Horizon-style host services, console binary translation, and proprietary-platform HLE ports; not live anti-cheat research. (source: wiki/sources/descriptions/yozander2009-stack__Metroid-Dread-Recomp.md)

## Stack

- **Toolchain:** **SwitchRecomp** lift/runtime lineage; Python drives AArch64 decode and code generation; C/C++ host implements Switch-style kernel, GPU, audio, and input services.
- **Graphics:** **OpenGL** plus ScarletNX-based native **Vulkan** rendering paths.
- **Gameplay extras:** Local RomFS validation, runtime patching, cheats and mod support, **Randovania** seeds, and extended graphics/input options for PC play.
- **Distribution:** Launcher-oriented BYO-dump workflow; repository ships no copyrighted game assets.

## Audience

Researchers and developers comparing Switch static-recomp pipelines beside [[smo-recomp]], [[tms-recomp]], [[savage-wind-recomp]], and [[timelink]]. Users must supply their own dump.

## Links

- Repo: https://github.com/yozander2009-stack/Metroid-Dread-Recomp

## Related

[[tms-recomp]] · [[smo-recomp]] · [[savage-wind-recomp]] · [[timelink]] · [[static-runtime-evidence]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]