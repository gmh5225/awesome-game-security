---
title: AnticheatManager
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/neonekki__AnticheatManager.md
  - wiki/sources/README-categories.md
updated: 2026-12-06
confidence: medium
---

# AnticheatManager

**WinUI 3 desktop switcher** (C# / .NET 8, MVVM with CommunityToolkit.Mvvm) that coordinates **one-click presets** between everyday low-overhead gaming and competitive kernel anti-cheat setups by toggling **BIOS virtualization**, **Windows VBS / HVCI (memory integrity)**, **DeviceGuard registry settings**, and **kernel anti-cheat services**—with **registry snapshots** before each change and **without editing boot configuration data (BCD)**. (source: wiki/sources/descriptions/neonekki__AnticheatManager.md)

Built-in profiles target **normal play**, **FACEIT AC (CS2)**, and **Riot Vanguard (Valorant)**. Service enable/disable paths are reversible. A **tiered firmware engine** prefers OEM **WMI**, optional **AMI SCEWIN** runtime NVRAM writes, or read-only detection plus guided manual steps for **IOMMU**, **VT-x/SVM**, **NX**, and **Secure Boot**.

GPL-licensed; aimed at Windows gamers and security-conscious operators who need auditable, reversible platform posture management beside read-only diagnostics such as [[kevar-integrity-checker]] and tuning tools such as [[ig-windows-tuner]].

## Links

- Repo: https://github.com/neonekki/AnticheatManager

## Related

[[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[hvci]] · [[iommu]] · [[securebootcheck]] · [[ig-windows-tuner]]