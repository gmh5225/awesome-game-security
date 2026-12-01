---
title: Chornobyl Recall
kind: entity
topics: [anti-cheat, game-engine, windows-kernel, game:stalker2]
sources:
  - wiki/sources/descriptions/matinsanei__Chornobyl-Recall.md
updated: 2026-12-01
confidence: medium
---

# Chornobyl Recall

**Chornobyl: Recall** (matinsanei/Chornobyl-Recall) is an open-source **multiplayer battle royale mod** for *S.T.A.L.K.E.R. 2: Heart of Chornobyl* (UE5.5) that replaces single-player play with custom **dedicated-server** networking. The CMake **C++20** monorepo documents performance- and security-oriented patterns for UE modding plus integrated anti-cheat—listed under README **Cheat** as a hardcore BR scaffold with launcher AC and a Ring-0 **ObRegisterCallbacks** driver. (source: wiki/sources/descriptions/matinsanei__Chornobyl-Recall.md)

## Client and server stack

- **Client** — [[re-ue4ss]]-injected DLL for in-process UE hooks on the retail game.
- **Authoritative game server** — headless dedicated host using **ENet**; lag compensation, spatial collision, and gameplay authority on the server.
- **Matchmaking** — master-server layer for session discovery and routing.
- **Networking** — shared packed wire protocols and lock-free bridges between client and server paths; extensive tests cover protocol and performance assumptions.

## Launcher and kernel anti-cheat

A companion **launcher** stack handles session bootstrap and a **web UI**. A **WDK kernel-mode** anti-cheat driver binds client connections to **timestamp** and **session-hash** proofs verified during the **server handshake**. The driver uses **ObRegisterCallbacks** to strip dangerous **external process/thread handle access** to the protected game process—aligned with educational ObCallback labs such as [[win-kernel-telemetry]] and [[kernel-ac]] but wired into a live multiplayer mod pipeline. (source: wiki/sources/descriptions/matinsanei__Chornobyl-Recall.md)

## Research positioning

Useful reference for **UE5 mod + custom netcode** (authority, lag compensation, matchmaking) beside game-engine network samples such as [[yojimbo]], and for **launcher-gated kernel AC** integration (handshake-bound session proofs + handle stripping) rather than usermode-only server plugins.

## Links

- Repo: https://github.com/matinsanei/Chornobyl-Recall

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[kernel-callbacks]] · [[re-ue4ss]] · [[win-kernel-telemetry]] · [[detector-operations]] · [[engine-trust-boundaries]]