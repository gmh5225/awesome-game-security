---
title: Anticheat Telemetry (amandykovxd/anticheat)
kind: entity
topics: [anti-cheat, windows-kernel, reverse-engineering]
sources:
  - wiki/sources/descriptions/amandykovxd__anticheat.md
updated: 2026-12-08
confidence: medium
---

# Anticheat Telemetry (amandykovxd/anticheat)

**Anticheat Telemetry** (amandykovxd/anticheat) is a **telemetry-only** process-integrity sensor for Windows with companion user-mode collectors on macOS and Linux. It observes process, module, thread, and handle activity; scans executable memory for anomalies such as anonymous or unbacked regions; and emits a **tamper-evident hash-chained JSONL** event stream **without** terminating processes or enforcing ban policy—integrators supply their own detection rules and enforcement. (source: wiki/sources/descriptions/amandykovxd__anticheat.md)

Slug disambiguated from [[anticheat]] (gmh5225 AntiCheat-chrysalis teaching sample with the same repo name).

## Architecture

| Layer | Role |
|-------|------|
| **C11 user-mode collector** | Portable observation + executable-memory scanning |
| **Optional x64 kernel driver** | **WDM** callbacks; **versioned IOCTL ABI** to user mode |
| **Python tooling** | Bounded log shipping, authenticated remote anchoring, offline chain verification, session watchdog supervision, audit-oriented correlation rules |
| **Hardening** | Signed manifests, **Ed25519** cryptography, PE parsing, fuzz targets |

## Positioning

**MIT-licensed** verifiable integrity telemetry for game security engineers, anti-cheat integrators, and researchers who need auditable sensor output rather than a closed enforcement product. Complements educational callback labs such as [[win-kernel-telemetry]] and out-of-process integrity monitors such as [[anti-cheat-integrity-prototype]]—here the emphasis is **evidence-chain integrity** and hybrid ring 0/3 observation. README: Hybrid Ring 0/3 Windows process-integrity telemetry.

## Links

- Repo: https://github.com/amandykovxd/anticheat

## Related

[[win-kernel-telemetry]] · [[anti-cheat-integrity-prototype]] · [[kernel-callbacks]] · [[binary-evidence]] · [[overviews/anti-cheat]] · [[overviews/windows-kernel]]