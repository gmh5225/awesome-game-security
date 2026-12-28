---
title: gameguard-re
kind: entity
topics: [anti-cheat, reverse-engineering, windows-kernel]
sources:
  - wiki/sources/descriptions/lujiangz__gameguard-re.md
updated: 2026-12-28
confidence: medium
---

# gameguard-re

**lujiangz/gameguard-re** is a reverse-engineering research corpus for **GameGuard Anti-Cheat**, the **Inpleron Ltd** product at [gameguard.ac](https://gameguard.ac) used on the **FASTCUP** platform for Counter-Strike 1.6, CS:GO, and CS2. It is a different product from **nProtect GameGuard**, which the wiki already covers through string-decrypt helpers such as [[ida-gameguard-str-dec]]. (source: wiki/sources/descriptions/lujiangz__gameguard-re.md)

The write-up is aimed at anti-cheat researchers, reverse engineers, and Windows kernel security analysts who want to study how a commercial anti-cheat is structured and to reproduce the published evidence. It is architecture documentation, not a shipped game client or a general unpacker.

## Documented surfaces

The project maps user-mode components together with the **`acdrv.sys`** kernel driver. Published topics include:

- A 45-code IOCTL protocol and the encryption used on that channel
- Kernel callbacks and a minifilter
- Process protection policies
- Detection surface
- Telemetry and server commands
- Hardware fingerprinting used for HWID bans

Findings are backed by decrypted configuration payloads, disassembly listings, decompiled pseudo-C, and symbol dumps. Collection methods named in the description are static analysis, live IOCTL observation, VM memory-core inspection, and Unicorn emulation of the driver's entry routine. (source: wiki/sources/descriptions/lujiangz__gameguard-re.md)

## Tooling

Accompanying tools are mainly **Python** scripts for decryption, extraction, and verification, using **pycryptodome**, **Capstone**, and **pefile**. The repo also includes **C and assembly** used for IOCTL logging. Treat those artifacts as evidence helpers for the published dossier.

## Links

- Repo: https://github.com/lujiangz/gameguard-re

## Related

[[overviews/anti-cheat]] · [[overviews/reverse-engineering]] · [[overviews/windows-kernel]] · [[kernel-callbacks]] · [[driver-communication]] · [[hwid-spoofing]] · [[battleye-re]] · [[all-about-eac]] · [[ida-gameguard-str-dec]]
