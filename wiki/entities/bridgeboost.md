---
title: BridgeBoost
kind: entity
topics: [anti-cheat, graphics-api, game-hacking]
sources:
  - wiki/sources/descriptions/KobraPlayz__BridgeBoost.md
updated: 2026-12-11
confidence: high
---

# BridgeBoost

**BridgeBoost** (KobraPlayz) is a free, one-click companion macOS application that enables demanding Windows Steam games to run on Apple Silicon by patching startup crashes, performance bottlenecks, and graphics hangs. Built with Swift and native C components, the tool clones and patches Wine compatibility layers to apply Rosetta fast syscall dispatching, custom virtual memory pointer probing, and thread local storage (TLS) preservation. It also bundles a GStreamer media demuxer to fix video playback errors, auto-scans local Steam libraries for game profiles, and configures diagnostic tools with custom controller mappings. The project provides Apple Silicon gamers with a reliable translation solution for running modern DirectX 12 and Unreal Engine 5 games without requiring paid translation software or modifying game binaries. It serves as an unofficial companion launcher to configure DXVK, MoltenVK, and Rosetta options for running demanding DX12, UE5, and Denuvo Anti-Cheat games on Apple Silicon via Bridgeplay. (source: wiki/sources/descriptions/KobraPlayz__BridgeBoost.md)

Sits in the macOS **Wine / Apple Silicon compatibility** lane beside other translation tools and runners such as [[gluon]], [[gptk-patcher-tool]], and [[crossover-patcher]]—focusing on enabling modern API execution and anti-cheat compatibility through low-level system call and memory patching.

## Links

- Repo: https://github.com/KobraPlayz/BridgeBoost

## Related

[[gluon]] · [[gptk-patcher-tool]] · [[crossover-patcher]] · [[compatibility-layer]] · [[overviews/emulation]] · [[overviews/graphics-api]]
