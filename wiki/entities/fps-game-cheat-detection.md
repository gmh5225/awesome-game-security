---
title: FPS Game Cheat Detection
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/KrTeaparty__FPS_game_cheat_detection.md
updated: 2026-12-08
confidence: medium
---

# FPS Game Cheat Detection

**FPS_game_cheat_detection** (KrTeaparty) is reproducible research code for detecting cheating in first-person shooter matches from **recorded gameplay video**, with evaluation emphasis beyond clip-level accuracy. The pipeline fine-tunes an **I3D** video backbone on **masked frames**, extracts snippet features, and trains multiple detection heads alongside published baselines (**RTFM**, **MGFN**, **UR-DMU**), with scripts for cross-validation, **match-level metrics**, and temporal localization. A central theme is auditing **HUD and on-screen overlay shortcuts**—mask design, leakage checks, planted-cue tests, and same-match control-player comparisons against known cheaters—so models are not rewarded for spurious visual cues. Ships anonymized sample clips, optional precomputed feature archives, shell-driven experiment workflows, and integrity verification via manifest hashing. Targets game-security researchers, anti-cheat engineers, and ML-for-FPS-integrity work focused on **false-positive control** in operational review settings. (source: wiki/sources/descriptions/KrTeaparty__FPS_game_cheat_detection.md)

## Capabilities

- **Video backbone** — I3D fine-tuning on HUD-masked frames; snippet-level feature extraction.
- **Detection heads & baselines** — multiple heads plus RTFM, MGFN, and UR-DMU comparison scripts.
- **Rigorous evaluation** — cross-validation, match-level scoring, temporal localization—not clip accuracy alone.
- **HUD / overlay audit** — masking, leakage checks, planted cues, same-match legit control comparisons.
- **Reproducibility** — sample clips, optional feature archives, shell workflows, manifest hashing.

Peers with demo-telemetry ML such as [[cs2guard]] and [[yaacs-anticheat]], offline review pipelines such as [[cs2-overwatch]] and [[nullcs]], and server-log FPS evidence tooling such as [[detect-fps-hackers]]. Pair evaluation discipline with [[research-rigor]] and [[ai-aimbot-detection]] when citing video-based cheat classifiers.

## Links

- Repo: https://github.com/KrTeaparty/FPS_game_cheat_detection

## Related

[[overviews/anti-cheat]] · [[ai-aimbot-detection]] · [[research-rigor]] · [[cs2guard]] · [[cs2-overwatch]] · [[detect-fps-hackers]] · [[deepaimdetector]]