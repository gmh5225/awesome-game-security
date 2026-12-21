---
title: Kore Craft Anything
kind: entity
topics: [reverse-engineering, game-hacking, game-development]
sources:
  - wiki/sources/descriptions/piortdevofc__kore-craft-anything.md
updated: 2026-12-21
confidence: medium
---

# Kore Craft Anything

**Kore Craft Anything** is a TypeScript and PowerShell-based integration suite that connects the **Craft Anything** pure-Rust reverse engineering engine into the Kore platform. It exposes a global agent skill, a project-specific plugin, and a persistent Model Context Protocol (MCP) server configuration, enabling AI agents and automated workflows to perform headless static analysis, binary analysis, and asset extraction without relying on traditional heavy disassemblers such as IDA Pro or Ghidra. (source: wiki/sources/descriptions/piortdevofc__kore-craft-anything.md)

## Capabilities

- **Engine Toolset** — Integrates a pure-Rust command-line engine packing over 300 built-in tools for file triage, disassembly, decompilation, asset unpacking, and website capture.
- **Process Management** — Exposes a unified command-line wrapper with comprehensive process-tree timeout management to guarantee execution stability during automated analysis runs.
- **Persistent Context** — Runs a persistent MCP session server that retains active target context, allowing agents to maintain and query state across successive analysis stages.
- **Multi-Format Extraction** — Unpacks game assets from major engines including Unity, Unreal Engine, and Godot, facilitating clean-room software reconstruction and automated asset triage.

## Use Cases

1. **Game Security Research** — Headless static analysis of executables, DLLs, and mobile applications.
2. **Asset Recovery** — Unpacking and reconstructing compiled resources from Unity, Unreal, and Godot game binaries.
3. **Automated Clean-Room Reconstruction** — Orchestrated decompilation and asset mapping for software preservation and compatibility-layer development.

## Links

- Repo: https://github.com/piortdevofc/kore-craft-anything

## Related

[[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[overviews/game-development]] · [[concepts/ai]] · [[concepts/static-analysis]]
