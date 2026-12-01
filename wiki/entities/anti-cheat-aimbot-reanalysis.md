---
title: anti-cheat-aimbot-reanalysis
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/Shri-abi__anti-cheat-aimbot-reanalysis.md
updated: 2026-12-01
confidence: medium
---

# anti-cheat-aimbot-reanalysis

**Offline defensive reanalysis** (Shri-abi) in the Anti Cheat / Machine Learning lane. Python (PyTorch, NumPy, scikit-learn) reimplements a **VACNet-style** shot-window detector—a small two-layer network on per-shot windows of yaw/pitch deltas plus hit flags—with separate shot-level and episode-level thresholds calibrated on held-aside human play. Replays publicly released **GAN-Aimbots** ViZDoom deathmatch lab recordings (Zenodo) to compare human aim against light, strong, and GAN-based aim-assist **without** running live cheats or game clients. Supporting scripts audit datasets, build **device-group** train/calibration/held-out splits, index episodes, run smoke/dev training, and document protocol choices before locked held-out evaluation—aimed at leakage-aware mouse-movement detector evaluation against evasive GAN aimbots on annotated research data. (source: wiki/sources/descriptions/Shri-abi__anti-cheat-aimbot-reanalysis.md)

Complements offensive/lab corpus [[gan-aimbots]] and behavioral classifiers catalogued under [[ai-aimbot-detection]] ([[delbot-mouse]], [[yaacs-anticheat]], [[deepaimdetector]]); pairs with [[research-rigor]] for calibration and split hygiene.

## Links

- Repo: https://github.com/Shri-abi/anti-cheat-aimbot-reanalysis

## Related

[[gan-aimbots]] · [[ai-aimbot-detection]] · [[delbot-mouse]] · [[yaacs-anticheat]] · [[deepaimdetector]] · [[research-rigor]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]]