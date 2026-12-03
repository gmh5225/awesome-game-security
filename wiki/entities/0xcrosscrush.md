---
title: 0xCr0ssCrush
kind: entity
topics: [windows-kernel, anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/DeathShotXD__0xCr0ssCrush.md
updated: 2026-12-03
confidence: medium
---

# 0xCr0ssCrush

Windows BYOVD research harness and documentation package centered on the signed drivers **`DCRCVDrv.sys`** and **`Alinubx.sys`** as used by the Cruciferra loader to reach kernel-level process termination. Ships a Rust loader that validates driver samples, selects between the two backends with a fallback chain, and exercises their IOCTL surfaces with reproducible lab workflows, plus reverse-engineering notes, IOCTL references, and provenance metadata. Defensive deliverables include Sigma rules, YARA signatures, telemetry guidance, and a machine-readable driver registry validated by Python scripts. Aimed at security researchers, blue teams, and anti-cheat or endpoint-protection engineers who need evidence-based understanding of signed-driver abuse, detection opportunities, and controlled reproduction rather than casual exploitation. (source: wiki/sources/descriptions/DeathShotXD__0xCr0ssCrush.md)

## Links

- Repo: https://github.com/DeathShotXD/0xCr0ssCrush

## Related

[[concepts/byovd]] · [[process-killer-byovd]] · [[driver-risk-scout]] · [[loldrivers]] · [[terminator]] · [[overviews/windows-kernel]] · [[overviews/anti-cheat]]