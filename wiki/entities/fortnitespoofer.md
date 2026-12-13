---
title: fortnitespoofer
kind: entity
topics: [game-hacking, anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/faynekitty__FortniteSpoofer.md
updated: 2026-12-13
confidence: medium
---

# fortnitespoofer

**FortniteSpoofer** (faynekitty/FortniteSpoofer) is an advanced anti-forensic toolkit and hardware identity research platform designed for game security analysis and anti-cheat vulnerability studies. It establishes a temporary hardware abstraction layer by spoofing hardware identifiers (HWIDs), rotating MAC addresses, and executing storage serialization to bypass platform bans and restrictions under Windows 10/11. (source: wiki/sources/descriptions/faynekitty__FortniteSpoofer.md)

Written in C++ and C, the tool leverages **Dear ImGui** for its graphical user interface and **MinHook** for system function hooking. Beyond HWID and MAC address cycling, its capabilities include:
- **Registry cleaning** to erase telemetry and identifiers stored in Windows registry paths.
- **TempFS operations** to remove forensic traces left behind by the OS and game launchers.
- **Timestamp desynchronization** to desynchronize file and system times, eliminating typical forensic footprints.

The project serves as a practical research sandbox for security engineers and reverse engineers studying hardware-based anti-cheat defenses (such as [[easy-anti-cheat]]) and the detection of temporary user-mode and registry identity modifications.

## Links

- Repo: https://github.com/faynekitty/FortniteSpoofer

## Related

[[hwid-spoofing]] · [[easy-anti-cheat]] · [[eac-spoofer-meme]] · [[hwid-kernel-spoofer]] · [[negativespoofer]] · [[the-void]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]]
