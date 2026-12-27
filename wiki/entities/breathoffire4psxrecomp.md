---
title: BreathOfFire4PSXRecomp
kind: entity
topics: [emulation, reverse-engineering]
sources:
  - wiki/sources/descriptions/rages4calm__BreathOfFire4PSXRecomp.md
updated: 2026-12-27
confidence: medium
---

# BreathOfFire4PSXRecomp

**BreathOfFire4PSXRecomp** ([rages4calm/BreathOfFire4PSXRecomp](https://github.com/rages4calm/BreathOfFire4PSXRecomp)) is a static recompilation port of the PlayStation RPG *Breath of Fire IV*. It turns the user's own American disc (SLUS-01324) into a native game for Windows and Linux. It is an early release; an Android build exists, but the author describes it as not yet run on a device. (source: wiki/sources/descriptions/rages4calm__BreathOfFire4PSXRecomp.md)

## How it works

- **Recompilation:** the `psxrecomp` toolkit translates the game's MIPS code to C and compiles it, leaving a small part to a built-in interpreter. The port is therefore mostly, not entirely, ahead-of-time code.
- **Overlay handling:** code overlays the game loads from disc are mapped by file, load address, SHA-256 hash, and entry points so they can be compiled ahead of time.
- **BIOS and assets:** the build uses OpenBIOS; no console BIOS or game data is distributed.
- **Project code:** C and C++ runtime extensions, a C# (.NET 8, Avalonia) companion launcher, and Python tooling for building, packaging, and automated playtesting.

(source: wiki/sources/descriptions/rages4calm__BreathOfFire4PSXRecomp.md)

## Added features

- **Presentation:** widescreen up to 48:9, higher-resolution 3D, 60 FPS motion interpolation, and a free camera.
- **Play tools:** save states, rewind, built-in cheats, and a randomizer.
- **Integrations:** Archipelago multiworld and RetroAchievements support.
- **Modding:** loads user-supplied ROM hacks and fan translations.

(source: wiki/sources/descriptions/rages4calm__BreathOfFire4PSXRecomp.md)

## Research relevance

Useful for studying PlayStation MIPS static recompilation, overlay handling, and runtime game modification. When citing its behavior, separate recompiled guest code, interpreted code, and the added runtime extensions; see [[static-runtime-evidence]]. (source: wiki/sources/descriptions/rages4calm__BreathOfFire4PSXRecomp.md)

## Links

- Repo: https://github.com/rages4calm/BreathOfFire4PSXRecomp

## Related

[[breathoffire3psxrecomp]] · [[thebozos-breath-of-fire-dragon-quarter-recomp]] · [[nakagawa-recomp]] · [[static-runtime-evidence]] · [[overviews/emulation]] · [[overviews/reverse-engineering]]
