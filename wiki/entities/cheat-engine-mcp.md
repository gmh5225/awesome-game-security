---
title: CheatEngine.Mcp
kind: entity
topics: [game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/CheatEngineNet__CheatEngine.Mcp.md
updated: 2026-12-03
confidence: medium
---

# CheatEngine.Mcp

**CheatEngine.Mcp** (CheatEngineNet/CheatEngine.Mcp) is the official **Cheat Engine 7.7 x64** integration that exposes live CE sessions to **MCP-compatible AI clients** through a large catalog of structured automation tools. A **C# in-process plugin** loads inside CE and serves **authenticated loopback HTTP** backends; a **standalone stdio gateway** lets one client route calls to explicitly selected engine instances. PowerShell scripts drive the build. (source: wiki/sources/descriptions/CheatEngineNet__CheatEngine.Mcp.md)

Tool coverage spans process and module inspection, memory read/write and snapshots, value and **AOB** scans, pointer chains, disassembly, structure and cheat-table management, **Mono** and **.NET** inspection, offline **IL2CPP** metadata search, debugger operations, **Auto Assembler**, and **Lua** scripting—**200+** MCP tools in the README map.

Primary audience: reverse engineers, game security researchers, and analysts who want **schema-driven, AI-assisted** control over live memory investigation and debugging while retaining manual judgment about targets and safety settings.

## Architecture

| Component | Role |
|-----------|------|
| **CE in-process plugin** | Hosts authenticated loopback HTTP MCP backend inside a running CE 7.7 x64 instance |
| **Stdio gateway** | Standalone process; MCP stdio front-end routes to user-selected CE instances |
| **Tool surface** | Structured MCP tools mirroring CE scan, debug, disasm, managed-runtime, and scripting workflows |

## Positioning

Sits beside community bridges [[cheatengine-mcp-bridge]] (named-pipe + Python FastMCP + Lua worker) and [[ce-mcp-plugin]] (Eruditi; C/Lua async TCP commands). Unlike [[memmcp]] (standalone Python CE-like MCP without full CE runtime), this stack is **official CheatEngineNet** tooling aligned with [[cheat-engine-client]] on **CE 7.7** and targets full CE feature depth rather than a minimal memory-only API.

## Links

- Repo: https://github.com/CheatEngineNet/CheatEngine.Mcp

## Related

[[cheat-engine]] · [[cheat-engine-client]] · [[cheatengine-mcp-bridge]] · [[ce-mcp-plugin]] · [[memmcp]] · [[harness-for-rea]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]