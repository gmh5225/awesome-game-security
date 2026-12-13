---
title: UnrealModFramework
kind: entity
topics: [game-engine, game-hacking]
sources:
  - wiki/sources/descriptions/Nelaric__UnrealModFramework.md
updated: 2026-12-13
confidence: high
---

# UnrealModFramework

**UnrealModFramework** (Nelaric/UnrealModFramework) is an explicit modding framework and runtime library designed to enable secure and structured mod integration in Unreal Engine games. (source: wiki/sources/descriptions/Nelaric__UnrealModFramework.md)

It provides a comprehensive tool suite that includes:
- A modular **ModRuntime** loader.
- A **Blueprint behavior SDK**.
- A **Native C++20 SDK** with cross-platform support via embedded **Wasmtime WebAssembly**.

Unlike unconstrained or traditional injection-based mod loaders, UnrealModFramework enforces secure API boundaries, explicit package admission, and strict grant/permission checks to prevent arbitrary game interception and ensure multiplayer compatibility. It is primarily used by game developers to implement controlled, safe modding ecosystems, and by mod authors to develop robust C++ or Blueprint-based game modifications. (source: wiki/sources/descriptions/Nelaric__UnrealModFramework.md)

It sits in the Unreal Engine modding and runtime extension lane beside loaders such as [[unreal-mod-loader]] and [[re-ue4ss]].

## Links

- Repo: https://github.com/nelaric/unrealmodframework (Unreal Engine modding framework)

## Related

[[unreal-object-model]] · [[unreal-mod-loader]] · [[re-ue4ss]] · [[overviews/game-engine]] · [[overviews/game-hacking]]
