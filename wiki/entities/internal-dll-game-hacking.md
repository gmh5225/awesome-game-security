---
title: Internal DLL Game Hacking
kind: entity
topics: [game-hacking, anti-cheat]
sources:
  - wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md
updated: 2026-12-16
confidence: high
---

# Internal DLL Game Hacking

**Internal-DLL-Game-Hacking** (JustinAngara/Internal-DLL-Game-Hacking) is an educational C and C++ game security suite that concurrently implements a user-mode anti-cheat framework and an internal game hack on Windows. It is designed as a practical learning and testing environment for reverse engineering, defensive anti-cheat development, and offensive bypass research. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)

## Core Components

The suite is divided into dual offensive and defensive pipelines to simulate real-world game security dynamics:

### 1. Defensive Suite: Argus Anti-Cheat
Argus is a user-mode anti-cheat client designed to protect game processes, detect injection attempts, and monitor for debugger presence:
- **Injection Detection:** Specifically monitors and detects manual mapping techniques (such as those employed by the companion loader). (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)
- **Anti-Debugging:** Actively detects debugging environments to prevent interactive reverse engineering. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)
- **Memory Protection:** Implements memory patching protection and scanning to prevent runtime memory tampering. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)
- **Screenshots:** Supports taking and saving screenshots to detect transient visual/on-screen overlays. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)
- **Kernel-Mode Driver & Server:** Accompanied by a kernel-mode driver and a custom HTTP communication server to handle secure reporting and telemetry. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)

### 2. Offensive Suite: Neoptolemus Internal Cheat
Neoptolemus is an internal game hack primarily implemented in C++:
- **Rendering Overlay:** Features a DirectX 11-based internal cheat interface. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)
- **Target Games:** Pre-configured to target popular game titles such as *Counter-Strike* and *AssaultCube*. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)
- **Advanced Hooking:** Utilizes both [[detours | Microsoft Detours]] and MinHook libraries to hook critical APIs and capture control flow. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)

### 3. Offensive Loader: Hermes Manual Map Loader
Hermes is a manual mapping loader built to inject internal DLL payloads (like Neoptolemus) directly into game processes while evading simple Windows API-based hook detection. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)

## Advanced Offensive & Evasion Techniques

To test the capabilities of Argus and other modern anti-cheats, the offensive DLL includes:
- **Return Address Spoofing:** Evades call-stack walking and return-address validation checks used by anti-cheats to detect untrusted code calling system APIs. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)
- **Polymorphic Code Generation:** Generates code with changing binary signatures to bypass static signature detection. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)
- **Code Obfuscation:** Employs advanced obfuscation techniques to complicate static disassembly and reverse engineering of the cheat DLL. (source: wiki/sources/descriptions/JustinAngara__Internal-DLL-Game-Hacking.md)

## Links

- **Repository:** https://github.com/JustinAngara/Internal-DLL-Game-Hacking

## Related Pages

- [[overviews/game-hacking]]
- [[overviews/anti-cheat]]
- [[concepts/kernel-callbacks]]
- [[entities/detours]]
