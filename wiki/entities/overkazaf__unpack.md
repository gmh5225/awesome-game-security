---
title: overkazaf/unpack
kind: entity
topics: [reverse-engineering, mobile-security, anti-cheat]
sources:
  - wiki/sources/descriptions/overkazaf__unpack.md
updated: 2026-12-25
confidence: high
---

# overkazaf/unpack

**UNPACK** is a commercial-grade Android APK unpacker, DEX repair tool, and mobile reverse engineering workbench. It is designed to assist security researchers, game anti-cheat analysts, and mobile malware auditors in identifying, extracting, repairing, and auditing protected Android applications. (source: wiki/sources/descriptions/overkazaf__unpack.md)

## Core Capabilities

- **Zero-Device Static Triage:** Static inspection of APK structure and properties without executing samples on active devices.
- **Dynamic Unpacking Engines:** Automates payload extraction using three integrated dynamic engines:
  - **Memory:** Extracting decrypted components directly from volatile process memory.
  - **Frida:** Utilizing dynamic instrumentation hooks to intercept decryption routines.
  - **eBPF:** Capturing unpacking operations and file creations via system call tracepoints at the kernel boundary.
- **Detection Engine:** High-precision detection of thirty prominent packer vendors and eight cross-platform frameworks.
- **DEX Repair Pipeline:** A comprehensive ten-step adversarial DEX reconstruction and repair pipeline to restore disassembled and corrupted dex files.
- **Dalvik Disassembler:** An offline-first disassembler for parsing Dalvik bytecode.
- **Compliance Reporting:** Automated generation of SARIF (Static Analysis Results Interchange Format) and HTML compliance reports.

## Links

- Repo: https://github.com/overkazaf/unpack

## Related

[[overviews/mobile-security]] · [[mobile-anti-cheat]] · [[overviews/reverse-engineering]] · [[unpacker]] · [[android-unpacker]] · [[disrobe]]
