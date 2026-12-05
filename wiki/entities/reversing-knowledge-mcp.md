---
title: reversing-knowledge-mcp
kind: entity
topics: [reverse-engineering, game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/rahmoongats__reversing-knowledge-mcp.md
updated: 2026-12-01
confidence: medium
---

# reversing-knowledge-mcp

**reversing-knowledge-mcp** (rahmoongats/reversing-knowledge-mcp) is a **local stdio Model Context Protocol server** (single Python module) that lets AI assistants **search and read** pages from a **fixed allowlist** of reverse-engineering and game-hacking websites and forums. DuckDuckGo queries stay domain-restricted; fetches return clean Markdown via **httpx**, with optional **Playwright** for JavaScript-heavy or cookie-protected sites. Tools also list supported sources and cookie requirements. No database or paid API keys; targets **Cursor**, **Claude Desktop**, **VS Code**, and similar MCP clients for grounded research on anti-cheat, cheats, kernel reversing, and cracking-community threads. Optional session cookies unlock forums that block anonymous reads; caching, concurrency limits, and URL guards keep traffic within the allowlist (SSRF mitigation). (source: wiki/sources/descriptions/rahmoongats__reversing-knowledge-mcp.md)

Listed in the README under **Cheat** beside other agent research bridges such as [[uc-mcp]] (UnknownCheats-only) and [[open-reverselab]].

## Capabilities

- **Domain-scoped search** — DuckDuckGo restricted to curated RE / game-security sites.
- **Markdown extraction** — httpx fetches with Playwright fallback for dynamic or gated pages.
- **Allowlist enforcement** — URL guards; optional cookies for authenticated forum reads.
- **Operational limits** — caching and concurrency caps; no external paid search APIs.

Unlike [[mcp-reverse]] (multi-tool disassembler hub) or [[cheatengine-mcp-bridge]] (live process memory), reversing-knowledge-mcp is a **web community-knowledge retrieval bridge** — it does not attach to games or mutate binaries. Pair with [[research-rigor]] when acting on forum write-ups.

## Links

- Repo: https://github.com/rahmoongats/reversing-knowledge-mcp

## Related

[[reddit-hacking-mcp]] · [[game-hacking-skill]] · [[uc-mcp]] · [[open-reverselab]] · [[awesome-ai-reverse-engineering]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[research-rigor]]