---
title: Andromeda
kind: entity
topics: [mobile-security, game-hacking]
sources:
  - wiki/sources/descriptions/imomao__Andromeda.md
updated: 2026-12-19
confidence: medium
---

# Andromeda

A rootless jailbreak detection bypass tweak for iOS 15–17 (palera1n/Dopamine) designed to hook and manipulate application runtime behavior to evade anti-tamper and client-integrity checks. (source: wiki/sources/descriptions/imomao__Andromeda.md)

Adapted from the [[shadow]] architecture, Andromeda implements widespread API hooking via MobileSubstrate in Objective-C, C, and Logos to intercept:
- Filesystem queries (to mask jailbreak artifacts)
- Anti-debugging system calls (such as `ptrace` checks)
- Apple App Attest checks (tamper evidence)
- `dyld` image loading (to mask loaded jailbreak libraries and dylibs)

It also features device hardware fingerprint spoofing via MobileGestalt hardware bypasses, micro-jitter touch behavioral simulation to bypass automation detection, and custom bypass modules for popular dating and social media applications. This makes it a comprehensive resource for reverse engineers, security researchers, and mobile developers studying iOS application hardening and integrity verification systems.

## Links

- Repo: https://github.com/imomao/Andromeda

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[concepts/mobile-anti-cheat]] · [[shadow]] · [[dopamine]] · [[palera1n]] · [[ihide]] · [[ios-jailmonkey-bypass-17.30]] · [[aaoracled]]
