---
title: Android Injector
kind: entity
topics: [mobile-security, game-hacking, reverse-engineering]
sources:
  - wiki/sources/descriptions/reveny__Android-Injector.md
updated: 2026-12-31
confidence: medium
---

# Android Injector

**Android Injector** (reveny) is a **rooted Android GUI** application that loads native shared libraries into a selected running app process. The project README also advertises **DEX injection**. The UI is **Kotlin** with **Jetpack Compose** and **Material 3**; a **C++ NDK** layer attaches to the chosen process, stages the library, and loads it remotely. Optional **auto-launch** or **kill-before-launch** of the target package is available. Root shell and IPC use **libsu**. Supported OS range is **Android 7 through 17** on **arm**, **arm64**, **x86**, and **x86_64**, including ARM emulation on many emulators. On-device extras include searchable app and library pickers, injection and native log viewing, and **package-name spoofing** by repackaging and re-signing the APK. The project is aimed at Android reverse engineering and game security work that needs a convenient on-device library injector. (source: wiki/sources/descriptions/reveny__Android-Injector.md)

README lists it as a GUI app that **ptrace-injects** `.so` libraries into target apps, with package-name spoofing and root injection. (source: wiki/sources/descriptions/reveny__Android-Injector.md)

Sits in the Cheat / **injection:android** lane beside the same author's CLI-style [[android-ptrace-injector]]. Contrasts with no-root Virtual Space inject via [[android-virtual-inject]], Zygote/Zygisk early-load paths such as [[zygisk-myinjector]], and ptrace-free research such as [[linjector-rs]]. Complements other rooted ptrace GUI/CLI injectors including [[android-super-inject]], [[android-dll-injector]], and [[inject-hooks-android-rs]].

## Links

- Repo: https://github.com/reveny/Android-Injector (README: ptrace-injects `.so` libraries; package-name spoofing; root injection)

## Related

[[android-ptrace-injector]] · [[android-virtual-inject]] · [[android-super-inject]] · [[android-dll-injector]] · [[inject-hooks-android-rs]] · [[linjector-rs]] · [[zygisk-myinjector]] · [[frida]] · [[magisk]] · [[overviews/mobile-security]] · [[overviews/game-hacking]]
