---
title: The Lord of the Rings - The Return of the King Recomp
kind: entity
topics: [reverse-engineering, game-hacking, emulation]
sources:
  - wiki/sources/descriptions/TheBozos__The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp.md
updated: 2026-12-28
confidence: medium
---

# The Lord of the Rings: The Return of the King Recomp

**The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp** ([TheBozos](https://github.com/TheBozos/The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp)) is a **native Windows and Linux port** of the North American PlayStation 2 release. It **statically recompiles** the game's Emotion Engine (EE) code to C++ on the **BozoEngine** toolchain. No game files are included; users supply their own disc. (source: wiki/sources/descriptions/TheBozos__The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp.md)

## Build pipeline

| Stage | What happens |
|-------|--------------|
| Executable split | Separates the EE executable into code and data |
| Symbols and overrides | Applies a symbol map and address-based function overrides |
| Coprocessor code | Translates VU0 microprograms to native code |
| Audio | Translates the IOP sound driver modules to native code |
| Assets | Converts textures and meshes from the user's disc |

The tooling is mainly C++ with Python and shell scripts. (source: wiki/sources/descriptions/TheBozos__The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp.md)

## Runtime boundary

BozoEngine answers the game's library and kernel calls with **native code instead of emulating PS2 hardware**, and rendering goes through **SDL3 and OpenGL**. Recompiled game logic, hand-written overrides, and host-side replacements therefore coexist in one binary. Identify which of the three produced a behavior before attributing it to the retail game; see [[static-runtime-evidence]].

## Port features

- Ultrawide support, higher resolutions, and higher frame rates
- Save states and optional cheats
- Two-player local co-op
- Launcher that prepares the game from a disc image

(source: wiki/sources/descriptions/TheBozos__The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp.md)

## Research use

The repository documents engine structures, file formats, function addresses, and game state, which makes it useful for studying static recompilation, console preservation, and modding. Those addresses apply to the North American release, so re-verify them against any other build. (source: wiki/sources/descriptions/TheBozos__The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp.md)

## Related

[[overviews/emulation]] · [[overviews/reverse-engineering]] · [[static-runtime-evidence]] · [[thebozos-breath-of-fire-dragon-quarter-recomp]] · [[vp2s-recomp]] · [[gow-pc-port]] · [[ps2-port-engine]] · [[mksm]]

## Links

- Repo: https://github.com/TheBozos/The_Lord_Of_The_Rings_The_Return_Of_The_King_Recomp
