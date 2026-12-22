---
title: JARONA
kind: entity
topics: [reverse-engineering, mobile-security]
sources:
  - wiki/sources/descriptions/RealThalesGit__JARONA.md
updated: 2026-12-22
confidence: high
---

# JARONA

**JARONA** (`RealThalesGit/JARONA`) is a standalone QuickJS bytecode disassembler and decompiler written in Rust that reconstructs readable, equivalent JavaScript from compiled scripts without requiring a QuickJS installation. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md) It supports both vanilla QuickJS and Frida's fork across releases from late 2019 to 2026, automatically detecting the specific version and endianness. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md)

This tool is highly valuable for security researchers and reverse engineers analyzing packed, decrypted, or obfuscated JavaScript agents inside applications and games. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md)

## Features & Capabilities

- **Decompilation and Disassembly:** Reconstructs readable, equivalent JavaScript code from compiled QuickJS bytecode directly without needing a local QuickJS installation. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md)
- **Frida Support:** Works out-of-the-box with both standard stock QuickJS and Frida's custom QuickJS fork, covering releases ranging from late 2019 to 2026. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md)
- **Automatic Version and Endianness Detection:** Automatically identifies the target QuickJS bytecode version and endianness format to ensure precise parsing. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md)
- **Expression Reconstruction:** Leverages symbolic execution techniques to simplify and reconstruct original JS expressions accurately. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md)
- **Advanced Control-Flow Structuring:** Features sophisticated control-flow structuring algorithms to rebuild readable control flows from raw bytecode structures. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md)
- **Memory Recovery Modes:** Offers specialized analysis modes designed to scan and recover JavaScript scripts directly from memory dumps, heap states, and active runtimes. (source: wiki/sources/descriptions/RealThalesGit__JARONA.md)

## Links

- Repo: https://github.com/RealThalesGit/JARONA

## Related

[[overviews/reverse-engineering]] · [[overviews/mobile-security]] · [[concepts/frida]]
