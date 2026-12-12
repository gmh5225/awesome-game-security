---
title: godot-mcp
kind: entity
topics: [game-engine, overview]
sources:
  - wiki/sources/README-categories.md
  - wiki/sources/descriptions/zeegzoog__godot-mcp.md
  - wiki/sources/descriptions/tugcantopaloglu__godot-mcp.md
updated: 2026-12-12
confidence: medium
---

# godot-mcp

This name covers two distinct implementations of Model Context Protocol (MCP) servers for the Godot 4.x game engine: the Rust-based version by **zeegzoog** and the TypeScript-based version by **tugcantopaloglu**.

## Rust Implementation (zeegzoog/godot-mcp)

Cross-platform Rust MCP server for Godot 4: stdio JSON-RPC (Tokio) plus a GDScript editor plugin bridged over loopback WebSocket with shared-token auth, project-path checks, and identifier validation to limit drive-by or cross-process abuse. Live tools cover scene trees, undoable property edits (editor undo stack), viewport screenshots, script create/syntax-check, play/stop, and running-game remote-debugger output, tree inspection, input, and screenshots; headless Godot CLI backs version checks, script validation, and batch work when the GUI is closed. Targets Cursor/Claude-style agents automating Godot 4.x development, testing, and live debugging on Windows, Linux, and macOS. (source: wiki/sources/descriptions/zeegzoog__godot-mcp.md)

Complements text-first composite MCP [[better-godot-mcp]] and the shared engine-agnostic host [[gamedev-mcp-server]]; differs by driving the **live editor** undo stack rather than mostly offline `.tscn` parsing.

## TypeScript Implementation (tugcantopaloglu/godot-mcp)

A comprehensive Model Context Protocol (MCP) server that grants AI assistants full control over the Godot 4.x game engine, featuring over 170 engine control and scripting tools. Built using TypeScript, the project provides a suite of tools for runtime code execution, node inspection, and property manipulation, alongside C# and GDScript diagnostics. (source: wiki/sources/descriptions/tugcantopaloglu__godot-mcp.md)

Key capabilities include headless scene editing, automated unit test runs, and simulated user inputs like gamepad and key presses. In game security, quality assurance, and automated testing contexts, it is highly useful for dynamic analysis, security auditing, and runtime manipulation of Godot applications. (source: wiki/sources/descriptions/tugcantopaloglu__godot-mcp.md)

## Links

- Rust Repo: https://github.com/zeegzoog/godot-mcp
- TypeScript Repo: https://github.com/tugcantopaloglu/godot-mcp

## Related

[[better-godot-mcp]] · [[game-develop-autopilot]] · [[gamedev-mcp-server]] · [[gddumper]] · [[godot]] · [[overviews/game-engine]] · [[overviews/overview]]
