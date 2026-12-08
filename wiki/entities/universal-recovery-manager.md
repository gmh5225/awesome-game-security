---
title: Universal Recovery Manager
kind: entity
topics: [mobile-security, game-hacking]
sources:
  - wiki/sources/descriptions/arash25363__Universal-Recovery-Manager.md
updated: 2026-12-08
confidence: medium
---

# Universal Recovery Manager

**Universal Recovery Manager** (arash25363/Universal-Recovery-Manager) is a rooted **Android module** for handsets with a **dedicated recovery partition**. It exposes recovery detection, backup, image validation, controlled flashing, and post-flash verification through a **browser-based WebUI** and companion shell tooling. (source: wiki/sources/descriptions/arash25363__Universal-Recovery-Manager.md)

## Catalog lane

Magisk, KernelSU, and APatch module with WebUI for dedicated recovery-partition detection, backup, image validation, controlled flashing, and SHA-256 verification. (source: wiki/sources/descriptions/arash25363__Universal-Recovery-Manager.md)

## Implementation

POSIX **Bash** scripts handle partition I/O, discovery, logging, and reboot workflows. The WebUI uses HTML, CSS, and JavaScript and invokes host commands through a **`window.ksu.exec`** bridge (KernelSU-style WebUI hosts; compatible Magisk/APatch WebUI runtimes). Writes require **user confirmation**; image integrity uses **SHA-256** hashing and **read-back verification** after flashes. (source: wiki/sources/descriptions/arash25363__Universal-Recovery-Manager.md)

## Audience

Researchers and power users maintaining **custom recovery images**, exporting discovery/diagnostic reports, and managing recovery firmware on rooted Android hardware—relevant to mobile integrity, rooting workflows, and low-level device security research.

## Positioning

Complements host-side boot/recovery unpack tooling such as [[android-boot-image-editor]] and full custom recovery codebases such as [[android-bootable-recovery-ofrp]]. Pairs with boot-image swap modules such as [[rdes]] when lab work spans both **boot** and **recovery** partitions. Sits beside evidence-preservation modules such as [[vd-backup]] on the same Magisk/KernelSU/APatch root stacks.

## Links

- Repo: https://github.com/arash25363/Universal-Recovery-Manager

## Related

[[overviews/mobile-security]] · [[mobile-trust-boundaries]] · [[magisk]] · [[kernelsu]] · [[apatch]] · [[android-boot-image-editor]] · [[android-bootable-recovery-ofrp]] · [[rdes]] · [[flashkit]] · [[vd-backup]]