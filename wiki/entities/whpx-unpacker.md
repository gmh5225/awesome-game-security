---
title: WHPX Unpacker
kind: entity
topics: [reverse-engineering, malware-analysis]
sources:
  - wiki/sources/descriptions/plisskien__WHPX-Unpacker.md
updated: 2026-12-26
confidence: high
---

# WHPX Unpacker

WHPX Unpacker is a hardware-assisted unpacking tool written in Rust that unpacks VMProtect and Themida binaries. It leverages the Windows Hypervisor Platform (WHPX) API to run the protected target program inside a lightweight, isolated guest virtual machine. (source: wiki/sources/descriptions/plisskien__WHPX-Unpacker.md)

## How it works

The tool achieves safe and automated unpacking through the following mechanisms:

1. **Isolated Execution Environment:** By running the protected program inside a lightweight hypervisor-managed guest VM, WHPX Unpacker bypasses anti-debugging and anti-virtualization protections that often interfere with traditional host-based unpackers. (source: wiki/sources/descriptions/plisskien__WHPX-Unpacker.md)
2. **Exception and Instruction Interception:** The hypervisor layer intercepts guest exceptions, system calls, and system instructions to safely control and trace the unpacking process. (source: wiki/sources/descriptions/plisskien__WHPX-Unpacker.md)
3. **OEP Memory Dumping:** Once the application successfully unpacks itself and reaches its Original Entry Point (OEP), the tool dumps the decrypted and reconstructed memory image directly back to the host disk. (source: wiki/sources/descriptions/plisskien__WHPX-Unpacker.md)

This allows malware analysts and security researchers to prepare protected files for static analysis and decompilation without having to manually defeat complex anti-analysis techniques. (source: wiki/sources/descriptions/plisskien__WHPX-Unpacker.md)

## Links

- Repo: https://github.com/plisskien/WHPX-Unpacker

## Related

[[vmprotect]] · [[concepts/dynamic-binary-instrumentation]] · [[overviews/reverse-engineering]]
