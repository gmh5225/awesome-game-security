---
title: Root Module Baseline
kind: entity
topics: [mobile-security, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/dioedh__root-module-baseline.md
updated: 2026-12-12
confidence: high
---

# Root Module Baseline

A standardized development baseline and template skeleton designed for building, testing, and packaging robust **Magisk**, **KernelSU**, **APatch**, and **LSPosed** modules. (source: wiki/sources/descriptions/dioedh__root-module-baseline.md)

**Key features:**
- **Cross-Framework Support:** Provides skeleton directories and configurations targeting Magisk's shell-based systemless script lifecycles as well as modern LSPosed modules leveraging Java and the Modern Xposed API.
- **Automated Toolchain:** Features an extensive PowerShell-based build and verification toolchain to perform static consistency checks and automate ZIP/APK packaging.
- **Verification Workflow:** Implements structured log protocols to facilitate on-device runtime validation, making it an essential baseline for Android system developers, reverse engineers, and security researchers wishing to develop and test custom hooks.

## Links

- Repo: https://github.com/dioedh/root-module-baseline

## Related

[[overviews/mobile-security]] · [[overviews/game-hacking]] · [[overviews/reverse-engineering]] · [[magisk]] · [[kernelsu]] · [[apatch]] · [[lsposed-universal-template]] · [[zygisk]]
