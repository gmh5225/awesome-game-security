---
title: reddit-hacking-mcp
kind: entity
topics: [reverse-engineering, game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/Ximeeek__reddit-hacking-mcp.md
updated: 2026-12-05
confidence: medium
---

# reddit-hacking-mcp

**reddit-hacking-mcp** (Ximeeek/reddit-hacking-mcp) is a **Model Context Protocol server** (TypeScript on Node.js) for security research on Reddit, with emphasis on reverse engineering, kernel and driver topics, and game anti-cheat analysis. It extends an inherited Reddit MCP read toolkit with three research tools: a dated catalogue of technical subreddits, query routing into relevant communities, and bounded full-text scans over archived posts via the **Arctic Shift** archive—without Reddit API credentials. Topic routing separates web, EDR, and UAC bypass contexts from explicit anti-cheat research paths and supports multi-community searches with citations, coverage metadata, and continuation cursors. Targets analysts and game-security researchers who want IDE- or agent-assisted literature discovery from curated offensive and defensive security discussions rather than live API scraping. (source: wiki/sources/descriptions/Ximeeek__reddit-hacking-mcp.md)

Listed in the README under **Cheat** as a Reddit MCP server with curated hacking/RE subreddit catalog, bounded archive search, and default routes for anti-cheat, game reversing, and kernel topics.

## Capabilities

- **Subreddit catalog** — maintained list of technical security communities with dating/metadata.
- **Topic routing** — maps queries to anti-cheat, game reversing, kernel, web, EDR, or UAC-bypass oriented paths.
- **Bounded archive search** — full-text scans over Arctic Shift post archives with pagination cursors.
- **No live Reddit credentials** — archive-first discovery lane versus authenticated live API scraping.

Unlike [[uc-mcp]] (UnknownCheats-only forum reads) or [[reversing-knowledge-mcp]] (allowlisted web search across RE sites), reddit-hacking-mcp focuses on **curated Reddit communities and archived thread retrieval** for agent-assisted literature review. Pair with [[research-rigor]] when acting on community write-ups.

## Links

- Repo: https://github.com/Ximeeek/reddit-hacking-mcp

## Related

[[reversing-knowledge-mcp]] · [[uc-mcp]] · [[open-reverselab]] · [[overviews/reverse-engineering]] · [[overviews/game-hacking]] · [[research-rigor]]