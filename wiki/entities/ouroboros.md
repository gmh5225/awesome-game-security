---
title: Ouroboros
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/Hexorg__Ouroboros.md
updated: 2026-12-30
confidence: medium
---

# Ouroboros

**Symbolic-execution decompiler** written in **Rust** for recovering high-level program structure from binaries. Design emphasizes **constraint tracking**, **expression rewriting**, and **structured control-flow reconstruction** beyond classic SSA-only lifting approaches. Includes processor specification assets and a modern frontend stack for interactive analysis. Targets reverse-engineering researchers and developers exploring advanced decompilation techniques. (source: wiki/sources/descriptions/Hexorg__Ouroboros.md)

Complements Rust-native peers [[kuna]] and [[oxidizer]] by focusing on symbolic-execution-driven structure recovery rather than Ghidra porting or angr acceleration. Distinct from [[entities/alexios-angel__ouroboros|Ouro]] (alexios-angel/ouroboros), a Python/Rust SLEIGH p-code decompiler that emits C, C++, or Rust and includes modeled-OS emulation.

## Links

- Repo: https://github.com/Hexorg/Ouroboros

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[kuna]] · [[oxidizer]] · [[neverd]] · [[retdec]] · [[enigma]] · [[decbench]]
