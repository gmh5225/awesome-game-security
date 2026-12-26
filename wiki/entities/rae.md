---
title: RAE
kind: entity
topics: [mobile-security, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/argendo__rae.md
updated: 2026-12-26
confidence: high
---

# RAE

**Rooted Android Emulator (RAE)** (argendo/rae) is an automated command-line utility written in Python that sets up, roots, and configures reproducible Android emulators (Pixel AVDs) across macOS, Linux, and Windows. (source: wiki/sources/descriptions/argendo__rae.md)

**Capabilities:** It automates the provisioning of Android Studio, the Android SDK, and Android Virtual Devices (AVDs). It patches the emulators' private ramdisks with **Kitsune Magisk** to enable persistent root access. It also includes advanced security assessment features such as:
- Deploying system-trusted certificates (e.g., for Burp HTTPS interception).
- Configuring device-wide proxies.
- Enabling root-hiding capabilities.

It provides a non-destructive, dependency-free workspace for security researchers, application testers, and mobile game reverse engineers.

## Links

- Repo: https://github.com/argendo/rae

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[rooted-android-game-vm]] · [[bluestacks-root]] · [[rootavd]] · [[mobile-anti-cheat]] · [[android-emulator-detection]]
