---
title: vmp-lazy-unpack
kind: entity
topics: [reverse-engineering]
sources:
  - wiki/sources/descriptions/x86rc__vmp-lazy-unpack.md
updated: 2026-12-12
confidence: high
---

# vmp-lazy-unpack

[x86rc/vmp-lazy-unpack](https://github.com/x86rc/vmp-lazy-unpack) is an emulation-based unpacker and import resolver designed for Windows executables protected by VMProtect 3.x. Written in Rust, it utilizes a custom, high-performance x86 emulator to simulate the unpacking process and Windows environment without requiring a debugger or live memory dumping. (source: wiki/sources/descriptions/x86rc__vmp-lazy-unpack.md)

## Core Features

*   **Emulator-Based Unpacking:** Simulates the Windows environment and unpacks VMProtect 3.x binaries (both 32-bit and 64-bit) without attaching a debugger or taking live memory dumps. (source: wiki/sources/descriptions/x86rc__vmp-lazy-unpack.md)
*   **Import Resolution:** Rebuilds the Import Address Table (IAT) and patches recognized import stubs by tracking API and system call execution within the emulated context. (source: wiki/sources/descriptions/x86rc__vmp-lazy-unpack.md)
*   **PE Reconstruction:** Automatically restores code sections, fixes exception tables, and dumps the fully unpacked executable to disk. (source: wiki/sources/descriptions/x86rc__vmp-lazy-unpack.md)

This tool is primarily intended for reverse engineers, security researchers, and deobfuscation analysts dealing with packed software. It serves as a crucial component of automated unpacking and "Fix VMP" workflows, such as being integrated into the [[codex-vmprotect-unpack-skill]] LLM-guided workflow. (source: wiki/sources/descriptions/x86rc__vmp-lazy-unpack.md)

## Links

- Repo: https://github.com/x86rc/vmp-lazy-unpack

## Related

[[overviews/reverse-engineering]] · [[vmprotect]] · [[codex-vmprotect-unpack-skill]] · [[vmpunpack]] · [[vmp-unpacker]] · [[vmprotect-dumper]]
