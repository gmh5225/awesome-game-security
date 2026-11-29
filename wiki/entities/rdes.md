---
title: RDES (Root Disable Enable Switch)
kind: entity
topics: [mobile-security, anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/zelect0r__rdes.md
updated: 2026-11-29
confidence: medium
---

# RDES (Root Disable Enable Switch)

**Magisk / KernelSU / APatch module** that temporarily removes root fingerprints by flashing a **stock boot image**, then restores the prior **patched boot** without manual recovery workflows. Implementation is mostly shell scripts plus an HTML/JavaScript **WebUI** with one-tap disable and undo, **SHA-256** image checks, A/B slot and image status, and multilingual UI. (source: wiki/sources/descriptions/zelect0r__rdes.md)

Restoration is automated through an **OrangeFox recovery ramdisk hook** that runs before **FBE** decryption on encrypted devices, with `openrecoveryscript` entries and a bundled recovery ZIP as fallbacks. Targets **A/B** devices, recognizes common patched boot naming patterns, and stages restore assets on shared storage and unencrypted data paths.

Useful for power users and mobile security researchers who need a **reversible** way to silence Magisk, KernelSU, or APatch boot-level signals—e.g. when apps or games probe root or boot integrity—distinct from userspace DenyList/Shamiko hide stacks.

Listed in the README under **Cheat → Magisk**.

## Links

- Repo: https://github.com/zelect0r/rdes

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[mobile-anti-cheat]] · [[magisk]] · [[kernelsu]] · [[apatch]] · [[zamr]] · [[webui-x-portable]] · [[android-boot-image-editor]] · [[android-bootable-recovery-ofrp]] · [[pixel-flasher]]