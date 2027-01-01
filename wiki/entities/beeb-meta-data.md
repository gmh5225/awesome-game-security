---
title: beeb-meta-data
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/mattgodbolt__beeb-meta-data.md
updated: 2027-01-01
confidence: medium
---

# beeb-meta-data

**beeb-meta-data** (mattgodbolt/beeb-meta-data) is a collection of metadata about **BBC Micro** software that emulators can fetch. It currently provides **symbol sets** that name the code and data of games, ROMs, and operating systems in a debugger. (source: wiki/sources/descriptions/mattgodbolt__beeb-meta-data.md)

## Design

| Component | Role |
|-----------|------|
| **Symbol sets** | Static JSON in an emulator-neutral format; each set records its own source and license |
| **Anchors** | Short byte sequences in memory that identify a set, so the right names appear even when code was decrypted or relocated during loading |
| **Importers** | Node.js tooling that imports symbols from sources built with BeebASM, py8dis, ACME, and 64tass; the README listing also names level7 |
| **Validation** | Titles are booted in a headless jsbeeb machine, and the tooling checks for collisions across titles |
| **Clients** | jsbeeb is the first client |

(source: wiki/sources/descriptions/mattgodbolt__beeb-meta-data.md)

## Use cases

The collection mainly supports debugging and reverse engineering of retro games. The repository also includes experimental disc and tape fingerprinting work for a planned media registry. (source: wiki/sources/descriptions/mattgodbolt__beeb-meta-data.md)

## Positioning

Listed under **Cheat → RE Tools**, alongside the same author's single-title BBC Micro rebuilds [[pipeline-disasm]] and [[frogman]]. Matching symbols against live memory is a practical case of the gap described in [[static-runtime-evidence]]; [[frogman]]'s XOR loader is an example of code that only becomes readable at runtime.

## Links

- Repo: https://github.com/mattgodbolt/beeb-meta-data

## Related

[[pipeline-disasm]] · [[frogman]] · [[static-runtime-evidence]] · [[binary-diffing]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[overviews/emulation]]
