---
title: Frida Hider
kind: entity
topics: [mobile-security, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/renumeration__frida-hider.md
updated: 2026-12-02
confidence: medium
---

# Frida Hider

**Frida Hider** (renumeration/frida-hider) is a rooted **Android** application that packages and launches a **renamed Frida server and injector** from a hidden directory, then spawns a user-chosen package with a Frida script that masks common in-process **Frida presence** checks. (source: wiki/sources/descriptions/renumeration__frida-hider.md)

## Mechanism

| Layer | Behavior |
|-------|----------|
| Deployment | Kotlin app + Android Gradle; **libsu** for root shell; bundled server/injector under a non-default path |
| Evasion (JS) | Hooks **libc** routines for file open, directory access, map reads, and string search to filter Frida-related paths, filenames, and `/proc` map strings |

Targets games and hardened apps that scan for default Frida artifacts on disk or in memory maps—not a substitute for server-side attestation or patched stealth servers alone.

## Workflow

Pick target package from the app UI; the stack starts the hidden server, injects, and loads the bundled hide script. Author notes **VR headset** focus; **largely untested on typical phones**. Intended for mobile game security research and reverse engineering on rooted devices.

Complements script-only hide modules such as [[root-bypass-frida-detection]] and kit workflows [[frida-mobile-kit]] when analysts want an all-in-one rooted launcher rather than manual `frida-server` setup.

## Links

- Repo: https://github.com/renumeration/frida-hider (Cheat / Frida; VR-focused, untested on phones)

## Related

[[frida]] · [[root-bypass-frida-detection]] · [[frida-mobile-kit]] · [[frida-detection-bypass]] · [[anti-frida-bypass]] · [[magisk-frida]] · [[mobile-anti-cheat]] · [[overviews/mobile-security]] · [[overviews/game-hacking]]