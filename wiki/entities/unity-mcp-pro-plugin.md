---
title: Unity MCP Pro Plugin
kind: entity
topics: [game-engine]
sources:
  - wiki/sources/descriptions/youichi-uda__unity-mcp-pro-plugin.md
updated: 2026-12-27
confidence: high
---

# Unity MCP Pro Plugin

The **Unity MCP Pro** editor plugin (`youichi-uda/unity-mcp-pro-plugin`) implements the Model Context Protocol (MCP) to enable direct interaction, inspection, and programmatical control of the Unity editor by external AI agents and large language models. Written in C#, it hosts a secure WebSocket server within the Unity development environment to route and dispatch over 270 commands spanning scene manipulation, script generation, asset modification, physical configuration, and UI testing. (source: wiki/sources/descriptions/youichi-uda__unity-mcp-pro-plugin.md)

## Key Features

- **Model Context Protocol (MCP) Integration:** Exposes 276 AI tools across 52 categories directly to external LLM-powered agents.
- **WebSocket Server:** Runs a secure WebSocket server inside the Unity development environment to handle agent commands.
- **Safety Boundaries:** Enforces compile-time validation of AI-generated code prior to writing to disk and blocks unauthorized external web page connections to prevent exfiltration or untrusted execution.
- **Simulation and Testing:** Supports playmode testing, automated gameplay testing, and keystroke/input simulation.
- **Workflow Automation:** Supports scene manipulation, interactive debugging, asset modifications, and environment automation.

## Links

- Repo: https://github.com/youichi-uda/unity-mcp-pro-plugin

## Related

[[entities/unity-mcp]] · [[entities/godot-mcp-pro]] · [[overviews/game-engine]] · [[overviews/game-development]]
