---
title: Atole
kind: entity
topics: [graphics-api, game-engine]
sources:
  - wiki/sources/descriptions/Acles007__atole.md
updated: 2026-12-23
confidence: high
---

# Atole

**Atole** (Acles007/atole) is an experimental, open-source DirectX 12 compatibility layer and Mesh Shader emulation workspace written in **Rust** designed to run modern console executables on PCs equipped with legacy or integrated GPUs (such as Tier-0 GPUs) that lack hardware support for mesh shaders and ray tracing. It leverages unified memory architecture (UMA) synchronization, page-fault handling, and low-level system call translation to bridge console graphic pipelines with PC hardware environments. (source: wiki/sources/descriptions/Acles007__atole.md)

## Core Capabilities & Emulation Mechanics

- **Mesh Shader Emulation** — Implements integrated Tier-0 mesh shader emulation coupled with VRAM topology caching, allowing modern games designed with advanced geometry pipelines to run on older or integrated GPUs. (source: wiki/sources/descriptions/Acles007__atole.md)
- **Unified Memory Synchronization** — Utilizes page-fault handling to synchronize unified memory architecture states between host CPU and guest/VRAM boundaries. (source: wiki/sources/descriptions/Acles007__atole.md)
- **System Call Translation** — Features low-level system call translation and offline pipeline state object (PSO) prewarming to minimize runtime stuttering and translation overhead. (source: wiki/sources/descriptions/Acles007__atole.md)
- **Stability Guardrails** — Implements AMD graphics stability guardrails, HLSL replacement shaders for alternative lighting fallbacks, and memory watchdog mechanisms to maintain high runtime resilience and prevent device crashes. (source: wiki/sources/descriptions/Acles007__atole.md)

## Emulation and Compatibility Context

Atole serves as a key compatibility bridge for game preservation and legacy hardware compatibility, allowing next-generation console and DirectX 12 graphics architectures to execute seamlessly on low-tier or outdated PC hardware. It complements other translation and emulation layers such as [[concepts/compatibility-layer | Compatibility Layer]], which translate console graphics commands into standard APIs.

## Links

- Repo: https://github.com/Acles007/atole

## Related

[[overviews/graphics-api]] · [[concepts/compatibility-layer]] · [[entities/vicecore]] · [[entities/gpu-downgrader-rs]]
