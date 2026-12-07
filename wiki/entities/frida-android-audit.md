---
title: frida-android-audit (fandraudit)
kind: entity
topics: [mobile-security, anti-cheat, reverse-engineering]
sources:
  - wiki/sources/descriptions/brianwang__frida-android-audit.md
updated: 2026-12-07
confidence: medium
---

# frida-android-audit (fandraudit)

**fandraudit** is a white-hat **Android protection audit** toolkit (brianwang/frida-android-audit) that scores whether an APK implements common hardening measures and emits **verdicts with evidence**, aimed at authorized mobile security assessments and lab calibration—not bypassing DRM, commercial anti-cheat, or third-party shields. (source: wiki/sources/descriptions/brianwang__frida-android-audit.md)

## Architecture

| Layer | Role |
|-------|------|
| **Static engine** | Python rules-driven analysis of DEX bytecode, manifest, resources, and native libraries (default path) |
| **Dynamic pass** | Optional live **Frida** session via a TypeScript agent; hooks Java and native APIs to record runtime behavior **without evading** detection |
| **Reporting** | Markdown and JSON outputs with per-check evidence |

## Check coverage

| Area | What it measures |
|------|------------------|
| Device integrity | Root-detection routines |
| Instrumentation defense | Anti-debug and anti-instrumentation (incl. Frida-oriented signals) |
| Transport trust | SSL / certificate pinning |
| Package integrity | Self-signature and integrity verification |

Calibration targets include **OWASP MASTG** **UnCrackable** crackmes (L1–L3), useful for benchmarking defender coverage beside training apps and RASP samples.

## Positioning

**Anti Cheat / Analysis Framework** lane complementary to evidence-first static triage such as [[mobsentry]] and on-device inspectors such as [[security-inspector]]—oriented toward **measuring** protection posture rather than generating bypass scripts.

Pairs with [[jadx]]/[[apktool]] static prep, [[frida]] for optional dynamic confirmation, and [[mobile-penetration-testing]] lab scripts.

## Links

- Repo: https://github.com/brianwang/frida-android-audit

## Related

[[mobsentry]] · [[security-inspector]] · [[litmus]] · [[nightowl]] · [[jadx]] · [[frida]] · [[mobile-anti-cheat]] · [[overviews/mobile-security]] · [[overviews/reverse-engineering]]