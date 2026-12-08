---
title: NV Guardian
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/CrowOfTheNorth__nv-guardian.md
updated: 2026-12-08
confidence: medium
---

# NV Guardian

**NV Guardian** (CrowOfTheNorth) is a **Fedora KDE** system-tray application that installs and maintains **NVIDIA** graphics drivers that **Easy Anti-Cheat** and similar anti-cheat stacks accept on Linux while **UEFI Secure Boot** stays enabled—legitimate platform alignment, not bypass or cheat tooling. (source: wiki/sources/descriptions/CrowOfTheNorth__nv-guardian.md)

## Automation scope

The project wraps **Universal Blue** pre-signed driver packages in a guided flow: **MOK** enrollment, kernel pinning, driver rollback, **Flatpak** NVIDIA runtime sync, and periodic health checks. A **Python** desktop UI pairs with a companion **Bash** CLI and **systemd** timers. Distribution is via **RPM** and **COPR**, with shell-based integration tests for install, update, restore, and uninstall paths. (source: wiki/sources/descriptions/CrowOfTheNorth__nv-guardian.md)

## Positioning

Targets PC gamers on stock **Fedora Workstation** who want EAC-protected titles such as **Fortnite** to launch without disabling Secure Boot or relying on ad hoc community NVIDIA install scripts. Sits beside Debian/Ubuntu guided setup [[eac-ubuntu-nvidia]], Arch auditors [[eac-compliance]], and other [[easy-anti-cheat]] Linux v2 compliance tooling on Fedora with NVIDIA.

## Links

- Repo: https://github.com/CrowOfTheNorth/nv-guardian

## Related

[[eac-ubuntu-nvidia]] · [[eac-compliance]] · [[cachyos-eac-secure-boot]] · [[tuxgate]] · [[fortnite-ac-reversal]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]