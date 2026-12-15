---
title: anticheat-driver
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/spoon0x__anticheat_driver.md
updated: 2026-12-14
confidence: high
---

# anticheat-driver

**anticheat-driver** (spoon0x/anticheat_driver) is an open-source Windows kernel-mode anti-cheat driver paired with a user-mode game, designed to demonstrate and test game security techniques. It serves as a practical learning resource for studying anti-cheat development, game security research, and Windows kernel internals. (source: wiki/sources/descriptions/spoon0x__anticheat_driver.md)

## Core Capabilities

- **Kernel Protection** — Implements driver blocklisting and DLL injection blocking to secure process memory. (source: wiki/sources/descriptions/spoon0x__anticheat_driver.md)
- **Detection Mechanisms** — Utilizes stack walking to identify manually mapped drivers and validate game integrity. (source: wiki/sources/descriptions/spoon0x__anticheat_driver.md)
- **Access Mitigation** — Strips dangerous handle privileges using object registration callbacks to block external user-mode processes from tampering with the game. (source: wiki/sources/descriptions/spoon0x__anticheat_driver.md)
- **User-Mode Obfuscation** — Paired with a custom virtual machine executing encrypted instructions to protect game logic and hinder static analysis. (source: wiki/sources/descriptions/spoon0x__anticheat_driver.md)

## Links

- Repo: https://github.com/spoon0x/anticheat_driver

## Related

[[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[concepts/kernel-callbacks]] · [[concepts/static-runtime-evidence]]
