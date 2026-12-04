---
title: Age of Decomp
kind: entity
topics: [game-hacking, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/iCosiSenpai__age-of-decomp.md
updated: 2026-12-04
confidence: medium
---

# age-of-decomp

Fan static recompilation of Nintendo Switch 2 *Hyrule Warriors: Age of Imprisonment* into native **Windows and Linux x64** from a player-owned `.nup` dump: AArch64 guest code lifts to C and builds locally, without shipping proprietary assets. Useful for studying custom static-recomp pipelines, **NUP** container layout and verification, encrypted package handling, and Horizon-style binary translation on next-gen Switch titles. (source: wiki/sources/descriptions/iCosiSenpai__age-of-decomp.md)

## Stack

- **Recompilation:** Custom static-recomp engine with **Vulkan** rendering and runtime patches; ARM64→C codegen on the user machine from verified dump input.
- **Packages:** Rust crate to read and validate **NUP** containers.
- **Launcher:** **Tauri 2** app with Svelte/TypeScript UI for guided setup, prepare/build pipelines, and graphics, audio, and controller settings; headless CLIs mirror prepare/play for automation.
- **Tooling:** Python build/toolchain automation; C# Nintendo controller bridge for advanced pad features; integrates with **RecompLauncher** for distribution.

## Audience

Reverse engineers and game-security researchers comparing Switch 2 static-recomp ports beside [[emblem-weave]], [[spr-recomp-project]], [[metroid-dread-recomp]], and [[dkb-pc-recomp]]. Lawful **BYO .nup** only.

## Links

- Repo: https://github.com/iCosiSenpai/age-of-decomp

## Related

[[metroid-dread-recomp]] · [[emblem-weave]] · [[spr-recomp-project]] · [[dkb-pc-recomp]] · [[static-runtime-evidence]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]