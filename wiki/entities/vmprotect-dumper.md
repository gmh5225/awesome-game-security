---
title: VMProtect Dumper
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/nelj14__vmprotect-dumper.md
  - wiki/sources/descriptions/whoamicrash__VMProtectDumper.md
updated: 2026-12-21
confidence: medium
---

# VMProtect Dumper

An automated payload extractor, live-memory process dumper, and Portable Executable (PE) repair tool designed to unpack and reconstruct binaries protected by VMProtect (supporting EXE and DLL targets across x86/x64). Written in C (WinAPI-only), the tool monitors process memory to capture the original entry point (OEP) via thread context and C Runtime pattern scanning, detects unpacked sections, and automatically reconstructs the Import Address Table (IAT) with slot mapping and thunk following. (source: wiki/sources/descriptions/nelj14__vmprotect-dumper.md, wiki/sources/descriptions/whoamicrash__VMProtectDumper.md)

The utility features dynamic memory harvesting with rolling executable region tracking outside the original image layout, anti-monitoring and virtualization bypasses, behavioral trigger monitoring, and optional integration with **[[pe-sieve]]** or IOC string extraction. Recompiled or packaged artifacts can be saved to a password-protected archive for safe post-processing and static analysis in tools like IDA Pro or Ghidra. (source: wiki/sources/descriptions/nelj14__vmprotect-dumper.md, wiki/sources/descriptions/whoamicrash__VMProtectDumper.md)

Memory-first unpack sibling to debugger-driven [[vmp-unpacker]], Python sogen emulation via [[vmpunpack]], and .NET runtime dump via [[vmunprotect-dumper]]. Pair output with Fix VMP devirt tooling such as [[novmpy]], [[vmplift]], or [[vmprotect-devirtualization]] when virtualized handlers remain.

## Links

- Repo: https://github.com/nelj14/vmprotect-dumper
- Original/Alternative Repo: https://github.com/whoamicrash/VMProtectDumper

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[vmprotect]] · [[vmp-unpacker]] · [[vmpunpack]] · [[vmunprotect-dumper]] · [[pe-sieve]] · [[dumpepe]] · [[unpacker]]
