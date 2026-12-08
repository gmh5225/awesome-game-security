---
title: dex2c
kind: entity
topics: [mobile-security, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/Anon4You__dex2c.md
updated: 2026-12-08
confidence: medium
---

# dex2c

**dex2c** (Anon4You/dex2c) is a **Dalvik-to-C++ JNI compiler** that hardens Android APKs by translating selected **Java or Kotlin** methods from Dalvik bytecode into native C++, then repacking the app with a generated **`libdex2c.so`**. The toolchain is implemented mainly in Java with a bundled C++ runtime: **dexlib2** parses DEX, and the pipeline repacks APKs as **ZIP** without an **apktool** decode/rebuild round trip. It supports **multi-dex** APKs, **per-ABI NDK** builds, **regex** and **annotation** method filters, **RegisterNatives** mode, optional **string** and **OLLVM** obfuscation, and **in-memory packed** native libraries. Workflows are oriented toward **Termux** on-device builds with **JDK 17**, **CMake**, and the **Android NDK**. Targets developers and security researchers who want sensitive app or game logic moved out of easily decompiled DEX and into native code. (source: wiki/sources/descriptions/Anon4You__dex2c.md)

Sits in the APK hardening / Dex2C lane beside packer [[hyapk]] (which can also lower methods via Dex2C) and smali obfuscators such as [[obfuscapk]]; pairs with DEX analysis tools [[jadx]], [[apktool]], and [[dalvikus]] when studying protected mobile clients.

## Mechanisms

| Component | Role |
|-----------|------|
| Dalvik → C++ JNI | Selected methods compiled to native code in `libdex2c.so` |
| dexlib2 + ZIP repack | Direct APK modification without apktool round trip |
| Method filters | Regex and annotation-based selection |
| RegisterNatives | Alternate JNI registration mode |
| NDK / multi-dex | Per-ABI native builds; multi-dex APK support |
| Optional OLLVM / strings | Native obfuscation and string protection |
| In-memory packed libs | Packed native library loading |

## Links

- Repo: https://github.com/anon4you/dex2c

## Related

[[hyapk]] · [[obfuscapk]] · [[jadx]] · [[apktool]] · [[dalvikus]] · [[mobile-anti-cheat]] · [[overviews/mobile-security]] · [[overviews/reverse-engineering]]