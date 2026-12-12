---
title: S2Arm
kind: entity
topics: [emulation, reverse-engineering, mobile-security]
sources:
  - wiki/sources/descriptions/jhaizhou-ops__S2Arm.md
updated: 2026-12-12
confidence: medium
---

# S2Arm

**S2Arm** is an open-source compatibility layer and launcher suite designed to run user-provided Nintendo Switch games natively on iOS, macOS, and Android devices. Unlike high-level emulation solutions that interpret guest instructions on a virtual machine, S2Arm works by rewriting game code into native ARM64 instructions that execute directly on the host ARM64 processor, minimizing virtualization overhead. (source: wiki/sources/descriptions/jhaizhou-ops__S2Arm.md)

## Key Features

- **Binary Translation:** Rewrites Nintendo Switch guest executable code directly into native ARM64 instructions for direct execution on the host processor.
- **Graphics Translation:** Maps console graphics APIs directly to native Metal on Apple Silicon (iOS, macOS) and native Vulkan on Android devices.
- **Shader Precompilation:** Integrates precompiled shader libraries to eliminate runtime compilation stuttering in-game.
- **Save States:** Supports instant save-state snapshots to capture, persist, and restore active game states dynamically.
- **s2armctl:** An AI-driven control interface (`s2armctl`) designed for automated game deployment, runtime diagnostics, and orchestration. (source: wiki/sources/descriptions/jhaizhou-ops__S2Arm.md)

## Applications

S2Arm serves as a high-performance gaming environment for mobile and desktop systems. It provides game security researchers, reverse engineers, and emulation enthusiasts with a robust testing ground for inspecting runtime state, tracing behavior, and analyzing binary translation. (source: wiki/sources/descriptions/jhaizhou-ops__S2Arm.md)

## Links

- Repo: https://github.com/jhaizhou-ops/s2arm

## Related

[[concepts/compatibility-layer]] · [[overviews/emulation]] · [[overviews/mobile-security]] · [[overviews/reverse-engineering]]
