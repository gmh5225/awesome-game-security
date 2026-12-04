---
title: game-hacking-skill
kind: entity
topics: [game-hacking, reverse-engineering, anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/rahmoongats__game-hacking-skill.md
updated: 2026-12-04
confidence: medium
---

# game-hacking-skill

**game-hacking-skill** (rahmoongats/game-hacking-skill) is a **portable agent skill package** (Markdown + JSON) that teaches AI coding assistants a **research-first, structured workflow** for game cheat and feature development—recon, offset discovery, [[world-to-screen]] math, and delivery contracts—instead of ad hoc guessing. Reference material spans major engines (**Source 2**, **Unity** Mono and **il2cpp**, **Unreal Engine** 4 and 5) plus feature-pattern notes (ESP, aimbot, trainers). Anti-cheat sections document sensor models and read-path tradeoffs for external, internal, kernel, DMA, and similar approaches across common commercial protectors. Python validation scripts, unit tests, and CI enforce package structure for contributors. Targets developers and researchers using agent harnesses for game RE, mod tooling, and security-minded cheat architecture; **does not ship live offsets or binaries**. (source: wiki/sources/descriptions/rahmoongats__game-hacking-skill.md)

Listed in the README under **Cheat** as an installable `SKILL.md` workflow corpus.

## Workflow emphasis

- **Structured recon** — engine identification, module layout, and anti-cheat surface before feature work.
- **Offset validation** — contracts and checks so agent output stays tied to version-specific builds.
- **Read-path selection** — external vs in-process vs kernel/DMA framing against protector capabilities.
- **Feature patterns** — ESP/aimbot/trainer delivery without distributing game-specific cheat binaries.

Complements [[apex-re]] (verification-oriented general RE skill) and pairs with [[reversing-knowledge-mcp]] from the same maintainer for forum/site retrieval. Contrast [[harness-for-rea]] and [[cheat-engine-mcp]] stacks that orchestrate live CE or sandboxed REA sessions.

## Links

- Repo: https://github.com/rahmoongats/game-hacking-skill

## Related

[[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[apex-re]] · [[reversing-knowledge-mcp]] · [[world-to-screen]] · [[research-rigor]] · [[cheat-attack-surface]]