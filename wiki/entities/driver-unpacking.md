---
title: driver-unpacking
kind: entity
topics: [windows-kernel, reverse-engineering]
sources:
  - wiki/sources/descriptions/mrexodia__driver_unpacking.md
updated: 2026-12-10
confidence: medium
---

# driver-unpacking

A lightweight, user-mode emulation framework designed to execute and analyze Windows kernel drivers within a user-mode environment. It features a utility that converts kernel-mode driver binaries into standard user-mode executables by modifying Portable Executable (PE) header properties. Written primarily in C++, the framework provides mocked or emulated implementations of critical Windows kernel modules, such as `ntoskrnl.exe`, `hal.dll`, `fltmgr.sys`, and `cng.sys`, to satisfy driver import dependencies. This enables security researchers and reverse engineers to unpack, analyze, and debug kernel-mode software directly inside user-mode debuggers like x64dbg without requiring a dedicated virtual machine or a kernel debugging configuration. (source: wiki/sources/descriptions/mrexodia__driver_unpacking.md)

## Links

- Repo: https://github.com/mrexodia/driver_unpacking

## Related

[[overviews/windows-kernel]] · [[overviews/reverse-engineering]] · [[concepts/malware-analysis]] · [[concepts/static-analysis]]
