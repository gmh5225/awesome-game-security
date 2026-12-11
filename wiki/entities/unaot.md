---
title: unaot
kind: entity
topics: [reverse-engineering]
sources:
  - wiki/sources/descriptions/cocomelonc__unaot.md
updated: 2026-12-10
confidence: high
---

# unaot

**unaot** is a static parser and reverse-engineering tool written in C for **WebAssembly Micro Runtime (WAMR)** ahead-of-time compiled (`.aot`) container files. It parses the proprietary container format to extract headers, sections, target architectures, export tables, and relocation data without executing the embedded native machine code. (source: wiki/sources/descriptions/cocomelonc__unaot.md)

By reconstructing symbols and cross-references from relocation groups, the tool maps function boundaries and native text offsets to facilitate binary analysis. It also provides Java and Python loader scripts for Ghidra to automate the disassembly, mapping, and naming of functions inside these WebAssembly AOT modules.

The tool serves security researchers and reverse engineers analyzing WebAssembly-based IoT firmware, edge applications, and custom gaming cartridges.

## Links

- Repo: https://github.com/cocomelonc/unaot

## Related

[[overviews/reverse-engineering]] · [[ghidra]] · [[wasm-ceserver]] · [[webcheat]] · [[pyre]]
