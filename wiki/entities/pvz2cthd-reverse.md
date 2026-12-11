---
title: pvz2cthd-reverse
kind: entity
topics: [mobile-security, reverse-engineering]
sources:
  - wiki/sources/descriptions/Kevin6giao__pvz2cthd-reverse.md
updated: 2026-12-11
confidence: high
---

# pvz2cthd-reverse

A reverse engineering, analysis, and patching toolkit designed for Plants vs. Zombies 2 (PvZ2) on Android. It covers offline game preservation, binary patching, and runtime instrumentation without requiring root access. (source: wiki/sources/descriptions/Kevin6giao__pvz2cthd-reverse.md)

## Features

- **Save Decryption:** Implements save file decryption supporting Rijndael-192 and RTON formats. (source: wiki/sources/descriptions/Kevin6giao__pvz2cthd-reverse.md)
- **ARM32 PIE Cross-References:** Includes tools to resolve ARM32 Position-Independent Executable (PIE) cross-references. (source: wiki/sources/descriptions/Kevin6giao__pvz2cthd-reverse.md)
- **Native Hooking & PLT Patching:** Modifies native PLT (Procedure Linkage Table) stubs to redirect system functions and implements native hooks using Zig. (source: wiki/sources/descriptions/Kevin6giao__pvz2cthd-reverse.md)
- **Non-Root Instrumentation:** Integrates [[frida|Frida Gadget]] for runtime analysis and instrumentation without needing device root. (source: wiki/sources/descriptions/Kevin6giao__pvz2cthd-reverse.md)
- **In-Process Mock Server:** Implements an in-process HTTP mock server to redirect network traffic locally, avoiding the need for external redirection servers. (source: wiki/sources/descriptions/Kevin6giao__pvz2cthd-reverse.md)

## Links

- Repo: https://github.com/Kevin6giao/pvz2cthd-reverse

## Related

[[overviews/mobile-security]] · [[overviews/reverse-engineering]] · [[concepts/frida]] · [[concepts/mobile-anti-cheat]] · [[entities/zombies-vs-plants]] · [[entities/python-plants-vs-zombies]]
