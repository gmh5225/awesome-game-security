---
title: BattlEye (csmoke66)
kind: entity
topics: [anti-cheat, windows-kernel, reverse-engineering]
sources:
  - wiki/sources/descriptions/csmoke66__BattlEye.md
updated: 2027-01-01
confidence: low
---

# BattlEye (csmoke66)

**BattlEye (csmoke66)** ([csmoke66/BattlEye](https://github.com/csmoke66/BattlEye)) is a project containing reconstructed C source code for an **ARM64 Windows kernel driver** associated with the [[battleye]] anti-cheat. Its main audience is game security researchers and reverse engineers studying how kernel-mode anti-cheat drivers work. (source: wiki/sources/descriptions/csmoke66__BattlEye.md)

## Coverage

The recovered code covers the driver's entry point and the functions it reaches:

- **Imports:** runtime resolution of kernel imports.
- **Callbacks:** [[kernel-callbacks]] for process creation, thread creation, image loading, and object access.
- **Monitoring:** a file system minifilter, a monitoring thread, and inspection of loaded drivers and their dispatch tables.
- **Communication:** a read and write interface used to exchange requests and obfuscated log records (see [[driver-communication]]).
- **Build:** declarations for undocumented kernel functions, a CMake setup using clang-cl and lld-link, and a Python script that downloads the required Windows Driver Kit files.

(source: wiki/sources/descriptions/csmoke66__BattlEye.md)

## Provenance

The repository was briefly listed in the README under Explore AntiCheat System and was removed on 2027-01-01 (see [[overviews/README-categories]]). This page is based only on the description summary, which names no driver version. Treat the reconstruction as unverified and specific to the ARM64 build it was derived from.

## Positioning

It offers buildable C for an ARM64 build alongside the BEDaisy research references [[battleye-re]], [[bedaisy-reversal]], and [[anticheat-mechanisms-explained]].

## Links

- Repo: https://github.com/csmoke66/BattlEye

## Related

[[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[overviews/reverse-engineering]] · [[battleye]] · [[kernel-callbacks]] · [[driver-communication]] · [[kernel-evidence-baseline]] · [[battleye-re]] · [[bedaisy-reversal]] · [[anticheat-mechanisms-explained]]
