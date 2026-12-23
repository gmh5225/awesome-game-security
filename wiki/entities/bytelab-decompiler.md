---
title: ByteLab Decompiler
kind: entity
topics: [reverse-engineering, mobile-security]
sources:
  - wiki/sources/descriptions/LoafyHehe__ByteLab-Decompiler.md
updated: 2026-12-23
confidence: high
---

# ByteLab Decompiler

**ByteLab** (`LoafyHehe/ByteLab-Decompiler`) is an on-device binary analysis and source reconstruction workbench designed for Android and desktop platforms to inspect compiled applications and extract their contents. Implemented primarily in **Kotlin** and **Rust**, the project utilizes format-specific backends to parse and analyze various file formats, including APKs, JVM archives, .NET assemblies, native PE/ELF files, and desktop frameworks such as Unity, Flutter, and Electron. (source: wiki/sources/descriptions/LoafyHehe__ByteLab-Decompiler.md)

ByteLab provides source code reconstruction capabilities for Java, Kotlin, Smali, Python, Lua, and managed .NET. It features an on-device project explorer, SQLite FTS4-powered symbol indexing, and an optional Rust native core for high-performance parsing. The workbench is engineered for security researchers, reverse engineers, and game security professionals conducting mobile application auditing, binary analysis, and malware inspection directly on target devices.

## Key Features & Backends

| Component / Format | Description |
|--------------------|-------------|
| **Core Architecture** | Written in Kotlin and Rust with Jetpack Compose UI and an optional native Rust core |
| **Mobile Backends** | On-device DEX and JVM archive analysis, native APK inspection |
| **Desktop / Binary Formats** | Native PE, ELF, and .NET assembly analysis |
| **Framework Support** | Multi-backend support for Unity, Flutter, and Electron |
| **Source Reconstruction** | Code reconstruction for Java, Kotlin, Smali, Python, Lua, and managed .NET |
| **Symbol Indexing** | Fast symbol search and navigation powered by SQLite FTS4 |

## Links

- Repo: https://github.com/LoafyHehe/ByteLab-Decompiler (An on-device mobile binary analysis and decompiler workbench for Android to inspect DEX, JVM, PE, ELF, and .NET assemblies with native Rust core and Jetpack Compose UI.)

## Related

[[overviews/reverse-engineering]] · [[overviews/mobile-security]] · [[concepts/static-analysis]]
