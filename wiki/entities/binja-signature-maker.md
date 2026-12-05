---
title: binja-signature-maker
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/RenderPipelineExt__binja-signature-maker.md
updated: 2026-12-05
confidence: medium
---

# binja-signature-maker

Rust Binary Ninja plugin that generates and locates unique byte patterns (signatures) at functions or arbitrary code locations. For a selected address it searches the instruction stream to build the **shortest unique** signature; it can also derive compact patterns at sites that reference a target and scan the full image for IDA-style or custom-formatted patterns. Relocations and address operands can be wildcarded so signatures stay valid across rebuilds of game or anti-cheat modules. (source: wiki/sources/descriptions/RenderPipelineExt__binja-signature-maker.md)

Output formats include IDA, x64dbg, C/Rust byte arrays with masks, plus user-defined templates (symbols, addresses, pattern-scanner modifiers such as RIP-relative resolution). Typical uses: stable function identification, runtime pattern scanning, and porting offsets between binary versions.

Compared with Python [[binja-sigmaker]], this plugin emphasizes shortest-unique construction, whole-image search, reference-site signatures, and richer export templates in Rust.

## Links

- Repo: https://github.com/RenderPipelineExt/binja-signature-maker

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[binja-sigmaker]] · [[bndb2pat]] · [[ida-sigmaker]] · [[sigmakerex]] · [[signature-forge]] · [[hyara]]