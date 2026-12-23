---
title: LLVM-Obfuscator
kind: entity
topics: [reverse-engineering, anti-cheat]
sources:
  - wiki/sources/descriptions/atherr977__LLVM-Obfuscator.md
updated: 2026-12-23
confidence: high
---

# LLVM-Obfuscator

**LLVM-Obfuscator** (atherr977) is a modular, verifiable LLVM 21 compile-time code obfuscation and static analysis platform designed to protect software against reverse engineering. Powered by a C++17-based transformation engine, the platform supports multiple input workflows, including direct LLVM intermediate representation (IR) uploads as well as automatic source compilation for C, C++, Python, and Rust. (source: wiki/sources/descriptions/atherr977__LLVM-Obfuscator.md)

## Protection Transforms

The platform features a C++17 transformation engine that implements advanced obfuscation passes to secure binaries against static analysis:

- **[[control-flow-flattening]] (CFF):** Reroutes basic blocks through a dispatcher loop to destroy natural block structure.
- **[[mixed-boolean-arithmetic]] (MBA):** Replaces simple arithmetic operations with complex, equivalent bitwise-arithmetic mixtures.
- **[[string-obfuscation]]:** Encrypts inline literals and decrypts them dynamically at runtime.
- **Instruction Substitution:** Replaces standard instructions with equivalent multi-instruction sequences.

## Interfaces

Users can interact with and orchestrate the obfuscation workflow via three integrated interfaces:
- **CLI:** A .NET-powered command-line tool.
- **Desktop Application:** A cross-platform GUI built with Avalonia.
- **Web Workspace:** A Dockerized Next.js web application for managing files and checking obfuscation results.

## Links

- Repo: https://github.com/atherr977/LLVM-Obfuscator

## Related

[[overviews/reverse-engineering]] · [[overviews/anti-cheat]] · [[control-flow-flattening]] · [[mixed-boolean-arithmetic]] · [[string-obfuscation]] · [[amice]] · [[dll-ollvm]] · [[the-poor-mans-obfuscator]] · [[kagura]] · [[dprotect]]
