---
title: xref
kind: entity
topics: [reverse-engineering, game-engine]
sources:
  - wiki/sources/descriptions/alex09x__xref.md
updated: 2026-12-11
confidence: high
---

# xref

**xref** is an ultra-fast, zero-index binary analysis and reverse engineering tool written in pure Rust. It supports ELF, Mach-O, and PE binaries, as well as .NET assemblies and Unity IL2CPP games across multiple architectures. (source: wiki/sources/descriptions/alex09x__xref.md)

Rather than relying on upfront database indexing, the tool extracts function boundaries dynamically from unwind tables and executes parallel queries over multi-core processors to resolve cross-references in fully stripped binaries. It provides advanced features including struct layout recovery, program slicing, static deobfuscation, and assembly lifting to structured, typed pseudo-C.

Additionally, the tool integrates live Linux process inspection, providing a high-performance, scriptable utility designed for reverse engineers, security researchers, and autonomous AI agents.

## Links

- Repo: https://github.com/alex09x/xref

## Related

[[overviews/reverse-engineering]] · [[concepts/il2cpp]]
