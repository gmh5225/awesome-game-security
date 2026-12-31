---
title: Cheat Engine Server Python
kind: entity
topics: [game-development, reverse-engineering, ai]
sources:
  - wiki/sources/descriptions/bethington__cheat-engine-server-python.md
updated: 2026-12-31
confidence: medium
---

# Cheat Engine Server Python

**Cheat Engine Server Python** (`bethington/cheat-engine-server-python`) is a Windows **Python MCP server** that lets an AI assistant read and edit **Cheat Engine cheat tables** (`.CT` files) and list, start, or stop Windows programs. README lists it under **Game Develop > MCP server**. (source: wiki/sources/descriptions/bethington__cheat-engine-server-python.md)

The server can inspect table addresses, structures, Lua scripts, and disassembler comments; export table data such as CSV; and add, change, or remove table entries after backing up the original file. Program control is limited to a JSON process whitelist, only processes the server itself launched can be stopped, and a `--read-only` flag blocks table writes and start or stop operations. The implementation targets Windows with Python 3.11 or newer. (source: wiki/sources/descriptions/bethington__cheat-engine-server-python.md)

The stated audience is reverse-engineering and game-modding workflows where assistants need to work with cheat tables without running Cheat Engine itself and without reading, scanning, or changing another program's memory. Additional repository source for memory reading, desktop automation, and Cheat Engine version detection exists but is not currently exposed as server tools. (source: wiki/sources/descriptions/bethington__cheat-engine-server-python.md)

## Positioning

Unlike live Cheat Engine MCP hosts such as [[cheat-engine-mcp]], [[cheatengine-mcp-bridge]], [[ce-mcp-plugin]], and [[rust-cheatengine-mcp]], this path edits `.CT` table files rather than attaching to a running Cheat Engine session. It is also distinct from standalone memory MCP servers such as [[memmcp]] and the AI memory scanner [[ai-cheat-engine]], which operate on process memory. Pairs with CE table collections such as [[cheat-engine-tables]] and the host IDE [[cheat-engine]]. Same author lane as [[ghidra-mcp]].

## Links

- Repo: https://github.com/bethington/cheat-engine-server-python

## Related

[[cheat-engine]] · [[cheat-engine-tables]] · [[cheat-engine-mcp]] · [[cheatengine-mcp-bridge]] · [[ce-mcp-plugin]] · [[rust-cheatengine-mcp]] · [[memmcp]] · [[ai-cheat-engine]] · [[ghidra-mcp]] · [[overviews/game-development]] · [[concepts/ai]]
