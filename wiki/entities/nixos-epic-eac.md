---
title: nixos-epic-eac
kind: entity
topics: [anti-cheat, game-hacking]
sources:
  - wiki/sources/descriptions/rorupuntou__nixos-epic-eac.md
updated: 2026-12-12
confidence: medium
---

# nixos-epic-eac

**nixos-epic-eac** (rorupuntou) is a **NixOS flake and module** that provides a hardware-agnostic solution for running the official Epic Games Launcher and Easy Anti-Cheat (EAC) Linux v2 on NixOS. It sets up an isolated, secure boot chain specifically configured to meet EAC's strict hardware attestation and kernel security checks without altering the daily NixOS installation. (source: wiki/sources/descriptions/rorupuntou__nixos-epic-eac.md)

## Boot chain and FHS wrapper

To satisfy EAC platform trust requirements, the module utilizes Microsoft-signed **shim**, **Lanzaboote**, and a vendor-signed kernel. It also bundles a multi-architecture **FHS wrapper** that handles SquashFS extraction, directory structure compatibility, and gamepad configuration fixes for Wine and GE-Proton, enabling players to seamlessly run EAC-protected titles like Fortnite on their primary NixOS installation. (source: wiki/sources/descriptions/rorupuntou__nixos-epic-eac.md)

## Positioning

Sits beside other **NixOS EAC Linux v2** projects such as [[nixos-eac]], [[eac-nix]], [[nix-cachyos-eac]], and performance guides like [[fortnite-linux-fps-guide]] within the broader [[easy-anti-cheat]] platform-trust ecosystem.

## Links

- Repo: https://github.com/rorupuntou/nixos-epic-eac

## Related

[[nixos-eac]] · [[eac-nix]] · [[nix-cachyos-eac]] · [[fortnite-linux-fps-guide]] · [[easy-anti-cheat]] · [[overviews/anti-cheat]]
