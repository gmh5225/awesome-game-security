---
title: HFW
kind: entity
topics: [mobile-security, anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/everyoneexe__HFW.md
updated: 2026-11-29
confidence: medium
---

# HFW

**HFW** is a rooted **Android LSPosed and Vector** module that hooks the **system framework** (`system_server` / package-manager presentation APIs) instead of repatching target APKs. Installed apps keep their original signatures, data directories, and update channels while **display names**, **launcher icons**, and **visibility** can be changed from framework scope. (source: wiki/sources/descriptions/everyoneexe__HFW.md)

Built in **Kotlin** with Gradle, a **Jetpack Compose** manager UI, and **libxposed** API 101/102 backends (hot-reload on newer APIs). Rules can be global or **per Android user profile** (main, work, clone, private space), with granular hide scopes across launchers, shortcuts, share sheets, widgets, notifications, and related system pickers. The module can discover and toggle other **Xposed** modules. Optional bundled **SELinux** policy extends custom icon overlays on **Android 14+** when installed through common root managers.

Use cases called out in the upstream description include on-device privacy customization, **multi-user sandbox testing**, and studying **framework-level hooking** as an alternative to repackaging when altering how apps appear to the OS and launchers — relevant to **package-enumeration** probes, root/LSPosed hide research, and mobile anti-cheat **installed-app inventory** checks.

## Links

- Repo: https://github.com/everyoneexe/HFW (LSPosed/Vector module; hooks `system_server` to rename apps, swap icons, and hide apps or Xposed modules per profile without patching APKs)

## Related

[[overviews/mobile-security]] · [[overviews/anti-cheat]] · [[overviews/game-hacking]] · [[hidemyandroid]] · [[lianxue-oneclick-hide-pro]] · [[lsposed-universal-template]] · [[xposed-module-kit]] · [[applist-detector]] · [[mobile-anti-cheat]]