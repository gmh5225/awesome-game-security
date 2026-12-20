---
title: roblox-mcp
kind: entity
topics: [game-hacking, reverse-engineering, roblox]
sources:
  - wiki/sources/descriptions/Code-Leafy__Roblox-MCP.md
updated: 2026-12-20
confidence: medium
---

# roblox-mcp

Model Context Protocol (MCP) server and HTTP bridge designed to connect AI assistant clients directly to a live Roblox game client running an executor (Code-Leafy). Written in TypeScript and Luau, it implements a secure runtime capability scanning architecture that safely exposes over a hundred distinct exploration and script-interaction tools to LLM agents. (source: wiki/sources/descriptions/Code-Leafy__Roblox-MCP.md)

Key features of this tool include:
- **Bytecode Recovery & Serialization:** A built-in binary map serializer that integrates decompilation and script harvesting workflows with 99.9% bytecode recovery from the live Luau environment.
- **Traffic Analysis:** Live remote traffic spying and telemetry learning to capture network events and model client-server boundaries.
- **Agent Safety & Guardrails:** Static preflight checks, rollback capabilities, and strict capability gating to ensure the agent's actions remain safe and controllable within the live game state.

This system is tailored for game security researchers, reverse engineers, and developers studying client-side Luau code, inspecting insecure remotes, and testing or automating Roblox client interactions using AI agents. It complements static plugins such as [[roblox-exploit-auditor]] and server-side defensive suites like [[encryptic-roblox-anti-cheat]], [[shprotect-ac]], and [[volcano-ac]].

## Links

- Repo: https://github.com/Code-Leafy/Roblox-MCP

## Related

[[vibe-blocks-mcp]] · [[roblox]] · [[kazyalcheat-roblox-visuals]] · [[patchdonis]] · [[wontree-rblx-dumper]] · [[roblox-exploit-auditor]] · [[encryptic-roblox-anti-cheat]] · [[shprotect-ac]] · [[volcano-ac]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]]
