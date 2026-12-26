---
title: AntiCheat Lab (17wss)
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/17wss__Anti_cheat.md
updated: 2026-12-26
confidence: high
---

# AntiCheat Lab (17wss)

**AntiCheat Lab** (17wss/Anti_cheat) is an open-source educational game security and anti-cheat demonstration platform built with C++17 and Raylib 5.5. It features a 3D FPS arena game designed to demonstrate common game hacking vectors and their corresponding Win32 anti-cheat defense implementations in real time. This project serves as an interactive lab for operating systems and systems security courses, helping students and developers understand game vulnerabilities and defensive engineering. (source: wiki/sources/descriptions/17wss__Anti_cheat.md)

## Attack & Defense Demonstrations

The platform simulates three classic game cheat attack vectors and showcases their corresponding real-time defense mechanisms:

| Attack Vector | Defensive Mitigation | Technical Implementation |
| :--- | :--- | :--- |
| **Texture-Tampering Wallhacks** | Asset Integrity Validation | SHA-256 validation of game assets. |
| **External Memory Tampering** | Double-Value Shadow Memory | XOR shadow memory shielding. |
| **Remote DLL Injection** | Inline API Hooking | `LoadLibraryA` inline hooking combined with YARA-like signatures. |

## Distinction

Not to be confused with:
- [[anticheat-lab]] (Ogonx) — A structured six-month self-study curriculum for game anti-cheat using VM-only builds.
- [[anticheat-lab-senolbasyigit]] (senolbasyigit) — A memory auditing toolkit and Claude Code skill for pre-release game security audits.

## Links

- Repo: https://github.com/17wss/Anti_cheat
