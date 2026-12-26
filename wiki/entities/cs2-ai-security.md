---
title: cs2-ai-security
kind: entity
topics: [game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/MicheleRuscigno__cs2-ai-security.md
updated: 2026-12-26
confidence: high
---

# cs2-ai-security

**cs2-ai-security** (MicheleRuscigno) is a modular, end-to-end game security research suite evaluating offensive and defensive video-layer countermeasures against pixel-only, vision-based aimbots in *Counter-Strike 2*. Built primarily using Python and JavaScript, the project implements adversarial machine learning techniques, imitation learning models, and defensive processing to research security boundaries on the visual rendering plane without process-memory hooks. (source: wiki/sources/descriptions/MicheleRuscigno__cs2-ai-security.md)

## Key Technical Components

*   **Adversarial Blinding:** Implements per-frame Projected Gradient Descent (PGD) perturbations to blind neural network object detectors (specifically YOLOv8) at the frame level.
*   **Invisible Wall Honeypots:** Deploys randomized targeted PGD hallucinations to project invisible targets on specific scene textures, functioning as a silent honeypot trap against computer-vision-based auto-aim software (using Luminance BPDA+EoT).
*   **Pro Imitation Learning:** Features a behavioral cloning aim and trigger agent trained on professional player replay data, providing a benchmark to analyze how adversarial visual perturbations affect autonomous decision-making.
*   **Defensive Countermeasures:** Assesses defensive video-filtering methods, such as feature squeezing and luminance-based adaptive techniques, to mitigate adversarial manipulations and robustly defend pixel-only object detectors.

Sits at the intersection of adversarial machine learning and automated anti-cheat, serving as an offensive/defensive research laboratory complementary to server-side telemetry classifiers like [[waldo]] or [[delbot-mouse]] and offensive vision cheats like [[rookieai-yolov8]] or [[yolov8-overlay-cs2]] under [[ai-aimbot-detection]].

## Links

- Repo: https://github.com/MicheleRuscigno/cs2-ai-security

## Related

[[ai-aimbot-detection]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]] · [[concepts/ai]] · [[rookieai-yolov8]] · [[yolov8-overlay-cs2]] · [[gan-aimbots]]
