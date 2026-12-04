---
title: strictly
kind: entity
topics: [anti-cheat, game-server-security]
sources:
  - wiki/sources/descriptions/martinsuii__strictly.md
  - wiki/sources/README-categories.md
updated: 2026-12-04
confidence: medium
---

# strictly

Modular **TypeScript** anti-cheat toolkit for **server-authoritative Node.js** multiplayer games. Published as three **zero-runtime-dependency** npm packages (`@martinsuii/strictly-*`) in a monorepo with dual **ESM** and **CommonJS** builds: a core validation engine, a **WebSocket** transport guard, and a browser telemetry client. (source: wiki/sources/descriptions/martinsuii__strictly.md)

The **core** enforces clock and speed-hack checks, replay and nonce validation, token-bucket rate limits, physics bounds, and configurable state rules; outcomes aggregate through a **decaying suspicion scorer** and structured events where **only server-observed evidence** can justify kicks. The **WebSocket** layer adds upgrade gating, frame size and schema limits, **HMAC-SHA256** signed envelopes with key rotation, heartbeat monitoring, and outbound backpressure. The **browser client** reports visibility, input cadence, frame stalls, and tamper hints as **untrusted corroboration** paired with a graduated friction controller. Targets game developers and security-minded backend engineers who want composable protections against replay, flooding, teleports, and timing abuse without replacing authoritative server logic. Listed under README **Anti Cheat > Open Source Anti Cheat System**.

## Package surfaces

| Package | Role |
|---------|------|
| Core engine | Clock/speed checks, replay/nonce, rate limits, physics/state rules, decaying suspicion |
| WebSocket guard | Upgrade gating, frame/schema limits, HMAC envelopes, heartbeat, backpressure |
| Browser client | Untrusted telemetry + graduated friction (visibility, input cadence, stalls, tamper hints) |

## Links

- Repo: https://github.com/martinsuii/strictly

## Related

[[overviews/anti-cheat]] · [[guard-game]] · [[dot-server-security]] · [[detector-operations]] · [[input-provenance]] · [[research-rigor]]