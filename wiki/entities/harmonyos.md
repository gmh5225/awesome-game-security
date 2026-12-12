---
title: HarmonyOS Research Emulator
kind: entity
topics: [mobile-security, emulation, reverse-engineering]
sources:
  - wiki/sources/descriptions/keowu__HarmonyOS.md
updated: 2026-12-12
confidence: high
---

# HarmonyOS Research Emulator

An independent HarmonyOS NEXT emulator and desktop research environment designed for developers and security researchers to run, inspect, and trace the guest operating system outside of DevEco Studio. (source: wiki/sources/descriptions/keowu__HarmonyOS.md)

## Key Features

- **Custom QEMU Build:** Integrates a reconstructed Teleport Express virtual device.
- **Graphical Desktop Manager:** Uses PyImgui for managing the desktop interface.
- **HDC Client Integration:** Bundles the official OpenHarmony HDC client.
- **Advanced Reverse Engineering & Analysis:** Supports system call tracing, memory inspection, network monitoring, process exploration, crash analysis, and includes a bundled ArkUI-based web browser.
- **SDK-free Sandbox:** Serves as a standalone environment for analyzing HarmonyOS internals and app behaviors without heavy SDK requirements.

## Links

- Repo: https://github.com/keowu/HarmonyOS

## Related

[[overviews/mobile-security]] · [[overviews/emulation]] · [[smo-harmony]] · [[dayu]] · [[arkdecompiler]]
