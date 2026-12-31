---
title: Mini Red
kind: entity
topics: [reverse-engineering, game-hacking, ai]
sources:
  - wiki/sources/descriptions/InsertName1685__mini-red.md
updated: 2026-12-31
confidence: medium
---

# Mini Red

**Mini Red** (InsertName1685/mini-red) is a Windows x64 AI reverse-engineering workbench and OMP plugin for analyzing games, engines, DLLs, protected components, and complex crackmes. It coordinates REA as an evidence layer, IDA Pro as the static source of truth, and x64dbg for bounded user-mode experiments. Optional WinDbg, Time Travel Debugging, and KDNET cover traces and kernel work. (source: wiki/sources/descriptions/InsertName1685__mini-red.md)

The repository ships skills, agent profiles, Python and PowerShell tools, durable case memory, bounded multi-agent routing, a searchable reverse-engineering knowledge catalog, and checkpointed Hyper-V guest execution through MCP servers. It is aimed at reverse engineers and game-security analysts who need a repeatable, evidence-driven workflow for static triage, engine-aware analysis, anti-cheat reporting, and isolated lab debugging. (source: wiki/sources/descriptions/InsertName1685__mini-red.md)

README lists the repo under **Cheat / RE Tools** as a Windows x64 AI reverse-engineering workbench for games, unpacking, and anti-cheat analysis with IDA/x64dbg MCP, PE triage, and VM lab tooling. (source: wiki/sources/descriptions/InsertName1685__mini-red.md)

## Capabilities

- **Layered analysis stack:** REA for evidence, IDA Pro as the static source of truth, and x64dbg for bounded user-mode experiments, with optional WinDbg, TTD, and KDNET for traces and kernel work.
- **Agent workbench:** Skills, agent profiles, Python and PowerShell tools, durable case memory, and bounded multi-agent routing.
- **Knowledge catalog:** A searchable reverse-engineering knowledge catalog for case reuse.
- **Isolated lab:** Checkpointed Hyper-V guest execution through MCP servers.
- **Analyst workflows:** Static triage, engine-aware analysis, anti-cheat reporting, and isolated lab debugging. (source: wiki/sources/descriptions/InsertName1685__mini-red.md)

## Positioning

Sits beside other MCP-assisted reverse-engineering workspaces such as [[pcengine]], [[ida-pro-mcp]], [[x64dbg-mcp]], and [[ai-reverse-engineering-toolkit]], with a Windows x64 game/engine focus and Hyper-V lab execution rather than a single-debugger plugin.

## Links

- Repo: https://github.com/InsertName1685/mini-red

## Related

[[overviews/reverse-engineering]] · [[overviews/cheat]] · [[concepts/ai]] · [[ida-pro-mcp]] · [[x64dbg]] · [[x64dbg-mcp]] · [[pcengine]] · [[ai-reverse-engineering-toolkit]]
