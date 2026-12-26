---
title: PCEngine
kind: entity
topics: [game-hacking, reverse-engineering, game-development, ai]
sources:
  - wiki/sources/descriptions/itay2405__PCEngine.md
updated: 2026-12-26
confidence: high
---

# PCEngine

**PCEngine** (itay2405/PCEngine) is an interactive memory laboratory, debugger, and game reverse engineering workspace designed for analyzing memory, debugging code, and developing cheats on Windows. Built primarily in C#, it features automatic game engine inspection and Model Context Protocol (MCP) server integration for AI-driven automation. (source: wiki/sources/descriptions/itay2405__PCEngine.md)

## Capabilities

- **Automatic Game Engine Inspection:** Automatically retrieves class and field names for popular game engines including Unity, Unreal Engine, Godot, REDengine, and Lua, allowing users to target game variables by name.
- **Interactive Debugger & Decompiler:** Features interactive debugging, guided memory scanning, and function decompilation into readable pseudocode.
- **Speedhacking & Cheat Development:** Includes support for speedhacking, memory editing, and live reverse engineering.
- **MCP Server Integration:** Integrates a Model Context Protocol (MCP) server, allowing external AI agents to programmatically automate memory scanning, debugging, and reverse engineering tasks. (source: wiki/sources/descriptions/itay2405__PCEngine.md)

## Architecture

- **C# Native Development:** Built as a Windows-native desktop application leveraging C# for its user interface and core memory scanning / debugging workspace.
- **Multi-Engine Support:** Integrates specific inspection capabilities to interact with .NET, Unity (Mono/IL2CPP), Unreal Engine, Godot, REDengine, and Lua execution environments. (source: wiki/sources/descriptions/itay2405__PCEngine.md)

## Role in the README map

Listed under **Cheat** as an interactive memory scanner, debugger, and reverse engineering workspace that supports Unity, Unreal, Godot, REDengine, Lua, and .NET targets by name. (source: wiki/sources/descriptions/itay2405__PCEngine.md)

## Links

- Repo: https://github.com/itay2405/PCEngine

## Related

[[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[concepts/ai]] · [[overviews/game-engine]] · [[ai-cheat-engine]]
