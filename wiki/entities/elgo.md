---
title: ELgo
kind: entity
topics: [game-hacking, cheat]
sources:
  - wiki/sources/descriptions/UmmItKin__ELgo.md
updated: 2026-12-20
confidence: medium
---

# ELgo

**ELgo** (UmmItKin/ELgo) is an open-source external game cheat tool originally designed for **Counter-Strike: Global Offensive (CS:GO)**, with plans for a Linux port to **Counter-Strike 2 (CS2)**. Developed in **C++**, the tool operates strictly out-of-process, utilizing direct memory read/write operations (RPM/WPM) to manipulate game memory without directly injecting executable code into the game process. (source: wiki/sources/descriptions/UmmItKin__ELgo.md)

## Key Features

- **Custom Memory Manager** — structures and abstracts direct virtual memory read and write operations.
- **Offset Management** — maps and incorporates dynamic game offsets to safely interact with game client structures.
- **Triggerbot** — automatically triggers firing commands when a target is under the crosshair.
- **Bunny Hopping** — automates jumping timing to maintain maximum movement velocity.
- **Visual & Tactical Hacks** — includes anti-flash, anti-smoke, and radar hacks that directly manipulate client-side rendering elements or radar coordinates.

The codebase is intended as a technical reference and study aid for game security researchers, reverse engineers, and anti-cheat developers looking to analyze external memory manipulation mechanics and standard bypass vectors. (source: wiki/sources/descriptions/UmmItKin__ELgo.md)

## Links

- Repo: https://github.com/UmmItKin/ELgo [An open-source external Counter-Strike 2 cheat written in C++ with memory manipulation and ongoing Linux platform support]

## Related

[[overviews/game-hacking]] · [[overviews/cheat]] · [[cs2-dumper]] · [[rensen-public]] · [[tkazer-cs2-external]] · [[aimstar]]
