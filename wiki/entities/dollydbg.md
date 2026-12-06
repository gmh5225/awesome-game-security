---
title: DollyDbg
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/Antidote1911__dollydbg.md
updated: 2026-12-06
confidence: medium
---

# DollyDbg

**DollyDbg** (Antidote1911/dollydbg) is a **cross-platform x86/x64 debugger** for **Linux and Windows** that merges interactive debugging with Cheat Engine–style memory scanning, cheat tables, and game-oriented analysis in a **dockable Qt 6** UI. The codebase is primarily **C++20**: a **Qt-free engine** handles process control, breakpoints, **Capstone** disassembly, symbol support through **ELF**, **DWARF**, and **PDB**, static module analysis, pointer scanning, and **Auto Assembler–style** scripts. A **Lua** scripting console and extensible Qt plugins automate memory, debugger, and cheat-table workflows. Features such as speedhack, value tracing, patch templates, and standalone trainer generation target reverse engineering and live game modification. On Linux it can debug native binaries or launch Windows executables through **Wine**; on Windows it uses the native **Debug API**. (source: wiki/sources/descriptions/Antidote1911__dollydbg.md)

## Positioning

Listed under **Cheat → debugging** beside integrated CE-style workbenches such as [[cheat-engine]], [[mmod]], and [[wolf-ce]], and beside Windows-centric debuggers such as [[x64dbg]]. Compared to Linux-only [[pince]] or [[wolf-ce]], DollyDbg emphasizes a single stack for **security research**, **reverse engineering**, and **cheat development** on either host OS, including Wine-backed Windows title debugging on Linux.

## Links

- Repo: https://github.com/Antidote1911/dollydbg

## Related

[[cheat-engine]] · [[mmod]] · [[wolf-ce]] · [[x64dbg]] · [[pince]] · [[pointer-lab]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]