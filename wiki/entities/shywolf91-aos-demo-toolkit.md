---
title: Ace of Spades Demo Toolkit
kind: entity
topics: [anti-cheat]
sources:
  - wiki/sources/descriptions/shywolf91__aos-demo-toolkit.md
updated: 2026-12-27
confidence: medium
---

# Ace of Spades Demo Toolkit

**Ace of Spades Demo Toolkit** (shywolf91/aos-demo-toolkit) is a Python toolkit for inspecting **Ace of Spades Classic 0.75 and 0.76** demo recordings in the **aos_replay v1** format used by OpenSpades and related clients. It is aimed at server staff and researchers who need to examine demo evidence. (source: wiki/sources/descriptions/shywolf91__aos-demo-toolkit.md)

## Pipeline

- **Parsing** — decodes packets, VXL maps, world state, player sessions, and pose tracks.
- **Rendering** — a headless **ModernGL** renderer turns a chosen player's first-person view into an MP4, including short clips and an optional staff-review overlay.
- **Aim forensics** — the `aos_forensics` package scores aim behavior in a window around each kill, using features adapted from the **XGuardian** paper plus line-of-sight checks, and writes CSV for a person to review.

(source: wiki/sources/descriptions/shywolf91__aos-demo-toolkit.md)

## Evidence limits

The project states that its flags are **not an automatic cheat detector** and should not be the sole basis for a ban. It ships pytest coverage and notes on where real captures break older format assumptions. (source: wiki/sources/descriptions/shywolf91__aos-demo-toolkit.md)

In wiki terms, the CSV scores are review-prioritization evidence rather than enforcement decisions; see [[detector-operations]] for that separation and [[research-rigor]] for calibration.

## Links

- Repo: https://github.com/shywolf91/aos-demo-toolkit

## Related

[[overviews/anti-cheat]] · [[ai-aimbot-detection]] · [[y0x1-server]] · [[tick64]] · [[vac-pro]] · [[hyperastro-osuvendetta]]
