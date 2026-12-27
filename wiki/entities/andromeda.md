---
title: Andromeda
kind: entity
topics: [mobile-security, game-hacking]
sources:
  - wiki/sources/descriptions/imomao__Andromeda.md
updated: 2026-12-27
confidence: medium
---

# Andromeda

Rootless iOS 15–17 (palera1n/Dopamine) tweak that bypasses jailbreak and client-integrity detection in dating and social media apps. Adapted from the [[shadow]] architecture and written in Objective-C, C, and Logos. (source: wiki/sources/descriptions/imomao__Andromeda.md)

It hooks system and Objective-C runtime functions through MobileSubstrate, Substitute, or ElleKit to:

- Hide filesystem traces, injected libraries, and debugger state
- Bypass App Attest and DeviceCheck
- Filter sandbox checks and Mach bootstrap lookups
- Spoof hardware identifiers, including MobileGestalt fingerprinting
- Add variance to touch events so they resemble behavioral biometrics

The source lists these as features; it gives no per-app or per-version success evidence, and does not say how the App Attest / DeviceCheck bypass fares against server-side validation. Games are not a stated target; the relevance here is to the same class of iOS client checks. (source: wiki/sources/descriptions/imomao__Andromeda.md)

## Links

- Repo: https://github.com/imomao/Andromeda

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[concepts/mobile-anti-cheat]] · [[shadow]] · [[dopamine]] · [[palera1n]] · [[ihide]] · [[ios-jailmonkey-bypass-17.30]] · [[aaoracled]]
