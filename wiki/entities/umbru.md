---
title: UmBru
kind: entity
topics: [anti-cheat, reverse-engineering]
sources:
  - wiki/sources/descriptions/1stheend__UmBru.md
updated: 2026-12-22
confidence: high
---

# UmBru

UmBru (also referred to as UmBra) is an open-source Portable Executable (PE) protection toolkit and independent first-stage loader designed to secure Windows binaries against reverse engineering, static analysis, and tampering. It serves as a comprehensive demonstration of binary protection layers for game security researchers and anti-cheat developers, and is compatible with VMProtect and Themida. (source: wiki/sources/descriptions/1stheend__UmBru.md)

## Core Mechanisms

UmBru integrates a wide suite of advanced defensive and obfuscation layers:

*   **Runtime Decryption:** Utilizes a position-independent injection stub to dynamically decrypt executable sections at runtime.
*   **Import Address Table (IAT) Reconstruction:** Resolves imports dynamically using Process Environment Block (PEB) export hash resolution to defeat static import analysis.
*   **Lazy Decryption:** Supports `PAGE_GUARD` and Vectored Exception Handling (VEH) lazy decryption alongside a localized region gate.
*   **Memory Integrity Monitoring:** Integrates xxHash32-based memory integrity checks scheduled via a polymorphic check scheduler.
*   **Active Defense Suite:** Features multi-signal anti-debugging, virtual machine detection, and anti-hooking validation.
*   **Heuristic Decision Engine:** Leverages a weighted threat-scoring decision engine to evaluate potential tampering or security threats.
*   **Resource Encryption:** Restores encrypted resource leaves dynamically.

## Links

- Repo: https://github.com/1stheend/UmBru

## Related

*   [[overviews/anti-cheat]]
*   [[overviews/reverse-engineering]]
*   [[concepts/vmprotect]]
