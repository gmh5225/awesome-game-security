---
title: Bevy Quinnet
kind: entity
topics: [game-engine, game-network]
sources:
  - wiki/sources/descriptions/Henauxg__bevy_quinnet.md
updated: 2026-12-22
confidence: high
---

# Bevy Quinnet

Bevy Quinnet ([Henauxg/bevy_quinnet](https://github.com/Henauxg/bevy_quinnet)) is a client-server game networking plugin for the **Bevy** game engine, implemented in Rust. It utilizes the **QUIC** protocol via the Quinn library to provide a secure and reliable transport layer for multiplayer games. The library features synchronous APIs on top of an asynchronous backend, offering out-of-the-box support for encrypted communications, reliable/unreliable message channels, and server authentication. It is designed for game developers seeking a high-performance, connection-oriented yet message-based network solution that avoids head-of-line blocking and simplifies network security setup. (source: wiki/sources/descriptions/Henauxg__bevy_quinnet.md)

## Core Features

- **QUIC Protocol Integration:** Built on top of the Quinn library, leveraging QUIC's benefits such as connection migration, encryption-by-default, multiplexing without head-of-line blocking, and raw UDP performance.
- **Architectural Security:** Out-of-the-box support for encrypted communications, connection-oriented but message-based transport, and server authentication to simplify securing game client-server traffic.
- **API Simplicity:** Exposes synchronous APIs designed for easy integration with Bevy's Entity Component System (ECS) scheduling, while maintaining an asynchronous backend for maximum performance.
- **Flexible Message Channels:** Supports both reliable and unreliable channels, accommodating high-frequency telemetry (e.g., position updates) alongside critical transactions (e.g., player actions or chat).

## Links

- Repo: https://github.com/Henauxg/bevy_quinnet

## Related

[[bevy]] · [[lightyear]] · [[bevy-personal-test]] · [[overviews/game-network]] · [[overviews/game-engine]]
