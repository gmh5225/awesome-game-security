---
title: "Chernobyl: Recall"
kind: entity
topics: [anti-cheat, game-engine, windows-kernel]
sources:
  - wiki/sources/descriptions/matinsanei__Chernobyl-Recall.md
updated: 2026-12-24
confidence: high
---

# Chernobyl: Recall

**Chernobyl: Recall** (matinsanei/Chernobyl-Recall) is an open-source Battle Royale multiplayer mod structure for *S.T.A.L.K.E.R. 2: Heart of Chernobyl* built on Unreal Engine 5.5.4. It functions as a comprehensive reference architecture for game security researchers, reverse engineers, and modders implementing custom multiplayer frameworks and anti-cheat solutions for modern Unreal Engine games. (source: wiki/sources/descriptions/matinsanei__Chernobyl-Recall.md)

## Client and Server Stack

The project integrates several distinct modules to enable secure multiplayer gameplay:

*   **Client-Side Mod:** A custom C++20 client-side mod injected via UE4SS (Unreal Engine 4/5 Scripting System) for in-process Unreal Engine hooks on the retail game.
*   **Dedicated Server:** An authoritative, headless dedicated server host that features a custom lag compensator and utilizes ENet UDP networking.
*   **Control Plane:** A Rust-based backend control plane integrated with Agones for matchmaking, lobby management, and game session orchestration.
*   **Networking:** Shared packed wire protocols and lock-free bridges between client and server paths.

## Launcher and Kernel Anti-Cheat

A companion **launcher** stack handles session bootstrap and a **web UI**. A custom user-mode launcher application is paired with a **C++ Ring-0 kernel-mode anti-cheat driver** to secure sessions, prevent memory tampering, and validate the integrity of the game client.
The driver binds client connections to **timestamp** and **session-hash** proofs verified during the server handshake, using `ObRegisterCallbacks` to strip dangerous external process/thread handle access to the protected game process.

## Links

- Repo: https://github.com/matinsanei/chernobyl-recall

## Related

[[overviews/anti-cheat]] · [[overviews/game-engine]] · [[overviews/windows-kernel]] · [[unrealmodframework]]
