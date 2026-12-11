---
title: PatNagle
kind: entity
topics: [game-hacking]
sources:
  - wiki/sources/descriptions/Lunat1q__PatNagle.md
updated: 2026-12-11
confidence: high
---

# PatNagle

**PatNagle** is an external, memory-free fishing bot designed for World of Warcraft (WoW) that automates gameplay mechanics using computer vision and pixel color scanning techniques. Developed in C# with a graphical interface powered by **Avalonia UI**, the project illustrates a classical client-side external automation loop that does not interact directly with game memory or processes. (source: wiki/sources/descriptions/Lunat1q__PatNagle.md)

## Key Technical Features

- **Pixel-Scanning and Vision Automation:** Tracks the real-time coordinates of the fishing bobber on the screen and monitors for visual state transitions. When a splash animation is detected via pixel changes, it triggers the hooking action. (source: wiki/sources/descriptions/Lunat1q__PatNagle.md)
- **Win32 API Capture and Simulation:** Utilizes Win32 APIs for low-level screen capture to fetch visual data, alongside native simulated keyboard and mouse inputs to perform key game actions like casting, hooking, and executing periodic anti-AFK or inventory management tasks. (source: wiki/sources/descriptions/Lunat1q__PatNagle.md)
- **Avalonia UI Dashboard:** Provides a modern cross-platform graphical user interface in C# for configuration and monitoring. (source: wiki/sources/descriptions/Lunat1q__PatNagle.md)

## Security and Anti-Cheat Evasion Context

As an external visual bot, PatNagle relies entirely on the **Frame Observation Boundary** and operating-system-level input simulation rather than memory modification or process injection:

- **Memory-Free Operation:** By avoiding process hooks (`OpenProcess`, `ReadProcessMemory`, or dll injection), it evades traditional client-side anti-cheat memory-protection systems and process scanners. (source: wiki/sources/descriptions/Lunat1q__PatNagle.md)
- **Evasion Trade-offs:** Although immune to standard memory-integrity checks, visual bots remain detectable via alternative heuristic and environmental avenues, such as:
  - **Screen Capture Detection:** Anti-cheats scanning for active screen-grabbing API handles (e.g., Desktop Duplication API or GDI-based hooks).
  - **Input Telemetry:** Repetitive or perfectly human-like patterns in simulated click vectors can be analyzed via behavioral engine algorithms. See [[ai-aimbot-detection]] and [[hardware-input-injection]] for detailed discussions on input evasion/detection models.

## Related

[[ai-aimbot-detection]] · [[hardware-input-injection]] · [[frame-observation-boundary]] · [[overviews/game-hacking]]
