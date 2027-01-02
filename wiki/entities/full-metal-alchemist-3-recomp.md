---
title: Fullmetal Alchemist 3 Recomp
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/Clozapine07__full-metal-alchemist-3-recomp.md
  - wiki/sources/README-categories.md
updated: 2027-01-02
confidence: medium
---

# Fullmetal Alchemist 3 Recomp

**full-metal-alchemist-3-recomp** (Clozapine07/full-metal-alchemist-3-recomp) is an unofficial fan project that statically recompiles the Japanese PlayStation 2 game *Fullmetal Alchemist 3* (*Hagane no Renkinjutsushi 3*, SLPM-66073) into a native Windows executable built from the user's own disc. (source: wiki/sources/descriptions/Clozapine07__full-metal-alchemist-3-recomp.md)

## Toolchain

- **Analysis:** [[ghidra]] with an Emotion Engine extension finds functions in the stripped game binary; the README lists this as Ghidra R5900 export tooling.
- **Recompilation:** PS2Recomp translates those functions into C++ and links them with a runtime.
- **Runtime patches:** local changes adjust threading, input, vector unit, and graphics behavior.
- **Supporting tools:** mostly Python, plus Java Ghidra scripts and PowerShell and batch scripts, covering disc and asset extraction, binary analysis, scripted controller input, and build verification.

(source: wiki/sources/descriptions/Clozapine07__full-metal-alchemist-3-recomp.md)

## Features

- Render supersampling
- Runtime English translation
- Save states and input remapping
- Diagnostic tracing
- C# WinForms launcher

Widescreen, audio, patching, and mod support are being developed on a separate integration branch. (source: wiki/sources/descriptions/Clozapine07__full-metal-alchemist-3-recomp.md)

## Status and audience

The port is a work in progress and reaches early 3D scenes. It is most useful to reverse engineers and developers interested in PS2 recompilation, game preservation, and modding. (source: wiki/sources/descriptions/Clozapine07__full-metal-alchemist-3-recomp.md)

## Positioning

Listed under **PlayStation** (source: wiki/sources/README-categories.md). [[vp2s-recomp]] and [[mksm]] are other PS2Recomp-based ports, while [[kuon-recomp]] uses the BozoEngine toolchain.

## Links

- Repo: https://github.com/Clozapine07/full-metal-alchemist-3-recomp

## Related

[[vp2s-recomp]] · [[mksm]] · [[kuon-recomp]] · [[ps2-port-engine]] · [[ghidra]] · [[concepts/compatibility-layer]] · [[overviews/emulation]] · [[overviews/reverse-engineering]]
