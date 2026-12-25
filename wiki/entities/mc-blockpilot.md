---
title: MC-Blockpilot
kind: entity
topics: [game-development, game-hacking]
sources:
  - wiki/sources/descriptions/sparten11740__mc-blockpilot.md
updated: 2026-12-25
confidence: high
---

# MC-Blockpilot

**MC-Blockpilot** (sparten11740/mc-blockpilot) is a client-side Minecraft mod that enables AI agents and scripts to interact with and play the game through a fast, local interface. Built in Java, it supports multiple popular mod loaders including Fabric, Forge, and NeoForge, providing both a Model Context Protocol (MCP) server over stdio and a command-line interface (CLI) for scripting actions. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)

README category: Game Develop / MCP server.

## Core Features

- **Multi-Loader Support:** Built in Java with native compatibility for Fabric, Forge, and NeoForge mod loaders, ensuring flexible deployment across different modded Minecraft environments. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)
- **Model Context Protocol (MCP) Server:** Implements an MCP server running over stdio, allowing LLM agents and clients to directly command and perceive the game environment. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)
- **Scripting CLI:** Features a dedicated command-line interface to write and execute scripts for fast local automated playtesting and gameplay loops. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)
- **Pathfinding via Baritone:** Integrates with the Baritone pathfinding engine to enable high-level movement, complex navigation, and block interaction. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)
- **Perception & Inventory Management:** Exposes comprehensive perception commands for real-time environment analysis alongside full inventory control tools. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)
- **Media Recording & Profiling:** Supports video and media recording powered by FFmpeg, coupled with performance profiling tools to capture gameplay sessions and debug performance bottlenecks. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)

## Positioning & Security Context

While many Minecraft automation tools rely on server-side plugins or headless protocol-level bots, MC-Blockpilot runs as a client-side mod. This client-side approach allows developers and security researchers to:
1. **Automate Game Testing & Smoke Testing:** Simulate real player interactions to execute automated playtests and smoke tests of newly developed or updated Minecraft mods inside the actual client environment. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)
2. **AI Agent Research:** Serve as a high-fidelity sandbox interface for training, benchmarking, and evaluating autonomous AI agents in a complex, 3D environment. (source: wiki/sources/descriptions/sparten11740__mc-blockpilot.md)
3. **Behavioral Analysis and Detection:** Model advanced agent and scripting behaviors that utilize client-side pathfinding (such as Baritone), providing anti-cheat developers with realistic client telemetry and movement pattern data to refine heuristic and behavioral detection algorithms.

It fits into the broader game-automation ecosystem alongside server-side agent interfaces like [[minecraft-server-mcp]], and general-purpose MCP tooling such as [[entities/awesome-mcp-servers|awesome-mcp-servers]].

## Links

- Repo: https://github.com/sparten11740/mc-blockpilot

## Related

[[overviews/game-development]] · [[concepts/game-testing]] · [[concepts/ai]] · [[minecraft-server-mcp]] · [[entities/awesome-mcp-servers]]
