---
title: Magisk OverlayFS
kind: entity
topics: [mobile-security, game-hacking]
sources:
  - wiki/sources/descriptions/CrackerCat__magisk_overlayfs.md
updated: 2026-12-23
confidence: high
---

# Magisk OverlayFS

**Magisk OverlayFS** is a Magisk module designed to emulate a read-write environment for read-only system partitions on Android 10 and above systemlessly. Utilizing kernel-supported `overlayfs`, it enables write emulation on read-only partitions and seamlessly integrates with other Magisk modules. The tool can also hide custom ROM markers like `addon.d` and `init.d`, and remove legacy non-Magisk root binaries to bypass tamper detection systems such as Momo. (source: wiki/sources/descriptions/CrackerCat__magisk_overlayfs.md)

Its primary use cases include mobile customization, security research, and evading anti-cheat or root-detection mechanisms on Android. By mounting systemless writable layers over system partitions, researchers can deploy custom instrumentation, test modifications, and hide traces of customization from low-level RASP systems.

## Links

- Repo: https://github.com/CrackerCat/magisk_overlayfs

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[magisk]] · [[mobile-anti-cheat]] · [[concepts/mobile-anti-cheat]]
