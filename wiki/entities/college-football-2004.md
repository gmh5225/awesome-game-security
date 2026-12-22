---
title: college-football-2004
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/digitalpigskin__college-football-2004.md
updated: 2026-12-22
confidence: medium
---

# college-football-2004

Native PC static recompilation of *NCAA Football 2004* (original Xbox x86 machine code) to native C++ running on Windows and Linux without emulation. (source: wiki/sources/descriptions/digitalpigskin__college-football-2004.md)

## Stack

- **Translation:** Translates original Xbox x86 machine code into native C++.
- **Runtime:** Relies on a custom host runtime (XboxXBERecomp) to provide system API emulation.
- **Graphics:** Vulkan or Direct3D 12 renderer.
- **Platform Support:** SDL3 for windowing, controller/gamepad input, and audio, enabling native execution on Linux and Windows.
- **Features:** Hand-written C++ hooks to override or extend game functions, a custom roster management utility, and support for automated regression testing. (source: wiki/sources/descriptions/digitalpigskin__college-football-2004.md)

Sits in the README `Xbox` lane beside other original Xbox static recompilation projects such as [[jsrf-recomp]] and [[ngbrecomp]] — but focuses on recompiling x86 console games into native PC software with automated regression testing.

## Audience

Researchers, preservationists, and developers studying low-level reverse engineering, console game preservation, and static binary recompilation of classic x86 Xbox games. (source: wiki/sources/descriptions/digitalpigskin__college-football-2004.md)

## Links

- Repo: https://github.com/digitalpigskin/college-football-2004 (README entry: Native PC static recompilation of NCAA Football 2004 (original Xbox) translating x86 code to C++ and running against XboxXBERecomp runtime with a Vulkan renderer.)

## Related

[[jsrf-recomp]] · [[ngbrecomp]] · [[sf33rdsxbrecompo]] · [[recompiler]] · [[xemu]] · [[static-runtime-evidence]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]
