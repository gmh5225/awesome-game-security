---
title: Rampage
kind: entity
topics: [reverse-engineering, game-hacking, mobile-security]
sources:
  - wiki/sources/descriptions/dsablic__rampage.md
updated: 2026-12-05
confidence: medium
---

# Rampage

**Rampage** (dsablic/rampage) is a Rust binary analysis and decompilation platform exposed as a **CLI** and **Model Context Protocol (MCP) server** so humans and automated agents can explore executables without a traditional GUI. (source: wiki/sources/descriptions/dsablic__rampage.md)

README category: Cheat / RE Tools.

## Formats and targets

Ingests native **ELF**, **PE**, **Mach-O**, and **COFF** images, object files and archives, **Android APK** and **DEX** packages, and bare-metal firmware for **Cortex-M**, **MIPS**, **Xtensa ESP**, and related embedded targets. Aimed at stripped game clients, mobile binaries, and device update images. (source: wiki/sources/descriptions/dsablic__rampage.md)

## Analysis stack

Capabilities include in-house disassembly and data-flow analysis, **Ghidra-backed decompilation** to typed C, signature matching, C++ class and RTTI recovery, **YARA** scanning, firmware carving and diffing, integrity-check inspection, symbolic function evaluation, and persistent analysis caching. Evidence-linked annotations support agent-driven reversing workflows. (source: wiki/sources/descriptions/dsablic__rampage.md)

## Positioning

Sits beside self-contained Rust workbenches ([[binbun]], [[ceasta]]) and multi-format MCP hubs ([[revelix]], [[revenant]], [[reverseport]], [[mcp-reverse]]) by combining paged binary analysis, embedded Ghidra decomp, and firmware/mobile pipelines in one agent-facing CLI/MCP stack rather than wiring a GUI-only Ghidra session. Complements bridge indexes [[awesome-ai-reverse-engineering]] and [[ghidra-mcp]] for game-security and firmware triage.

## Links

- Repo: https://github.com/dsablic/rampage

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[ghidra]] · [[revelix]] · [[revenant]] · [[binary-diffing]] · [[research-rigor]]