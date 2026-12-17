---
title: SanBuff
kind: entity
topics: [mobile-security, anti-cheat]
sources:
  - wiki/sources/descriptions/xiaosan133__sanbuff.md
updated: 2026-12-17
confidence: high
---

# SanBuff

[[sanbuff]] is an Android application virtualization sandbox and AI agent software development kit (SDK) designed for rootless multi-account sandboxing and process virtualization. (source: wiki/sources/descriptions/xiaosan133__sanbuff.md)

## Key Features

- **Rootless Virtualization:** Enables multi-account sandboxing and process virtualization without requiring root access on the host device.
- **Evasion & Spoofing:** Includes comprehensive device and WebView fingerprint spoofing, virtual location manipulation, and robust anti-detection mechanisms to bypass environment checks.
- **Traffic Capture:** Features built-in HTTPS traffic capture with SSL pinning bypass for network-level behavior analysis.
- **Automation & Agent Integration:** Incorporates AI agent capabilities and robotic process automation (RPA).
- **Dynamic Analysis Support:** Allows Frida hook debugging directly within the non-rooted virtual container.

This framework is primarily used by game security analysts, reverse engineers, and app testers to safely analyze application behavior, automate testing, and bypass client-side integrity and environment checks. It fits into the Android sandbox and application virtualization category alongside tools like [[virtualmachine]] and [[intercidona]].

## Links

- Repo: https://github.com/xiaosan133/sanbuff

## Related

[[overviews/mobile-security]] · [[concepts/mobile-anti-cheat]] · [[virtualmachine]] · [[intercidona]]
