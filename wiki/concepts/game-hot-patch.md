---
title: Game Hot Patch
kind: concept
topics: [game-development, anti-cheat]
sources:
  - wiki/sources/README-categories.md
updated: 2026-12-09
confidence: medium
---

Game hot patching refers to the ability to apply updates or fixes to a running game without requiring a full client restart or reinstallation. This is critical for maintaining game stability and quickly addressing bugs or exploits. From a security perspective, hot patching mechanisms must be robust to prevent attackers from injecting malicious code or bypassing legitimate updates.

## Key Aspects
*   **Dynamic Code Loading:** Loading and executing new code segments during runtime.
*   **Memory Patching:** Modifying in-memory code or data structures.
*   **Update Distribution:** Securely delivering patches to clients.

## Relevant Technologies
*   `xLua`: Tencent's hotfix solution for Unity, based on Lua.
*   `InjectFix`: Tencent's hotfix solution for C# in Unity.
*   `hybridclr`: A solution for Unity that allows C# code to be hot-patched.
