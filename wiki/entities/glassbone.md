---
title: Glassbone
kind: entity
topics: [windows-kernel, reverse-engineering, anti-cheat]
sources:
  - wiki/sources/descriptions/rennerdo30__glassbone.md
updated: 2026-12-09
confidence: high
---
# Glassbone

Glassbone is an experimental compatibility layer that enables native execution of Windows .exe programs and .sys kernel drivers on Linux, bypassing the need for virtual machines or Wine. It achieves this by running Windows user-mode DLLs directly against its custom NT syscall layer and loading unmodified Windows drivers into Linux Ring 0. The project primarily uses Rust for user-space tools and C for its Linux kernel module, `glassbone.ko`.

Key features include native desktop integration for .exe files via `binfmt_misc` and a Wayland-based control center for managing the environment. This project is ideal for researchers and developers in game security, anti-cheat, and reverse engineering who require direct Windows binary execution on a Linux host.

(source: wiki/sources/descriptions/rennerdo30__glassbone.md)
