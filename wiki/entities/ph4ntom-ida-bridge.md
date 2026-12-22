---
title: ph4ntom-ida-bridge
kind: entity
topics: [reverse-engineering, ai]
sources:
  - wiki/sources/descriptions/ph4ntom-rev__ph4ntom-ida-bridge.md
updated: 2026-12-22
confidence: high
---

# ph4ntom-ida-bridge

**ph4ntom IDA Bridge** is an autonomous AI and Model Context Protocol (MCP) control layer for IDA Pro 9.x that turns the disassembler into an agentic reverse-engineering workstation. Implemented in Python, it integrates a self-contained IDA plugin, a local REST API with 150 endpoints, a CLI, and 138 annotated MCP tools to connect LLM agents directly to a live IDA window or a headless idalib/idat worker. The tool provides advanced static analysis capabilities, decompilation and microcode access, instruction-sequence searching, assembler patching, and a non-blocking live debugger with robust security controls. It is primarily designed for security researchers, reverse engineers, and malware analysts to automate complex binary analysis and patching tasks through natural language. (source: wiki/sources/descriptions/ph4ntom-rev__ph4ntom-ida-bridge.md)

Not to be confused with coleleavitt/[[coleleavitt-ida-mcp-server]] (native C++17 in-process MCP HTTP plugin) or MxIris/[[ida-mcp-server]] (Python standalone server + plugin).

## Links

- Repo: https://github.com/ph4ntom-rev/ph4ntom-ida-bridge

## Related

[[overviews/reverse-engineering]] · [[concepts/ai]] · [[coleleavitt-ida-mcp-server]] · [[ida-mcp-server]] · [[ida-agent]] · [[artex-arsenal-kit]] · [[jshookmcp]] · [[revelix]]
