---
title: Syntia
kind: entity
topics: [reverse-engineering]
sources:
  - wiki/sources/descriptions/RUB-SysSec__syntia.md
updated: 2026-12-21
confidence: high
---

# Syntia

Syntia is an open-source, program synthesis-based deobfuscation framework designed to recover the semantic meaning of obfuscated assembly code and binary expressions. It executes instruction traces within a black-box emulator to generate random input-output pairs, which are then analyzed using Monte Carlo Tree Search to synthesize semantically equivalent, simplified expressions. (source: wiki/sources/descriptions/RUB-SysSec__syntia.md)

The Python-based framework integrates several major reverse engineering and analysis tools:
- **Unicorn emulator:** Executes the instruction traces to generate random input-output pairs.
- **Capstone disassembler:** Handles disassembly of binary segments.
- **Z3 theorem prover:** Proves the semantic equivalence of synthesized expressions.
- **Miasm symbolic execution engine:** Provides symbolic execution context.

Syntia is primarily used by reverse engineers and security researchers to analyze and defeat complex code obfuscation schemes, such as Mixed Boolean-Arithmetic (MBA), found in commercial protectors or malware.

Complements algebraic simplifiers such as [[cobra]] and [[mbased]], synthesis-based tools such as [[qsynthesis]] and [[promba]], and broader deobfuscation frameworks such as [[msynth]] and [[gamba]].

## Links

- Repo: https://github.com/RUB-SysSec/syntia

## Related

[[mixed-boolean-arithmetic]] · [[overviews/reverse-engineering]] · [[qsynthesis]] · [[promba]] · [[drill-and-join]] · [[msynth]] · [[gamba]] · [[goomba]]
