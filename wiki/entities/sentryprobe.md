---
title: SentryProbe
kind: entity
topics: [mobile-security, game-hacking]
sources:
  - wiki/sources/descriptions/Abhi-Hackz__SentryProbe.md
updated: 2026-12-14
confidence: high
---

# SentryProbe

SentryProbe is a security-testing companion application for rooted Android devices designed to streamline mobile application security assessments. Written primarily in Kotlin and leveraging a custom Zygisk module, the tool provides automated toggle switches for various security-auditing tasks. (source: wiki/sources/descriptions/Abhi-Hackz__SentryProbe.md)

## Key Features

- **Automated Toggles:** Streamlines tasks such as CA certificate injection, proxy routing, SSL pinning bypass, and root/hook detection evasion.
- **RASP Identification:** Identifies runtime application self-protection (RASP) mechanisms active in the target application.
- **Keep-Alive Protection:** Intercepts process termination calls to maintain the tool's execution flow.
- **DEX Dumper:** Includes a memory-based DEX dumper to unpack packed Android applications.
- **Attack-Surface Probe:** Automatically probes and identifies security vulnerabilities in exported application components.

SentryProbe is built specifically for mobile security researchers, reverse engineers, and penetration testers auditing Android application security. (source: wiki/sources/descriptions/Abhi-Hackz__SentryProbe.md)

## Related

[[overviews/mobile-security]] · [[concepts/zygisk]] · [[concepts/frida]]
