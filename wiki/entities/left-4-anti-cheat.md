---
title: Left 4 Anti-Cheat (L4AC)
kind: entity
topics: [anti-cheat, game:l4d2]
sources:
  - wiki/sources/descriptions/Chasteful__Left-4-Anti-Cheat.md
updated: 2026-12-01
confidence: medium
---

# Left 4 Anti-Cheat (L4AC)

**L4AC** (Chasteful/Left-4-Anti-Cheat) is a **server-side** anti-cheat stack for **Left 4 Dead 2** dedicated hosts. A C++ **MetaMod:Source** plugin hooks engine callbacks, decodes **user commands**, and streams events through **shared-memory ring buffers** to a separate **Rust** detection process so the game server never reads client files or player memory—enforcement stays **VAC-compatible** and purely serverside on Source multiplayer. (source: wiki/sources/descriptions/Chasteful__Left-4-Anti-Cheat.md)

## Architecture

- **In-process collector** — MetaMod:Source extension on the L4D2 dedicated server; engine callback hooks and usercmd decoding on the authoritative host.
- **Out-of-process scorer** — Rust service consumes ring-buffer events and applies policy-weighted scoring across roughly a dozen behavioral checks (aim snap, aim lock, command tampering, speed/teleport anomalies, connection or command flooding, and related movement/combat signals).
- **Operator surface** — Embedded **Svelte/Vite** web dashboard for bans, alerts, and configuration; **Python** utilities support session analysis and cheat probing during development.

## Detection posture

Behavioral rules derive from **server-observed usercmd** and connection telemetry rather than client hooks—align module weights and ban ladders with [[detector-operations]] shadow/canary discipline before enabling automatic sanctions. Contrast offensive L4D2 client frameworks such as [[l4d2-cheat]] and [[zenware-cc]] on the same Source host lane.

## Links

- Repo: https://github.com/Chasteful/Left-4-Anti-Cheat

## Related

[[overviews/anti-cheat]] · [[detector-operations]] · [[input-provenance]] · [[ai-aimbot-detection]] · [[little-anti-cheat]] · [[l4d2-basic]] · [[l4d2-cheat]] · [[source-engine]]