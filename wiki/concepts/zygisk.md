---
title: Zygisk
kind: concept
topics: [mobile-security, game-hacking]
sources:
  - wiki/sources/skills/mobile-security.md
  - wiki/sources/descriptions/ri-char__zygisk-dump-dex.md
  - wiki/sources/descriptions/reveny__Zygisk-ImGui-Mod-Menu.md
  - wiki/sources/descriptions/fedes1to__Zygisk-ImGui-Menu.md
  - wiki/sources/descriptions/zensu357__ksurusda.md
  - wiki/sources/descriptions/PerformanC__ReZygisk.md
  - wiki/sources/descriptions/Dr-TSNG__ZygiskOnKernelSU.md
  - wiki/sources/descriptions/PShocker__Zygisk-MagiskHide.md
  - wiki/sources/descriptions/MhmRdd__NoHello.md
  - wiki/sources/descriptions/Dispa1r__Integrated_kernel_module.md
  - wiki/sources/descriptions/zelect0r__zamr.md
  - wiki/sources/descriptions/Admirepowered__Zygisk_mod.md
  - wiki/sources/descriptions/VeryBaaad__ZygiskNextNext.md
  - wiki/sources/descriptions/VeryBaaad__ZNNext.md
  - wiki/sources/descriptions/hex91__zygisk-gadget-stealth.md
  - wiki/sources/descriptions/stupidgiraffe__android-root-feed-bridge.md
  - wiki/sources/descriptions/Abhi-Hackz__SentryProbe.md
  - wiki/sources/descriptions/BhargavPalan__DisableFlagSecureZygisk.md
updated: 2026-12-24
confidence: medium
---

# Zygisk

Magisk **Zygisk** API for native modules that hook the Android app specialization path—code runs inside `zygote`/`app_process` during fork before the target app's Java bootstrap completes. Primary injection surface for early native load, DEX extraction, and GLES overlay menus on rooted devices. (source: wiki/sources/skills/mobile-security.md)

## Module lifecycle

1. **`onLoad`** — receive `zygisk::Api` + `JNIEnv`; stash handles for later hooks.
2. **`preAppSpecialize`** — runs before the app process specializes (package name / UID known); filter target packages here.
3. **`postAppSpecialize`** — runs after specialization; inject native agents, hook `dlopen`, or attach render/input hooks before `Application.onCreate` / static class init.

Modules compile as `.so` loaded by Magisk's Zygisk loader ([[magisk]] DenyList / Shamiko may hide root from apps that also scan Zygisk artifacts).

## Root-hide modules

- **[[zygisk-magiskhide]]** — Zygisk Magisk module recreating MagiskHide-style concealment; native code hides Magisk mounts and patches sensitive system properties root checks probe. (source: wiki/sources/descriptions/PShocker__Zygisk-MagiskHide.md)
- **[[nohello]]** — Zygisk module hiding root and Zygisk artifacts; blacklist/whitelist modes and mount-rule unmount logic; Magisk/KernelSU/APatch; root-detection resistance research. (source: wiki/sources/descriptions/MhmRdd__NoHello.md)

## Standalone runtimes

- **[[rezygisk]]** — open-source C reimplementation of the Zygisk API stack; Magisk/KernelSU/APatch; lighter binaries, module packaging, and operational tooling for transparent Zygisk-compatible injection. (source: wiki/sources/descriptions/PerformanC__ReZygisk.md)
- **[[zygisk-on-kernelsu]]** — standalone Zygisk runtime with API compatibility for KernelSU; can replace Magisk built-in Zygisk; documents KernelSU/Magisk/APatch requirements and compatibility notes. (source: wiki/sources/descriptions/Dr-TSNG__ZygiskOnKernelSU.md)
- **[[zygisk-mod]]** — standalone Zygisk runtime interface (Kotlin + native); KernelSU/APatch/Magisk; alternative module-loading path when built-in or closed Zygisk stacks are unavailable; flexible process injection and module experimentation for security/modding research. (source: wiki/sources/descriptions/Admirepowered__Zygisk_mod.md)
- **[[zygisk-next-next]]** — open-source Magisk/KernelSU/APatch module reimplementing the **ZygiskNext module API** without the closed-source ZygiskNext runtime; C++ in-process loader (inline/PLT hooks via Dobby, ShadowHook, rv64hook, LSPlt, ByteHook, xHook, PLTI; HyperOS Runtime injection); Rust ptrace/eBPF injector daemon; Android 5+. (source: wiki/sources/descriptions/VeryBaaad__ZygiskNextNext.md)
- **[[znnext]]** — open-source Magisk-style **Magisk/KernelSU/APatch** module for **ZygiskNext API** modules (not generic Zygisk); C++ in-process loader with multiple inline/PLT hook backends; Rust daemon coordinates injection with optional kernel-assisted process tracking (tracefs, proc connector, eBPF); KernelSU WebUI (Vue/TypeScript). (source: wiki/sources/descriptions/VeryBaaad__ZNNext.md)

## Game-security uses

- **DEX/metadata extraction** — [[zygisk-dump-dex]] hooks `libdexfile.so` on Android 14/15.
- **Overlay menus** — [[zygisk-imgui-menu]] (fedes1to; ImGui + cURL; `hook.cpp`; cheat / render-draw) (source: wiki/sources/descriptions/fedes1to__Zygisk-ImGui-Menu.md); in-dev [[zygisk-imgui-mod-menu]] and hobby [[zygisk-imgui-modmenu]]; complements non-Zygisk GLES templates ([[imgui-native-modmenu]], [[imgui-unity]]).
- **Stealth Frida gadget** — [[ksurusda]] (Zygisk `postAppSpecialize`; Rusda anti-detection Frida kernel; library remapping, ptrace/startup anti-debug evasion; WebUI/JSON; TCP listen + offline script modes; KernelSU/Magisk/APatch). (source: wiki/sources/descriptions/zensu357__ksurusda.md) [[zygisk-gadget-stealth]] (hex91; pins official Gadget to a fixed Frida release; per-app whitelist, maps/path hygiene, optional thread-name masking and quiet logs, Web UI + PC helpers; no APK repack or ptrace attach). (source: wiki/sources/descriptions/hex91__zygisk-gadget-stealth.md)
- **Kernel + Zygisk RE stack** — [[integrated-kernel-module]] (Dispa1r; lsdriver LKM + rfrida_zygisk; PTE-remap memory R/W, wxshadow W^X shadow-page stealth breakpoints, ptrace-less Frida agent via anonymous-mmap ELF linker; virtual touch/gyro/GNSS; rooted Android game RE). (source: wiki/sources/descriptions/Dispa1r__Integrated_kernel_module.md)
- **Conflict management** — managed-instrumentation workflows may disable conflicting Zygisk modules, reboot for analysis, then restore (source: wiki/sources/skills/mobile-security.md).
- **Module distribution** — curated MMRL catalog [[zamr]] indexes Zygisk runtimes, Zygisk Assistant, HMA-OSS Zygisk, and related root-hide/integrity modules for Magisk/KernelSU/APatch with hourly JSON manifest refresh. (source: wiki/sources/descriptions/zelect0r__zamr.md) Federated hub [[android-root-feed-bridge]] (RootAtlas) merges MMRL JSON, KernelSU Next manifests, and independent GitHub module repos into unified feeds with provenance reports and upstream-only download links. (source: wiki/sources/descriptions/stupidgiraffe__android-root-feed-bridge.md)
- **Security-testing companion** — [[sentryprobe]] is a Kotlin-based companion app and custom Zygisk module for rooted Android that provides toggle switches for CA certificate injection, proxy routing, SSL pinning bypass, and root/hook detection evasion. It also features a memory-based DEX dumper and an automated attack-surface probe. (source: wiki/sources/descriptions/Abhi-Hackz__SentryProbe.md)
- **Screen and restriction bypass** — [[disable-flag-secure-zygisk]] disables Android's `FLAG_SECURE` restrictions system-wide on Android 12+ using LSPlant and Dobby, allowing screenshot and screen-recording capability and preventing screenshot detection in the system server even for applications on the Zygisk DenyList or unmounted from root. (source: wiki/sources/descriptions/BhargavPalan__DisableFlagSecureZygisk.md)

Pair with [[research-rigor]] when generalizing injection timing across OEM/Android versions.

## Related

[[magisk]] · [[kernelsu]] · [[rezygisk]] · [[zygisk-on-kernelsu]] · [[zygisk-mod]] · [[zygisk-next-next]] · [[znnext]] · [[zygisk-magiskhide]] · [[nohello]] · [[magiskhide]] · [[frida]] · [[ksurusda]] · [[zygisk-gadget-stealth]] · [[integrated-kernel-module]] · [[il2cpp]] · [[zygisk-dump-dex]] · [[zygisk-imgui-menu]] · [[zygisk-imgui-mod-menu]] · [[zygisk-imgui-modmenu]] · [[zamr]] · [[android-root-feed-bridge]] · [[fox-magisk-module-manager]] · [[mobile-anti-cheat]] · [[overviews/mobile-security]] · [[overviews/game-hacking]] · [[sentryprobe]] · [[disable-flag-secure-zygisk]]
