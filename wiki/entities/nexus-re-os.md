---
title: NEXUS-RE OS
kind: entity
topics: [reverse-engineering, mobile-security]
sources:
  - wiki/sources/descriptions/overkazaf__nexus-re-os.md
updated: 2026-12-27
confidence: medium
---

# NEXUS-RE OS

**NEXUS-RE OS** ([overkazaf/nexus-re-os](https://github.com/overkazaf/nexus-re-os)) is a bootable 64-bit, four-core bare-metal operating system for QEMU, built for reverse engineering heavily protected binaries that defeat user-mode tools such as Frida and Unidbg. It is written mainly in freestanding C++20, with x86-64 assembly and Python host tooling. (source: wiki/sources/descriptions/overkazaf__nexus-re-os.md)

## Static analysis

- **Targets:** x86-64 ELF, Win64 PE, ARM64, and RISC-V 64 binaries.
- **Recovery:** disassembly, function recovery, and SSA-based pseudo-C decompilation.
- **Deeper analysis:** angr-style constraint solving, snapshot fuzzing, and vulnerability auditing.

(source: wiki/sources/descriptions/overkazaf__nexus-re-os.md)

## Ring-0 engines

- **Hooks:** Frida-style hooks placed through hardware debug registers, so target code is not modified.
- **Timing:** RDTSC virtualization.
- **Unpacking:** capture of multi-stage self-modifying code.
- **Offline work:** loads process memory snapshots for later analysis.

(source: wiki/sources/descriptions/overkazaf__nexus-re-os.md)

## Android native libraries

- **Environment emulation:** JNI calls, raw ARM64 system calls, and consistent ProcFS data.
- **Honeypot detection:** flags branches that return fake signatures.
- **Rebuilding:** reconstructs packed shared objects whose section headers have been wiped.

(source: wiki/sources/descriptions/overkazaf__nexus-re-os.md)

## Extension and export

Hot-loadable C++ plugins, MCP tool schemas for AI agents, and export of recovered algorithms as C99 or Python code. (source: wiki/sources/descriptions/overkazaf__nexus-re-os.md)

## Research relevance

Useful for studying anti-debugging, anti-instrumentation, and packing techniques. (source: wiki/sources/descriptions/overkazaf__nexus-re-os.md)

Two limits to keep in mind when citing results (wiki analysis, not project claims):

- Android behavior is seen through emulated JNI, system calls, and ProcFS, so a trace describes the modeled environment, not a physical device. Record it as such; see [[static-runtime-evidence]].
- x86 has only four debug-register address slots per logical processor, so register-based hooks trade hook count for leaving code bytes intact. How the project handles this limit is not stated in the source.

## Links

- Repo: https://github.com/overkazaf/nexus-re-os

## Related

[[dynamic-binary-instrumentation]] · [[static-runtime-evidence]] · [[stackplz]] · [[panda]] · [[triton]] · [[d810g]] · [[ponce4ghidra]] · [[vulnhunter4ghidra]] · [[overkazaf__unpack]] · [[overkazaf__reverse-engineering]] · [[overviews/reverse-engineering]] · [[overviews/mobile-security]]
