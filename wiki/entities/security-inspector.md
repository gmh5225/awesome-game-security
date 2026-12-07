---
title: Security Inspector
kind: entity
topics: [mobile-security, anti-cheat, reverse-engineering]
sources:
  - wiki/sources/descriptions/Ishanoshada__SecurityInspector.md
updated: 2026-12-07
confidence: medium
---

# Security Inspector

**SentinelX Security Inspector** is an open-source **Android** runtime application self-protection (**RASP**) and on-device environment inspection app (Ishanoshada/SecurityInspector). Built in **Kotlin** with a **Jetpack Compose** UI, it runs **65+ native checks** without third-party detection libraries and reports posture on a real device. (source: wiki/sources/descriptions/Ishanoshada__SecurityInspector.md)

**Check coverage** includes **Frida** and other hooks, **root** and **Magisk**, **LSPosed** and related modules, **SSL pinning** and proxy tampering, virtual app cloners, runtime shell execution, dynamic code loading, memory and hook integrity, debuggers, **ADB**, and emulator or firmware indicators. The dashboard surfaces per-check technical detail (system APIs and implementation snippets).

A separate **CTF flags lab** offers guided challenges with hints and step-by-step solvers oriented toward static analysis with [[jadx]] and dynamic instrumentation with [[frida]]—useful for mobile defenders, security researchers, and learners evaluating anti-tamper and anti-instrumentation patterns beside commercial game SDKs.

## Links

- Repo: https://github.com/Ishanoshada/SecurityInspector

## Related

[[duck-detector-refactoring]] · [[advanced-root-checker]] · [[rootsentry-android]] · [[security-risk-android]] · [[kaisel]] · [[mobshield-android]] · [[mobsentry]] · [[jadx]] · [[frida]] · [[overviews/mobile-security]] · [[concepts/mobile-anti-cheat]]