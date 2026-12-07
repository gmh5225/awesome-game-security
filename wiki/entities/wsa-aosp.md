---
title: WSA-AOSP
kind: entity
topics: [mobile-security, game-hacking]
sources:
  - wiki/sources/descriptions/Ognisty321__WSA-AOSP.md
updated: 2026-12-07
confidence: medium
---

# WSA-AOSP

Unofficial **Windows Subsystem for Android (WSA)** distribution that keeps Microsoft’s WSA host and vendor layer while replacing the guest with **Android 17** from **AOSP**, a **Linux 6.18** kernel, and host graphics rebuilt from **gfxstream**, **Mesa**, and **ANGLE**. Releases ship as installable Windows builds with **GApps** or **NoGApps** variants, **Berberis** and **Houdini** translation for ARM games, **wsapad** for keyboard-and-mouse game control, and interchangeable root stacks (**KernelSU**, KernelSU-Next, **SukiSU-Nova** with **SuSFS**, **Magisk**, Kitsune Mask, Magisk Alpha). Implementation is primarily **C/C++** for kernel and platform components, with batch-driven Windows setup and **adb**-based app and module tooling. Targets game-security and reverse-engineering workflows on **Windows 11** that need a rooted or instrumented Android desktop environment for mobile games, hooking and memory tools, and compatibility fixes while studying how apps detect root, graphics stacks, and device integrity. Sits in the README `WSA` lane beside [[wsa-builds]], [[wsa-next]], and [[magiskonwsalocal]]. (source: wiki/sources/descriptions/Ognisty321__WSA-AOSP.md)

## Links

- Repo: https://github.com/Ognisty321/WSA-AOSP (README tag: WSA)

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[wsa-builds]] · [[wsa-next]] · [[magiskonwsalocal]] · [[wsa-kernel-su]] · [[wsa-linux-kernel]] · [[kernelsu]] · [[magisk]] · [[zygisk]] · [[mobile-anti-cheat]] · [[mobile-trust-boundaries]]