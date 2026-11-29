---
title: PE Obfuscation Detection
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/gem3match-dev__pe-obfuscation-detection.md
updated: 2026-11-29
confidence: medium
---

# PE Obfuscation Detection

Python toolkit and library for spotting **single-byte XOR obfuscation** in PE executable code sections and recovering the key. Each section is scored with Shannon entropy alongside Capstone-driven x86/x64 disassembly coverage: XOR leaves entropy unchanged while collapsing how much of the section decodes as real instructions, so coverage diverges from entropy-only packer heuristics. (source: wiki/sources/descriptions/gem3match-dev__pe-obfuscation-detection.md)

Includes `detect_obfuscation.py` for side-by-side measurement, `peunxor.py` to brute-force all 255 byte keys and write back a verified plaintext section, and published benchmarks contrasting this approach with entropy-only detectors such as entropystrip and packerscope. Dependencies: Python with **pefile** and **Capstone**; pip-installable **peobf** CLI and a Windows GUI release (**PE Doctor Pro**) extend the same workflow for malware analysts, reverse engineers, and triage of suspicious game or system DLLs and EXEs.

Complements entropy-first packer fingerprinters ([[packpeek]], [[unpacker]]) and Ghidra/Binary Ninja obfuscation heuristics ([[ghidra-obfuscation-detection]], [[obfuscation-detection]]) when the protection is lightweight XOR on code sections rather than full packers or VM virtualization.

## Links

- Repo: https://github.com/gem3match-dev/pe-obfuscation-detection

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[packpeek]] · [[unpacker]] · [[ghidra-obfuscation-detection]] · [[obfuscation-detection]] · [[pe-bear]] · [[totalpe2]]