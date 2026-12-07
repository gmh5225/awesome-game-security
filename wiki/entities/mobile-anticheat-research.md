---
title: mobile-anticheat-research
kind: entity
topics: [mobile-security, anti-cheat]
sources:
  - wiki/sources/descriptions/irev1ak1n__mobile-anticheat-research.md
updated: 2026-12-07
confidence: medium
---

# mobile-anticheat-research

Kotlin Android **reference app plus structured defender report** on detecting and mitigating **accessibility-injected auto-fire** without root, in-process hooks, or game memory access. The **RapidFire** sample implements overlay-based rapid tapping through an accessibility service, `TYPE_ACCESSIBILITY_OVERLAY` windows, and a **TapEngine** that chains `dispatchGesture` calls. Companion documentation catalogs measurable signals—accessibility motion flags, virtual device ID, tool type, **InputManager** event verification, enabled accessibility-service enumeration, and view-level blocking via accessibility-data-sensitive settings—with cross-references to AOSP source and emulator measurements. A small diagnostics and benchmark layer records and compares **injected versus real touch** streams for validation experiments. Aimed at mobile anti-cheat engineers, game security researchers, and anyone studying Android input integrity and legitimate accessibility boundaries. (source: wiki/sources/descriptions/irev1ak1n__mobile-anticheat-research.md)

## Links

- Repo: https://github.com/irev1ak1n/mobile-anticheat-research

## Related

[[overviews/mobile-security]] · [[mobile-anti-cheat]] · [[input-provenance]] · [[android-overlay-protection]] · [[hardware-input-injection]] · [[research-rigor]]