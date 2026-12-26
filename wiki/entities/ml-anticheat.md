---
title: ML Anti-Cheat
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/truly-tren__ml-anticheat.md
updated: 2026-12-26
confidence: medium
---

# ML Anti-Cheat

**ML Anti-Cheat** (truly-tren/ml-anticheat) is a hybrid machine-learning and deterministic physics anti-cheat system designed for Minecraft servers running PaperMC or Fabric. It integrates a BehaviorConvGRU sequence classifier running off-thread via ONNX Runtime (with a pure-Java fallback) with deterministic physics enforcement, heuristic mining trackers, and specialized honeypots to prevent movement exploits and cheating behaviors. (source: wiki/sources/descriptions/truly-tren__ml-anticheat.md)

## Architecture

- **Machine Learning Sequence Classifier** — utilizes a BehaviorConvGRU network powered by ONNX Runtime with a pure-Java fallback option to classify complex sequence-based cheat behaviors off-thread.
- **Deterministic Physics Enforcement** — applies server-side physics simulation to detect and prevent illegal player movement.
- **Heuristic mining trackers** — monitors mining telemetry and block-breaking patterns to surface anomalies.
- **Distance-gated Anti-ESP & Honeypots** — deploys custom honeypots and distance-gated entity masking to counter visual hacks like ESP and X-ray.
- **Consensus Ban Engine** — coordinates specialized detectors with an automated consensus-based decision system to issue precise punishments and reduce false-positive rates.

Targets Minecraft server administrators and developers seeking a robust, hybrid machine-learning and physics-verified solution to secure Java-based PaperMC and Fabric servers against movement hacks, fly-hacks, and ESP tools.

## Peers

[[vyx-anticheat]] · [[wepac]] · [[mkac]] · [[foxac]] · [[eigen-anticheat]] · [[powerac]] · [[tfg-anticheat-serverside]]

## Links

- Repo: https://github.com/truly-tren/ml-anticheat

## Related

[[overviews/anti-cheat]] · [[ai-aimbot-detection]] · [[input-provenance]] · [[detector-operations]]
