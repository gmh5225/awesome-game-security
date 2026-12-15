---
title: DLAN
kind: entity
topics: [anti-cheat, game-network]
sources:
  - wiki/sources/descriptions/Talha-12462__dlan.md
updated: 2026-12-15
confidence: medium
---

# DLAN

**DLAN** (Talha-12462) is a decentralized and consensus-based anti-cheat and latency monitoring system designed to detect and verify cheating in multiplayer games using distributed edge nodes. Built with Python and FastAPI, the framework deploys peer edge nodes that monitor gameplay events and collaborate via a majority-voting consensus mechanism to validate flagged events.

It features detection algorithms for identifying various common gameplay exploits, including:
- Teleportation hacks
- Speed hacks
- Aimbots
- Macro abuse
- God mode
- Packet replay attacks

Validated cheat reports are forwarded to a centralized coordinator node for logging, real-time monitoring, and registering results. This project is primarily intended for game security developers and researchers interested in decentralized anti-cheat architectures, P2P validation, and distributed state verification. (source: wiki/sources/descriptions/Talha-12462__dlan.md)

## Links

- Repo: https://github.com/Talha-12462/dlan

## Related

[[overviews/anti-cheat]] · [[overviews/game-network]]
