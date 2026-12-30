---
title: Rust-CheatEngine-MCP
kind: entity
topics: [game-hacking, reverse-engineering, ai]
sources:
  - wiki/sources/descriptions/XoRLiO__Rust-CheatEngine-MCP.md
updated: 2026-12-30
confidence: medium
---

# Rust-CheatEngine-MCP

**Rust-CheatEngine-MCP** (`XoRLiO/Rust-CheatEngine-MCP`) is a zero-dependency native Windows x64 plugin for **Cheat Engine 7.5 and 7.6**. It hosts an AI-oriented **Model Context Protocol** server, a local web dashboard, and a per-game knowledge base so clients such as Cursor, Claude Desktop, and Windsurf can drive live process analysis. The project is written primarily in **Rust**, with a small embedded **Lua** helper. (source: wiki/sources/descriptions/XoRLiO__Rust-CheatEngine-MCP.md)

README lane: Cheat — Cheat Engine plugins — native Rust CE plugin hosting an MCP server, web UI, Mono/Unity/.NET introspection, and Unreal Engine reflection.

## Architecture

The plugin uses a hybrid design. A Tokio and Axum HTTP/SSE layer, plus native memory, PE, iced-x86 disassembly, AOB and pointer scanning, and Unreal Engine **4.25 through 5.5** reflection, runs on background threads. Cheat Engine internals such as MemScan, Auto Assembler, debugging, DBK and DBVM, and Mono, Unity, and .NET introspection run through a main-thread Lua bridge. (source: wiki/sources/descriptions/XoRLiO__Rust-CheatEngine-MCP.md)

## Tool surface

The MCP surface covers memory read and write with a persistent patch journal, capability profiles, AOB and pointer analysis, disassembly, breakpoint debugging, and engine-specific introspection. The stated audience is reverse engineers and game security researchers who want LLM-assisted memory inspection, runtime analysis, and Cheat Engine automation on local Windows targets. (source: wiki/sources/descriptions/XoRLiO__Rust-CheatEngine-MCP.md)

## Positioning

Sits beside official [[cheat-engine-mcp]] (CheatEngineNet; CE 7.7 x64; C# in-process plugin + stdio gateway), community bridges such as [[cheatengine-mcp-bridge]] (named pipe + Lua/FastMCP) and [[ce-mcp-plugin]] (Eruditi; C + Lua async TCP), and the official in-CE LLM extension [[aitools]]. Unlike [[memmcp]] or [[pcengine]], this path is a native CE plugin that drives the live CE host rather than a standalone memory laboratory. Complements other CE agent bridges such as [[dsh-cheatengine]].

## Links

- Repo: https://github.com/XoRLiO/Rust-CheatEngine-MCP

## Related

[[cheat-engine]] · [[cheat-engine-mcp]] · [[cheatengine-mcp-bridge]] · [[ce-mcp-plugin]] · [[aitools]] · [[dsh-cheatengine]] · [[memmcp]] · [[pcengine]] · [[overviews/cheat]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[concepts/ai]]
