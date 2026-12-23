---
title: Cheat and Anti-Cheat Example
kind: entity
topics: [anti-cheat, windows-kernel]
sources:
  - wiki/sources/descriptions/VOLQUBIT__cheat-and-anti-cheat-example.md
updated: 2026-12-23
confidence: high
---

# Cheat and Anti-Cheat Example

**Cheat and Anti-Cheat Example** is a comprehensive, educational proof-of-concept reference project showcasing modern game-cheat techniques alongside corresponding anti-cheat defense mechanisms. The codebase demonstrates how operating system kernels, hypervisors, and specialized security hardware interact at a low level to enforce system integrity or execute unauthorized modifications. (source: wiki/sources/descriptions/VOLQUBIT__cheat-and-anti-cheat-example.md)

## Cheat Capabilities

The repository demonstrates several low-level offensive techniques commonly utilized by modern cheat developers to bypass standard user-mode and kernel-mode security structures:
*   **UEFI Bootkit:** Implements a custom UEFI bootkit to load and execute hooks in the pre-boot environment before the operating system and any kernel-level anti-cheats initialize. (source: wiki/sources/descriptions/VOLQUBIT__cheat-and-anti-cheat-example.md)
*   **Hypervisor-Based Memory Scanning:** Showcases hypervisor memory-scanning utilities targeting VirtualBox virtual machines to read and write active guest physical memory from a privileged host layer, evading detection mechanisms running entirely within the guest. (source: wiki/sources/descriptions/VOLQUBIT__cheat-and-anti-cheat-example.md)

## Anti-Cheat Defense Mechanisms

To counter low-level modifications, the project implements corresponding advanced security and detection layers:
*   **Kernel-Mode Process Monitoring:** Employs specialized kernel drivers that operate at Ring 0 to monitor active processes, trace handle creation, and audit execution state to detect manipulation. (source: wiki/sources/descriptions/VOLQUBIT__cheat-and-anti-cheat-example.md)
*   **Remote Attestation with vTPM:** Integrates a hardware-backed remote attestation pipeline utilizing virtual Trusted Platform Modules (vTPMs) and Azure Attestation. This system validates the measured boot state of the host operating system to confirm the environment is secure, uncompromised by bootkits, and compliant with platform policies before granting trust. (source: wiki/sources/descriptions/VOLQUBIT__cheat-and-anti-cheat-example.md)

## Links

- Repo: https://github.com/VOLQUBIT/cheat-and-anti-cheat-example

## Related

[[overviews/anti-cheat]] · [[overviews/windows-kernel]] · [[overviews/emulation]] · [[hvci]] · [[iommu]] · [[byovd]]
