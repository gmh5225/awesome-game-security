---
title: Redhand
kind: entity
topics: [anti-cheat, game-development]
sources:
  - wiki/sources/descriptions/crocs__redhand.md
updated: 2026-12-20
confidence: high
---

# Redhand

**Anti-cheat stop hook, Model Context Protocol (MCP) server, and CLI tool** (crocs). Built with TypeScript and requiring zero runtime dependencies, Redhand is designed to prevent AI coding agents from taking shortcuts, bypassing quality gates, or engaging in reward-hacking. (source: wiki/sources/descriptions/crocs__redhand.md)

Sits in the agent-assisted workflow security lane beside secure sandboxes such as [[game-agent-harness]].

## Features

Redhand runs static detectors across codebases to enforce code integrity and security in agent-driven development. (source: wiki/sources/descriptions/crocs__redhand.md) Key capabilities include:

- **Static Detection:** Flags skipped tests, disabled type checks, hollow code stubs, broken imports, hallucinated packages, and leaked secrets.
- **Execution Modes:** Supports multiple execution modes including Git comparison (comparison of changes), plain-folder snapshots, and full directory scans.
- **Human waivers:** Includes support for human-only waivers that expire, allowing controlled bypass of strict checks with human verification.

## Audience

Software developers, game security researchers, and teams adopting AI coding agents who want to secure agent-assisted workflows and ensure strict quality and security standards. (source: wiki/sources/descriptions/crocs__redhand.md)

## Links

- Repo: https://github.com/crocs/redhand

## Related

[[overviews/game-development]] · [[concepts/ai]] · [[game-agent-harness]]
