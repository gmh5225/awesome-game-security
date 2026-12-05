---
title: Bakemonogatari Portable Research
kind: entity
topics: [game-engine, reverse-engineering, graphics-api]
sources:
  - wiki/sources/descriptions/vVKamiVv__bakemonogatari-portable-research.md
updated: 2026-12-05
confidence: medium
---

# bakemonogatari-portable-research

**Bakemonogatari Portable Research** (vVKamiVv/bakemonogatari-portable-research) documents reverse engineering of *Bakemonogatari Portable* on **PlayStation Portable** and builds a work-in-progress native PC-facing reimplementation of its proprietary **Kamimashita Engine**. The tree decodes **CPK** layout, archive and scene containers, scene-command opcodes, models, motions, battle rules, audio, and UI formats—validated with **PPSSPP** runs and traced **EBOOT** behavior. (source: wiki/sources/descriptions/vVKamiVv__bakemonogatari-portable-research.md)

## Stack

- **Analysis:** **Python** extraction and tracing scripts; **Ghidra** Java helpers for static RE on PSP binaries.
- **Runtime:** **Kamimashita Engine** — **Rust** + **wgpu** reads a user-supplied **ISO** to view scenes, render battles, and play matches in a window with sound and partial HUD.
- **Assets:** **BYO ISO**; no copyrighted game data in the repository; preservation-oriented format docs and reproducible tooling rather than a finished retail port.

## Research hooks

Cross-check documented formats against emulator traces and EBOOT-side behavior before treating the Rust runtime as a fidelity reference—same [[static-runtime-evidence]] discipline as other handheld preservation lanes such as [[nakagawa-recomp]] (MIPS static lift) and [[saga3]] (script VM export). (source: wiki/sources/descriptions/vVKamiVv__bakemonogatari-portable-research.md)

## Links

- Repo: https://github.com/vVKamiVv/bakemonogatari-portable-research

## Related

[[nakagawa-recomp]] · [[saga3]] · [[ghidra]] · [[static-runtime-evidence]] · [[overviews/game-engine]] · [[overviews/reverse-engineering]] · [[overviews/graphics-api]]