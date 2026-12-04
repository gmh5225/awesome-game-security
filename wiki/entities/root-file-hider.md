---
title: RootFileHider
kind: entity
topics: [mobile-security, game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/0556sagar__RootFileHider.md
updated: 2026-12-04
confidence: medium
---

# RootFileHider

**RootFileHider** (0556sagar) is an **Android LSPosed/Xposed** module that hides user-configured files and directories from other apps on rooted devices. A Java Gradle Android app hooks core `java.io.File` APIs so existence checks, directory listings, length queries, and `FileInputStream` opens behave as if selected absolute paths do not exist. (source: wiki/sources/descriptions/0556sagar__RootFileHider.md)

## Configuration

The companion UI adds and removes paths stored in **shared preferences**. When **KernelSU SuSFS** is available, the module can register the same paths for kernel-level hiding alongside the Java hooks.

## Use cases

Targets **mobile game security**, integrity bypass, and reverse-engineering workflows where clients scan the filesystem for root artifacts (`su`, Magisk paths, hook binaries) or other sensitive locations.

README category: Cheat / Xposed (LSPosed module with configurable path list; File existence/access API hooks + optional SuSFS apply).

## Links

- Repo: https://github.com/0556sagar/RootFileHider

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[mobile-anti-cheat]] · [[riru-momo-hider]] · [[hidemyandroid]] · [[root-detection-low-level]] · [[xposed-module-kit]] · [[kernelsu]] · [[susfs-lkm-loader]] · [[rooturk-kernel]]