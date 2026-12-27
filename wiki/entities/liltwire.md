---
title: Liltwire
kind: entity
topics: [game-network, anti-cheat]
sources:
  - wiki/sources/descriptions/houseme__liltwire.md
updated: 2026-12-27
confidence: medium
---

# Liltwire

**Liltwire** (houseme/liltwire) is a Rust framework for building server-authoritative multiplayer game servers. Typed commands drive a room simulation, and each player is sent only the state they are allowed to see. It is aimed mainly at game backend developers. (source: wiki/sources/descriptions/houseme__liltwire.md)

## Components

| Area | What the source describes |
|------|---------------------------|
| Deployment | Single process, or a separate gateway and world; cluster-level room placement and transfer |
| Transports | TCP, UDP, WebSocket, TLS 1.3, QUIC, and WebTransport |
| Sessions | Session resumption and mutual TLS |
| Simulation | Fixed-step simulation, area-of-interest visibility, input replay, supervised actors |
| Storage | PostgreSQL, MySQL, Redis, and Fjall |
| Tooling | OpenTelemetry-based observability; a CLI that scaffolds projects and generates Rust and TypeScript clients |
| Optional modules | Matchmaking, economy, leaderboards, moderation, live operations, and trust |

(source: wiki/sources/descriptions/houseme__liltwire.md)

## Security relevance

The source presents Liltwire as a reference for three server-side controls: (source: wiki/sources/descriptions/houseme__liltwire.md)

- **Server-side validation:** the server owns the room simulation. The optional trust module adds frequency, movement, and visibility checks, plus evidence handling.
- **Limiting client-visible state:** area-of-interest visibility controls what each player receives. State that is never sent cannot be read from client memory or packets, which addresses the client-state observation family in [[cheat-attack-surface]].
- **Secure session handling:** encrypted transports, mutual TLS, and session resumption.

Points to check in the repository, as wiki suggestions rather than claims from the source:

- Which transports are encrypted by default, since plain TCP, UDP, and WebSocket are listed beside TLS 1.3 and QUIC.
- How resumed sessions are bound to a player and protected against replay.
- What thresholds the trust module uses and how it treats latency and packet loss. The source gives no detection or false-positive figures; see [[detector-operations]] for tuning practice.

Server authority does not stop aim or input automation that sends valid commands. Treat those commands as client-reported, following [[input-provenance]].

## Links

- Repo: https://github.com/houseme/liltwire

## Related

[[lightyear]] · [[praetor-net]] · [[bevy-quinnet]] · [[pitaya]] · [[skynet]] · [[guard-game]] · [[cheat-attack-surface]] · [[input-provenance]] · [[detector-operations]] · [[overviews/game-network]] · [[overviews/anti-cheat]]
