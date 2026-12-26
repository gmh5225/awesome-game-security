---
title: Relift
kind: entity
topics: [emulation, reverse-engineering]
sources:
  - wiki/sources/descriptions/USA-RedDragon__relift.md
updated: 2026-12-26
confidence: high
---

# relift

**relift** ([USA-RedDragon/relift](https://github.com/USA-RedDragon/relift)) is a static recompilation and compatibility tool written in Rust for running executables and libraries across different source and host platforms. Designed primarily for game preservation, emulation, reverse engineering, and platform compatibility research, it translates supported machine code ahead of time into portable C11. (source: wiki/sources/descriptions/USA-RedDragon__relift.md)

## Translation Pipeline

The tool works by parsing supported machine code ahead of time and translating it into portable C11 code. This C11 code can then be compiled for the host system using standard toolchains like Clang or Zig, bypassing the performance overhead of dynamic interpretation or JIT compilation during execution. (source: wiki/sources/descriptions/USA-RedDragon__relift.md)

## Runtime Library

`relift` features a C-based runtime library that provides the necessary source platform interfaces, including:
- CPU instruction decoders
- High-level emulation (HLE) services
- Graphics and audio renderers (source: wiki/sources/descriptions/USA-RedDragon__relift.md)

This runtime ensures that the translated binaries can interact with the host system while maintaining the API expectations of the original platform.

## Research and Preservation

`relift` serves as a generic framework for static binary recompilation, supporting retro-console preservation, cross-platform play, and reverse engineering study. It establishes a structured boundary between the lifted guest logic and the host platform shims, aligning with [[static-runtime-evidence]] validation guidelines. (source: wiki/sources/descriptions/USA-RedDragon__relift.md)

## Links

- Repo: https://github.com/USA-RedDragon/relift

## Related

[[static-runtime-evidence]] · [[overviews/emulation]] · [[overviews/reverse-engineering]]
