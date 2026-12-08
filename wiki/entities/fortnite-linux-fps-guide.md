---
title: fortnite-linux-fps-guide
kind: entity
topics: [anti-cheat, game-hacking, graphics-api]
sources:
  - wiki/sources/descriptions/bl4dee__fortnite-linux-fps-guide.md
updated: 2026-12-08
confidence: medium
---

# fortnite-linux-fps-guide

**fortnite-linux-fps-guide** (bl4dee) is a documentation guide—and accompanying **NixOS module**—for running **Fortnite** on **NixOS** and other **Linux** distributions through Epic’s Linux launcher, **Proton** (**GE-Proton**), and **Easy Anti-Cheat Linux v2**. It documents trusted-kernel setup (signed EAC kernels, **Secure Boot**, companion flakes such as [[nixos-eac]] and **Lanzaboote**) plus competitive **FPS tuning** after launch succeeds—legitimate play and performance, not bypass or cheat tooling. (source: wiki/sources/descriptions/bl4dee__fortnite-linux-fps-guide.md)

## Scope

The guide walks dual-boot-style flows that satisfy EAC’s platform expectations on NixOS, wraps the Epic **AppImage** launcher, and covers bottleneck diagnosis when EAC-related launch constraints block play. FPS sections include **NVIDIA Performance-mode** workarounds, **CPU affinity** for hybrid and **X3D** CPUs, performance governors, enlarged GPU shader caches, competitive in-game settings, and desktop options such as **VRR** and **Resizable BAR**, with **vkd3d-proton** and driver shader-cache environment variables. (source: wiki/sources/descriptions/bl4dee__fortnite-linux-fps-guide.md)

## Positioning

Targets Linux and NixOS gamers who need a practical, policy-aligned path to official Fortnite under EAC while tuning Proton and GPU stacks. Sits beside [[nixos-eac]], [[eac-nix]], [[nix-cachyos-eac]], [[epic-fortnite-opensuse]], [[eac-ubuntu-nvidia]], [[gentoo-eac-v2-fortnite]], and [[eac-compliance]] within [[easy-anti-cheat]] platform-trust research.

## Links

- Repo: https://github.com/bl4dee/fortnite-linux-fps-guide

## Related

[[nixos-eac]] · [[eac-nix]] · [[nix-cachyos-eac]] · [[epic-fortnite-opensuse]] · [[eac-ubuntu-nvidia]] · [[gentoo-eac-v2-fortnite]] · [[eac-compliance]] · [[proton]] · [[fortnite-ac-reversal]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]