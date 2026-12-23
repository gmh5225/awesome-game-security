---
title: Auto-Android App Modding Tool
kind: entity
topics: [mobile-security, reverse-engineering, game-hacking]
sources:
  - wiki/sources/descriptions/VarshaWanjari0__Auto-Android-App-Modding-Tool.md
  - wiki/sources/descriptions/PowerAnyPotato__Auto-Android-App-Modding-Tool.md
updated: 2026-12-23
confidence: medium
---

# Auto-Android App Modding Tool

**UAMT** (Ultimate Auto Android App Modding Toolkit) is a lightweight, no-root Android application and Termux command-line tool designed for modifying and patching APKs directly on Android devices. It automates Frida Gadget and custom native library injection using a native ELF patcher (such as **patchelf**) or a Smali DEX fallback mechanism (such as **APKEditor**) depending on targets like `libil2cpp.so` and `libunity.so`. (source: wiki/sources/descriptions/VarshaWanjari0__Auto-Android-App-Modding-Tool.md, wiki/sources/descriptions/PowerAnyPotato__Auto-Android-App-Modding-Tool.md)

The workflow covers automated dependency setup, multi-ABI Frida Gadget downloads, editing Android Manifest flags to force debuggability, zip-aligning, and signing packages with v1, v2, and v3 signatures. It also includes safeguards like adding missing `INTERNET` permission to reduce common modding failures. The project is primarily developed in Kotlin for the mobile GUI on Android and Python for the curses-based/TUI command-line interface inside Termux, serving as a comprehensive, all-in-one utility for reverse engineers, game security analysts, and mobile application researchers. (source: wiki/sources/descriptions/PowerAnyPotato__Auto-Android-App-Modding-Tool.md)

Complements Bash orchestration [[apk-sh]] and on-device ROM/APK toolkit [[tool-tree]] when analysts want an all-on-phone modding lane inside [[termux-app]] for dynamic instrumentation, Unity/IL2CPP mobile RE, and APK modding research.

## Links

- VarshaWanjari0 Repo: https://github.com/VarshaWanjari0/Auto-Android-App-Modding-Tool
- PowerAnyPotato Repo: https://github.com/PowerAnyPotato/Auto-Android-App-Modding-Tool

## Related

[[frida]] · [[il2cpp]] · [[apk-sh]] · [[tool-tree]] · [[termux-app]] · [[android-modding]] · [[overviews/mobile-security]] · [[overviews/reverse-engineering]]
