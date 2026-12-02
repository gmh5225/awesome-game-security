---
title: Revelix
kind: entity
topics: [reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/isneoz1__revelix.md
updated: 2026-12-02
confidence: medium
---

# Revelix

**Revelix** (isneoz1/revelix) is a universal reverse-engineering platform for human analysts and AI agents: decompile, explore, and explain software through a unified tool registry exposed as an **MCP server**, **CLI**, and local **web UI**. Implementation is primarily **TypeScript on Node.js**. (source: wiki/sources/descriptions/isneoz1__revelix.md)

README category: Cheat / RE Tools.

## Tool surface

The registry exposes **well over a hundred** discrete capabilities—signature verification, SBOM and vulnerability linkage, YARA generation, script deobfuscation, IOC extraction, API-hash resolution, CyberChef-style transform chains, binary diffing, and PCAP analysis with TLS fingerprints—rather than a single-host disassembler bridge. (source: wiki/sources/descriptions/isneoz1__revelix.md)

## Analysis stack

Embeds **Ghidra’s WebAssembly decompiler** for native code across many processor families, plus dedicated pipelines for **Rust**, **.NET**, **Java/Android**, **firmware**, **archives**, and hundreds of other file formats. Targets malware triage, binary and protocol analysis, and broader game-security reversing workflows. (source: wiki/sources/descriptions/isneoz1__revelix.md)

## Safety model

**Safe-by-default:** reads targets locally without executing them unless explicitly allowed—useful for triaging unknown game clients, packers, and third-party modules before dynamic instrumentation. Pair outputs with [[research-rigor]] when driving agent automation. (source: wiki/sources/descriptions/isneoz1__revelix.md)

## Positioning

Sits beside multi-bridge MCP hubs ([[mcp-reverse]], [[rea-unlock]], [[open-reverselab]]) and unified orchestration stacks ([[revenant]], [[reverseport]], [[ceasta]], [[orress]]) by bundling format parsers, decompilation, diffing, and triage helpers in one agent-facing platform instead of wiring many single-purpose MCP servers. Complements the curated bridge index [[awesome-ai-reverse-engineering]].

## Links

- Repo: https://github.com/isneoz1/revelix

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[binary-diffing]] · [[revenant]] · [[mcp-reverse]] · [[rea-unlock]] · [[awesome-ai-reverse-engineering]] · [[research-rigor]]