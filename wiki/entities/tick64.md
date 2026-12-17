---
title: tick64
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/28errors__tick64.md
updated: 2026-12-17
confidence: high
---

# tick64

**tick64** (28errors) is an open-source, server-side AI anti-cheat system designed for Counter-Strike 2. It analyzes 64-tick gameplay recordings to detect aimbots and wallhacks without requiring any client-side software. Operating entirely on server-reconstructed metrics—such as player coordinates, shot timings, and precise yaw/pitch view angles—the system combines machine learning classifiers and geometric visibility checks to flag suspicious behavior. (source: wiki/sources/descriptions/28errors__tick64.md)

## Architecture & Detection Pipeline

- **Server-Side Ingestion** — Parses and processes raw CS2 server gameplay recordings (64-tick match data), extracting high-fidelity player kinematics and event sequences.
- **Feature Extraction** — Computes dense metrics for every tick, including movement trajectories, shot timings, and raw yaw/pitch rotational velocity.
- **Machine Learning Classifiers** — Leverages convolutional neural networks (CNNs) for sequence/trajectory anomaly detection and boosted tree models to classify aim errors, wallhack patterns, behavioral history, and match statistics.
- **Ray-Casting Visibility Checker** — Incorporates a custom ray-casting engine to determine precise player-to-player lines of sight, cross-referencing visual obstruction with player crosshair placement to detect pre-aiming and wallhacks.
- **3D Visualizer** — Features a WebGL-based interactive 3D visualizer, allowing administrators to manually replay and inspect flagged clips directly in a web browser.

## Peers

[[cs2ac]] · [[cs2guard]] · [[yaacs-anticheat]] · [[deepaimdetector]] · [[dlac]] · [[cs2-overwatch]]

## Links

- Repo: https://github.com/28errors/tick64

## Related

[[overviews/anti-cheat]] · [[ai-aimbot-detection]] · [[input-provenance]] · [[research-rigor]]
