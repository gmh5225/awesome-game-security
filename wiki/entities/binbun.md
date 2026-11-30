---
title: Binbun
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/dmaivel__binbun.md
updated: 2026-11-30
confidence: medium
---

# Binbun

**Binbun** (dmaivel/binbun) is an open-source platform for analyzing native executables and decompiling them to readable C. Delivered as a desktop GUI, command-line tools, a Python package, and a C library, it targets reverse engineers and security researchers dissecting game clients, protectors, and other compiled software. (source: wiki/sources/descriptions/dmaivel__binbun.md)

README category: Cheat / RE Tools.

## Pipeline

The implementation is a **Rust workspace** with modular crates for disassembly, lifting, control-flow recovery, SSA, type inference, and decompilation for **x86-64** and **AArch64** on **ELF**, **PE**, and **Mach-O** binaries. (source: wiki/sources/descriptions/dmaivel__binbun.md)

## Debugger and collaboration

**gdbserver-style** helpers support live debugging. Collaborative review features include findings, shared sessions (including **E2EE**), and library **signature packs** for faster triage on stripped or partially labeled binaries.

## MCP and benchmarks

An **MCP interface** lets automated agents decompile, verify, and trace code. Benchmarks in the tree compare Binbun against Ghidra, IDA, and angr. (source: wiki/sources/descriptions/dmaivel__binbun.md)

## Positioning

Complements all-in-one workbenches such as [[ceasta]] and MCP bridges such as [[binary-ninja-headless-mcp]], [[revenant]], and [[harness-for-rea]] with a Rust-native lift-to-C stack, collaborative review, and agent-facing MCP—without chaining separate GUI tools.

## Links

- Repo: https://github.com/dmaivel/binbun

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[ceasta]] · [[enigma]] · [[disrobe]] · [[decbench]] · [[awesome-ai-reverse-engineering]] · [[covirt]] · [[ntoseye]]