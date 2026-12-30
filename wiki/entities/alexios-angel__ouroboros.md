---
title: Ouro
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/alexios-angel__ouroboros.md
updated: 2026-12-30
confidence: medium
---

# Ouro

**Ouro** (alexios-angel/ouroboros) is a decompiler that reads compiled machine-code programs and writes them back as readable C, C++, or Rust. It is implemented in Python with a fast Rust core, lifts processor instructions using Ghidra SLEIGH p-code, and reconstructs variables, types, and structured control flow such as if, while, and switch. (source: wiki/sources/descriptions/alexios-angel__ouroboros.md)

The toolkit deobfuscates mixed boolean-arithmetic, opaque predicates, control-flow flattening, and code decrypted at runtime. It can emulate binaries against modeled Linux, Windows, and macOS environments with reverse debugging. Inputs include ELF, PE, Mach-O, firmware images, and bytecode such as Java, Python, and JavaScript. Reverse engineers and security analysts use it to inspect stripped binaries, recover lost source, and study program behavior on the host machine. (source: wiki/sources/descriptions/alexios-angel__ouroboros.md)

README lane: Cheat → Decompiler — lifts machine code to readable C, undoes compiler tricks and obfuscation, emulates programs, and can run Ghidra Python scripts.

Distinct from Hexorg/[[entities/ouroboros]], a separate Rust symbolic-execution decompiler. Complements SLEIGH/Ghidra-lineage peers such as [[kuna]] and [[ghidra]], and other machine-code decompilers such as [[retdec]] and [[oxidizer]]. Deobfuscation claims sit beside [[mixed-boolean-arithmetic]] and [[control-flow-flattening]]; treat decompiled C as a reconstruction under [[binary-evidence]].

## Links

- Repo: https://github.com/alexios-angel/ouroboros

## Related

[[overviews/reverse-engineering]] · [[overviews/cheat]] · [[overviews/game-hacking]] · [[entities/ouroboros]] · [[kuna]] · [[ghidra]] · [[retdec]] · [[oxidizer]] · [[mixed-boolean-arithmetic]] · [[control-flow-flattening]] · [[binary-evidence]]
