---
title: Veto
kind: entity
topics: [anti-cheat, game-engine]
sources:
  - wiki/sources/descriptions/NoughtLabs__Veto.md
updated: 2026-12-02
confidence: medium
---

# Veto

**Veto** (NoughtLabs/Veto) is a **C11** embeddable **anti-cheat library** for game engines that can host custom C code, with initial integration on the **Skim** engine. It ships as separate **client** and **server** static libraries (GNU makefile) with initialization APIs and enforcement modes **strict**, **permissive**, and **off**.

A **deterministic fixed-timestep player movement simulator** models gravity, acceleration, walking, sprinting, and jumping so server logic can reconcile or validate player state independently of client rendering. Client and server components focus on **authoritative simulation** and cheat detection rather than visual gameplay code. Targets game developers and security-minded engine integrators building a lightweight multiplayer or competitive foundation. (source: wiki/sources/descriptions/NoughtLabs__Veto.md)

## Links

- Repo: https://github.com/NoughtLabs/Veto

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[void-engine]] · [[dot-server-security]] · [[guard-game]] · [[bootleg16]] · [[ghostline]] · [[input-provenance]] · [[detector-operations]] · [[engine-trust-boundaries]]