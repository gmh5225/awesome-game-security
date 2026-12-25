---
title: SpongeCC
kind: entity
topics: [game-hacking, anti-cheat, graphics-api]
sources:
  - wiki/sources/descriptions/h1meji__SpongeCC.md
updated: 2026-12-25
confidence: medium
---

# SpongeCC

**SpongeCC** (h1meji/SpongeCC) is an injectable C++20 client for **Minecraft 1.8.9** that enables deep interaction with the game's Java Virtual Machine (JVM). It features a **JNI** and **JVMTI** bridge to locate the running JVM and class loader without requiring a Java agent, alongside a custom runtime mapping system for vanilla, Forge, and Lunar platforms. The tool leverages native API hooking to render a **Dear ImGui** overlay and implements a Java method hooking framework to observe, cancel, or modify Java-level behavior. (source: wiki/sources/descriptions/h1meji__SpongeCC.md)

Designed for developers and reverse engineers, it serves as both a full-featured client and a modular template for studying and testing JVM-based game security and modifications.

## Core Features

- **JNI and JVMTI Bridge**: Locates the running JVM and class loader without requiring a traditional Java agent.
- **Multi-Platform Runtime Mapping**: Supports vanilla Minecraft, Forge, and Lunar platforms via custom runtime mapping.
- **Native API Hooking**: Renders a Dear ImGui overlay directly in the game process.
- **Java Method Hooking Framework**: Allows observing, canceling, or modifying Java-level game behavior.

## Positioning

SpongeCC is positioned as an educational template and utility for **JVM-based game security research** and modding. It stands alongside offensive internal DLL clients like [[phantom-client]] that hook JVM runtimes to manipulate Minecraft gameplay. On the defense side, it contrasts with passive observers and scanners like [[rain-injectable]] and [[zyguard]] that inspect JVMTI hooks or analyze client anomalies.

## Links

- Repo: https://github.com/h1meji/SpongeCC

## Related

[[phantom-client]] · [[rain-injectable]] · [[zyguard]] · [[present-hook]] · [[imgui]] · [[overviews/game-hacking]] · [[overviews/anti-cheat]]
