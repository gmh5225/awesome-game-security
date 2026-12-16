---
title: Shifting Codes Python Port
kind: entity
topics: [reverse-engineering, anti-cheat]
sources:
  - wiki/sources/descriptions/expend20__shifting-codes-python-port.md
updated: 2026-12-16
confidence: medium
---

# Shifting Codes Python Port

**Python port of Pluto, Polaris, riscy-business, and VMwhere LLVM obfuscation passes** (expend20). This project provides a Python-based implementation of several prominent LLVM-based obfuscation frameworks using `llvm-nanobind` bindings. It implements advanced software protection and compiler-level security passes, making these techniques accessible and configurable through Python. (source: wiki/sources/descriptions/expend20__shifting-codes-python-port.md)

## Key Protection Passes

- **Control Flow Flattening (CFF)** — Reroutes the control flow graph of functions through a central dispatcher to obscure the original control structures.
- **Mixed Boolean-Arithmetic (MBA)** — Translates simple arithmetic operations into complex, equivalent mixes of boolean and arithmetic operators, simplified and verified using the Z3 theorem prover.
- **Instruction Substitution** — Replaces standard instructions with equivalent sequences of more complex instructions.
- **Anti-Disassembly** — Emits patterns that confuse disassemblers and static analysis tools.
- **RISC-V Inspired Virtualization** — Virtualizes code blocks by compiling them into custom bytecode executed by a RISC-V inspired software virtual machine interpreter.

## PyQt6 Visualization Interface

The repository includes a custom **PyQt6-based visualization UI** that allows security researchers and compiler engineers to examine, edit, and analyze intermediate representation (IR) transformations in real-time. This interactive tool helps visualize the structural impact of different obfuscation passes on the LLVM IR.

## Use Case

A powerful utility for game security engineers, malware analysts, and compiler-security researchers looking to study, benchmark, or build software protection mechanisms directly within a Python workflow.

## Links

- Repo: https://github.com/expend20/shifting-codes-python-port

## Related

[[overviews/reverse-engineering]] · [[concepts/control-flow-flattening]] · [[concepts/mixed-boolean-arithmetic]] · [[concepts/vmprotect]]
